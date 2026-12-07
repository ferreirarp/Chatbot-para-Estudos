#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 76 a 90.

A cota de buscas da sessão acabou antes deste lote: só a resolução da Q85 apareceu numa busca.
As demais foram resolvidas duas vezes por caminhos diferentes (regra 8) e citam o índice de
resoluções do ENEM 2022 PPL da Plataforma Assaad, que apareceu nas buscas.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D1_CD1"
SOC, GEO, HIS, FIL = "Sociologia", "Geografia", "História", "Filosofia"
SOCC = "Sociologia: conceitos e temas (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
FORM = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
EST = "Características e transformações das estruturas produtivas"
HISC = "História: períodos e historiografia (complemento)"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
GLOB = "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais"
AS = "https://plataformaassaad.com.br/"
IDX = AS + "blog/enem-2022-ppl/"
GAB = "https://www.educamaisbrasil.com.br/educacao/enem/estao-disponiveis-os-gabaritos-do-enem-ppl-e-da-reaplicacao-2022"
R8 = ("\n\n**Fonte:** a resolução publicada desta questão não apareceu nas buscas desta sessão (a cota de buscas acabou); "
      "a ficha segue o gabarito oficial e foi conferida por dois caminhos: {c}.")

novo("idx", "Índice de resoluções comentadas do ENEM 2022 PPL (Plataforma Assaad)", IDX, "comentario")
novo("as85", "Questão 85 do caderno azul do ENEM 2022 PPL (dia 1), resolução comentada (Plataforma Assaad)", AS + "?p=19128", "comentario")
FX = (IDX, GAB)

F = {
    "76": mc(
        "Texto sobre a **Batalha do Jenipapo** (13 de março de 1823, Piauí): apesar de derrotado, o exército de **sertanejos** libertou três províncias nordestinas. Foi um confronto violentíssimo entre o poder português e a população do Piauí, Ceará e Maranhão, de todas as classes sociais, que formou uma multidão de **voluntários armados com facões, enxadas, foices e machados**.\n\nA pergunta: que contraponto esse conflito oferece à narrativa da independência centrada em D. Pedro?",
        "A versão tradicional conta a independência como ato de D. Pedro (o \"grito do Ipiranga\"). O Jenipapo mostra o povo do sertão, por conta própria e com instrumentos de trabalho, lutando contra as tropas portuguesas. Isso evidencia o **protagonismo da resistência autônoma** da população. Resposta **D**.",
        {"A": "O patrimonialismo (confusão entre público e privado) não aparece no texto.",
         "B": "A independência resultou numa **monarquia**; não houve solução republicana.",
         "C": "Os portugueses **venceram** a batalha; o texto não mostra tropas metropolitanas deficientes.",
         "E": "A ideia é genérica; o texto destaca quem lutou (o povo), não a continuidade de contradições."},
        "Quando o enunciado fala em **contraponto à narrativa focada em um herói**, procure quem mais participou: geralmente, o povo.",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(HIS, HISC, "Brasil Império", "Batalha do Jenipapo e as lutas pela independência no Nordeste"),
         cl(HIS, FORM, "As lutas pela conquista da independência política das colônias da América", "Participação popular na independência do Brasil")],
        "**Objetivo:** analisar a atuação de grupos populares em processos de disputa pelo poder.\n\n**O que facilita:** a descrição dos voluntários armados com ferramentas.\n\n**O que dificulta:** C atrai quem lê \"libertou três províncias\" como fraqueza dos portugueses, sem notar que eles venceram a batalha.\n\n**Dados do INEP:** habilidade H13 (analisar a atuação dos movimentos sociais que contribuíram para mudanças ou rupturas em processos de disputa pelo poder); difícil (cerca de 668 pontos)."
        + R8.format(c="pelo contraste com a narrativa de D. Pedro (o texto destaca a multidão de sertanejos) e pela exclusão das alternativas sem apoio no texto (A, B, E) ou contrárias a ele (C)"),
        "Compare o quadro *Independência ou Morte*, de Pedro Américo, com relatos da Batalha do Jenipapo e das lutas na Bahia (2 de julho). Pergunte: quem aparece em cada narrativa?",
        "O bicentenário da independência, em 2022, deu destaque a batalhas regionais como Jenipapo (PI) e às lutas na Bahia, celebradas como datas próprias nesses estados.",
        recp("idx"), FX),
    "77": mc(
        "Notícia do Conjur: por **4 votos a 3**, a Suprema Corte dos EUA decidiu que a **cota racial** para negros e latinos na admissão em universidades **não viola o princípio da igualdade** perante a lei; nos EUA, a cota é chamada de \"ação afirmativa\".\n\nA pergunta: o que a decisão buscou garantir?",
        "Ações afirmativas reservam vagas ou dão peso a grupos historicamente excluídos para que as universidades tenham estudantes de origens diversas. A decisão manteve esse mecanismo, garantindo a **promoção da diversidade acadêmica**. Resposta **E**.",
        {"A": "Perdão judicial é uma figura do direito penal; não tem relação com cotas.",
         "B": "Dívidas estudantis não são o tema da decisão.",
         "C": "A decisão trata de **admissão** de alunos, não de aprovação de cursos.",
         "D": "Recursos estrangeiros não são mencionados."},
        "Cota racial = **ação afirmativa** = inclusão de grupos sub-representados = diversidade.",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Relações étnico-raciais", "Ações afirmativas nas universidades dos EUA"),
         cl(SOC, FORM, "A luta pela conquista de direitos pelos cidadãos", "Papel da Suprema Corte na garantia de direitos")],
        "**Objetivo:** analisar o papel da Justiça na garantia de políticas de inclusão.\n\n**O que facilita:** as alternativas erradas não têm relação com o texto.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H12 (analisar o papel da justiça como instituição na organização das sociedades); facílima (cerca de 520 pontos)."
        + R8.format(c="pelo objetivo declarado das ações afirmativas e pela eliminação das alternativas sem relação com cotas"),
        "Compare a decisão americana com a Lei de Cotas brasileira (Lei 12.711/2012, revista em 2023) e com o julgamento do STF de 2012 que considerou as cotas constitucionais.",
        "Em 2023, a Suprema Corte dos EUA mudou de entendimento e proibiu o uso do critério racial nas admissões universitárias, enquanto o Brasil renovou e ampliou sua Lei de Cotas.",
        recp("idx"), FX),
    "78": mc(
        "Texto de Henri Acselrad sobre **justiça ambiental**: os grupos que ligam **injustiça social e degradação ambiental** **não confiam no mercado** como instrumento para superar a desigualdade ambiental. Para eles, há clara **desigualdade social na exposição aos riscos ambientais**, resultado de uma lógica que vai além da simples racionalidade das tecnologias.\n\nA pergunta: em que se fundamenta a desconfiança desses grupos?",
        "O mercado se orienta pelo **lucro**: indústrias poluentes, lixões e obras de risco tendem a ser instalados onde a terra é barata e a população tem menos poder, ou seja, perto dos mais pobres. Por isso os movimentos desconfiam que o mercado resolva a desigualdade: sua lógica é a **intencionalidade da rentabilidade**. Resposta **D**.",
        {"A": "A diversidade cultural não é o tema; o texto trata de desigualdade social diante de riscos.",
         "B": "Resiliência (capacidade de se recuperar) não aparece no argumento.",
         "C": "O texto diz que a lógica vai **além** da técnica e da natureza; o problema é social e econômico, não a complexidade do ecossistema.",
         "E": "A agropecuária não é mencionada."},
        "Se o texto diz que os grupos **não confiam no mercado**, pergunte: o que move o mercado? O **lucro**.",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Justiça ambiental e desigualdade na exposição a riscos"),
         cl(SOC, SOCC, "Desigualdade e estratificação social", "Crítica ao mercado como solução ambiental")],
        "**Objetivo:** analisar criticamente a relação entre sociedade, mercado e meio ambiente.\n\n**O que facilita:** a palavra \"mercado\" no texto.\n\n**O que dificulta:** o texto é abstrato e não fala explicitamente em lucro; C atrai pela linguagem ecológica.\n\n**Dados do INEP:** habilidade H27 (analisar de maneira crítica as interações da sociedade com o meio físico); dificuldade mediana (cerca de 638 pontos)."
        + R8.format(c="pela lógica do mercado (busca de lucro) e pela exclusão das alternativas que não tratam de mercado nem de desigualdade"),
        "Peça que os alunos localizem no mapa da cidade lixões, aterros, indústrias e estações de esgoto e comparem com os bairros de maior e menor renda. Discuta o conceito de \"racismo ambiental\".",
        "O conceito de racismo ambiental ganhou espaço no debate público brasileiro, inclusive em documentos do governo federal e em discussões sobre os efeitos desiguais de enchentes e deslizamentos.",
        recp("idx"), FX),
    "79": mc(
        "Texto sobre o agronegócio no Cerrado: inovações no **preparo do solo** e na **engenharia genética** (variedades adaptadas ao clima do Cerrado) permitiram levar o pacote técnico da Revolução Verde a um ambiente antes considerado **hostil** à agricultura. O Cerrado só foi incorporado ao agronegócio porque os processos produtivos **não precisaram mudar muito** para funcionar ali.\n\nA pergunta: qual foi a consequência dessas inovações?",
        "Com solo corrigido (calagem, adubação) e sementes adaptadas, áreas que antes não serviam para lavoura passaram a ser cultivadas em larga escala, sobretudo com soja e milho. A consequência foi a **expansão das áreas de cultivo**. Resposta **A**.",
        {"B": "O pacote da Revolução Verde é mecanizado e emprega pouca gente; o emprego rural não se manteve.",
         "C": "O pacote usa adubos **químicos**, não orgânicos.",
         "D": "A expansão do agronegócio no Cerrado é associada à **pressão** sobre nascentes e rios, não à sua preservação.",
         "E": "A mecanização **avançou**, não estagnou."},
        "Quando uma tecnologia torna produtivo um ambiente antes \"hostil\", a consequência direta é **ocupar mais terra** com aquela atividade.",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "Expansão do agronegócio no Cerrado"),
         cl(GEO, AMB, "Os grandes domínios da vegetação no Brasil e no mundo", "Revolução Verde e ocupação do Cerrado")],
        "**Objetivo:** analisar o impacto de novas tecnologias na expansão territorial da produção.\n\n**O que facilita:** a ideia de ambiente \"hostil\" que passa a ser incorporado.\n\n**O que dificulta:** pouca coisa; exige saber que a Revolução Verde é química e mecanizada.\n\n**Dados do INEP:** habilidade H17 (analisar fatores que explicam o impacto das novas tecnologias no processo de territorialização da produção); fácil (cerca de 545 pontos)."
        + R8.format(c="pelo efeito direto das inovações (tornar cultivável uma área antes hostil) e pelas características do pacote da Revolução Verde, que eliminam B, C e E"),
        "Mostre mapas do avanço da soja no Cerrado (Matopiba) e dados do MapBiomas sobre desmatamento. Em parceria com Biologia, discuta o Cerrado como \"berço das águas\".",
        "O Cerrado tem registrado desmatamento elevado nos últimos anos, sobretudo na região do Matopiba, segundo dados do MapBiomas e do Inpe.",
        recp("idx"), FX),
    "80": mc(
        "Trecho do *Manifesto do Partido Comunista*, de Marx e Engels: a sociedade burguesa, nascida do declínio do feudalismo, **não aboliu os antagonismos de classe**, só criou novas classes e novas formas de opressão. Mas simplificou o conflito: a sociedade se divide cada vez mais em **dois campos hostis: a burguesia e o proletariado**.\n\nA pergunta: o conflito apresentado é consequência de quê?",
        "Para Marx, a burguesia é dona dos **meios de produção** (fábricas, máquinas) e o proletariado só tem sua força de trabalho. A exploração do trabalho por quem detém a **propriedade privada** dos meios de produção gera o conflito de classes. Resposta **B**.",
        {"A": "O neoliberalismo é do fim do século XX; o *Manifesto* é de 1848.",
         "C": "Abertura comercial não é a base da teoria de Marx sobre o conflito de classes.",
         "D": "A repressão aos sindicatos pode ser parte do conflito, mas não é sua causa.",
         "E": "A democracia representativa não é apontada como origem do antagonismo de classes."},
        "Em Marx, a origem do conflito de classes está na **propriedade privada dos meios de produção**.",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Teoria sociológica clássica", "Marx e Engels: burguesia, proletariado e luta de classes"),
         cl(SOC, FORM, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Crítica marxista ao capitalismo industrial")],
        "**Objetivo:** avaliar criticamente um conflito social a partir da teoria marxista.\n\n**O que facilita:** o texto é um clássico muito conhecido.\n\n**O que dificulta:** o texto não cita a propriedade privada; é preciso conhecimento prévio da teoria; A e D usam temas atuais de conflito trabalhista.\n\n**Dados do INEP:** habilidade H15 (avaliar criticamente conflitos culturais, sociais, políticos, econômicos ou ambientais ao longo da história); difícil (cerca de 665 pontos)."
        + R8.format(c="pela teoria marxista (propriedade dos meios de produção) e pela cronologia, que elimina A e C"),
        "Monte com a turma um esquema: quem tem os meios de produção, quem vende a força de trabalho, o que é mais-valia. Depois, discuta se essa divisão explica o trabalho por aplicativos hoje.",
        "O debate sobre a regulação do trabalho por aplicativos e sobre a redução da jornada sem redução de salário retoma temas clássicos da relação entre capital e trabalho.",
        recp("idx"), FX),
    "81": mc(
        "Texto de Richard Graham: quando as elites regionais tentaram ganhar autonomia frente ao governo central, depararam com o risco de **anarquia social**, perigosíssimo numa sociedade **escravocrata**. Os líderes locais se apoiaram na legitimidade da **Monarquia**, e o Estado central os trouxe \"à terra firme\". Os vínculos entre as regiões criaram um **sentimento de solidariedade**: o Estado fomentou a **emergência de uma nação única: o Brasil**.\n\nA pergunta: o que resultou da aliança entre elites regionais e Monarquia?",
        "A última frase responde: o Estado monárquico, apoiado pelas elites, **fomentou a nação brasileira**, criando laços e solidariedade entre as regiões. O resultado foi a **promoção da identidade brasileira**. Resposta **C**.",
        {"A": "O texto não fala de partidos; e liberais e conservadores se revezaram no poder no Império.",
         "B": "A aliança fortaleceu a **Monarquia**, não ideais republicanos.",
         "D": "As elites temiam a desordem numa sociedade **escravocrata**; a aliança protegia a escravidão, não a abolição.",
         "E": "As revoltas regenciais representam a \"anarquia\" que as elites temiam; não são resultado da aliança."},
        "Leia a **conclusão** do texto (\"O Estado, portanto, fomentou a emergência de uma nação única\"): o \"portanto\" indica o resultado.",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(HIS, HISC, "Brasil Império", "Elites regionais, Monarquia e construção da nação"),
         cl(HIS, FORM, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Centralização monárquica e unidade territorial")],
        "**Objetivo:** avaliar a relação entre elites e Estado na formação nacional.\n\n**O que facilita:** a conclusão explícita do texto.\n\n**O que dificulta:** A e E são fatos reais do período e atraem quem responde por memória, não pelo texto.\n\n**Dados do INEP:** habilidade H15 (avaliar criticamente conflitos culturais, sociais, políticos, econômicos ou ambientais ao longo da história); difícil (cerca de 679 pontos)."
        + R8.format(c="pela conclusão explícita do texto e pela exclusão das alternativas contrárias ao seu sentido (B, D, E)"),
        "Faça uma linha do tempo das revoltas regenciais (Cabanagem, Balaiada, Sabinada, Farroupilha) e do Golpe da Maioridade. Discuta por que as elites preferiram a Monarquia à fragmentação do país.",
        "O debate sobre o que une o Brasil como nação reaparece em datas como o bicentenário da independência e em discussões sobre desigualdades regionais.",
        recp("idx"), FX),
    "82": mc(
        "Notícia do G1 com mapa: a Petrobras identificou **hidrocarbonetos** (que dão origem ao petróleo) no **pré-sal** da **Bacia de Santos**, num poço do bloco Aram, a 240 km da cidade de Santos (SP), em profundidade de água de 1.905 m.\n\nA pergunta: a que se relaciona a ocorrência desse recurso na área?",
        "O petróleo se forma a partir de **matéria orgânica** (restos de microrganismos) que se **depositou no fundo** de antigos lagos e mares, foi soterrada por sedimentos e, sob pressão e calor, virou hidrocarbonetos ao longo de milhões de anos. No pré-sal, essa camada ficou embaixo de uma espessa camada de sal. Resposta **E**.",
        {"A": "Correntes marinhas na beira-mar não formam petróleo; o poço fica a 240 km da costa.",
         "B": "A costa brasileira é uma **margem passiva**: não há colisão de placas ali.",
         "C": "A temperatura da água do mar não forma petróleo; o calor que atua é o do interior da crosta, ao longo do soterramento.",
         "D": "O petróleo se forma e se acumula em **rochas sedimentares**, não em rochas magmáticas."},
        "Petróleo = **origem orgânica** + **bacia sedimentar**. Desconfie de alternativas com vulcões, rochas magmáticas ou choque de placas.",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(GEO, "Geografia: conceitos e população (complemento)", "Fontes de energia e matriz energética", "Formação do petróleo do pré-sal na Bacia de Santos"),
         cl(GEO, AMB, "Estrutura interna da terra", "Bacias sedimentares e margem continental passiva")],
        "**Objetivo:** relacionar a ocorrência de um recurso natural a processos geológicos.\n\n**O que facilita:** o próprio texto lembra que os hidrocarbonetos \"dão origem ao petróleo\".\n\n**O que dificulta:** B e D atraem quem associa recursos do subsolo a tectonismo e vulcanismo.\n\n**Dados do INEP:** habilidade H17 (analisar fatores que explicam o impacto das novas tecnologias no processo de territorialização da produção); fácil (cerca de 568 pontos)."
        + R8.format(c="pela origem orgânica e sedimentar do petróleo e pela exclusão das alternativas de origem tectônica, magmática ou climática"),
        "Em parceria com Química, mostre um esquema da formação do petróleo (matéria orgânica → soterramento → calor e pressão → migração e rocha reservatório). Localize as bacias de Santos e Campos no mapa.",
        "O pré-sal responde pela maior parte da produção de petróleo do Brasil, e a exploração de novas fronteiras, como a Margem Equatorial, é tema de debate ambiental.",
        recp("idx"), FX),
    "83": mc(
        "Notícia (outubro de 2021): o dólar fechou a R$ 5,45, após chegar a R$ 5,57, e deve **continuar valorizado** frente ao real. Pesam fatores políticos, o risco-país, juros em alta e expectativas pessimistas.\n\nA pergunta: que consequência esse cenário gera para o Brasil?",
        "Com o dólar caro, tudo o que é importado ou cotado em dólar (combustíveis, trigo, eletrônicos, insumos) fica mais caro em reais, o que pressiona a inflação. O salário em reais compra menos: há **diminuição do poder de compra da população**. Resposta **C**.",
        {"A": "Com preços mais altos e consumo mais fraco, o comércio não tende a arrecadar mais; o texto não sustenta essa ideia.",
         "B": "O texto cita risco-país e expectativas pessimistas, que **afastam** o capital estrangeiro.",
         "D": "Com o dólar caro, importar fica mais caro, e as importações tendem a **cair**.",
         "E": "Para estrangeiros, o real barato torna a viagem ao Brasil **mais barata**, o que tende a atrair turistas, não a reduzir sua entrada."},
        "Dólar alto: importados mais caros → inflação → menor poder de compra; exportações e turismo receptivo ficam mais competitivos.",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(GEO, EST, GLOB, "Câmbio, alta do dólar e poder de compra"),
         cl(SOC, SOCC, "Desigualdade e estratificação social", "Efeitos da inflação sobre a população")],
        "**Objetivo:** analisar implicações socioespaciais da circulação de riquezas (câmbio).\n\n**O que facilita:** a experiência cotidiana com preços em alta.\n\n**O que dificulta:** D e E exigem raciocinar sobre o efeito do câmbio em importações e turismo, e muitos invertem o sentido.\n\n**Dados do INEP:** habilidade H18 (analisar diferentes processos de produção ou circulação de riquezas e suas implicações socioespaciais); fácil (cerca de 550 pontos)."
        + R8.format(c="pelo efeito do câmbio sobre os preços internos e pela análise do sentido de cada alternativa (importações, turismo, capital)"),
        "Peça que os alunos acompanhem por uma semana o preço do dólar e de três produtos (pão, gasolina, celular). Discuta quais produtos são mais sensíveis ao câmbio e por quê.",
        "A cotação do dólar continua influenciando o preço dos combustíveis e dos alimentos no Brasil, e é acompanhada de perto pelo Banco Central nas decisões sobre juros.",
        recp("idx"), FX),
    "84": mc(
        "Trecho de Nicola Abbagnano (*Introdução ao existencialismo*): é preciso abandonar o preconceito de que a filosofia é só uma disciplina de especialistas. Deve haver uma filosofia como **ato existencial**, que faz do **homem um ente que pergunta, duvida, teme e age para dominar o futuro**.\n\nA pergunta: para essa corrente do século XX, qual é o tema fundamental da filosofia?",
        "O **existencialismo** (Sartre, Heidegger, Kierkegaard como precursor) parte da **existência humana concreta**: o ser humano que escolhe, teme, duvida e se projeta no futuro. O tema central é a **realidade humana, seu sentido e suas possibilidades**. Resposta **A**.",
        {"B": "O estudo do mundo físico e suas leis é próprio da filosofia natural antiga e da ciência, não do existencialismo.",
         "C": "A lógica e a validade dos argumentos são o centro de outras correntes (como a filosofia analítica).",
         "D": "A imaginação não é o tema central do existencialismo.",
         "E": "O conhecimento e suas condições são o centro da teoria do conhecimento (Kant, empiristas), não do existencialismo."},
        "Existencialismo: \"a **existência** precede a essência\" (Sartre). O foco é o **ser humano concreto**, suas escolhas e possibilidades.",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Existencialismo: a realidade humana como tema da filosofia"),
         cl(FIL, FILC, "Ética e moral", "Liberdade, escolha e projeto no existencialismo")],
        "**Objetivo:** associar uma corrente filosófica do século XX ao seu tema central.\n\n**O que facilita:** o texto descreve o homem que pergunta, teme e age.\n\n**O que dificulta:** as alternativas usam temas clássicos de outras áreas da filosofia; E atrai quem pensa que toda filosofia moderna gira em torno do conhecimento.\n\n**Dados do INEP:** habilidade H3 (associar as manifestações culturais do presente aos seus processos históricos); difícil (cerca de 651 pontos)."
        + R8.format(c="pela descrição do homem como ente que pergunta, teme e age (tema existencial) e pela associação das demais alternativas a outras áreas da filosofia"),
        "Apresente a frase de Sartre \"o homem está condenado a ser livre\" e peça que os alunos deem exemplos de escolhas que definem quem eles são. Relacione com a escolha de profissão.",
        "Livros e vídeos de filosofia sobre sentido da vida e ansiedade fazem sucesso entre jovens, retomando questões caras ao existencialismo.",
        recp("idx"), FX),
    "85": mc(
        "Texto de Regina Horta Duarte: a **abertura dos portos em 1808** permitiu que viajantes europeus de várias nacionalidades percorressem áreas antes inacessíveis do Brasil. Os relatos dessas expedições, a maioria científicas, foram publicados na Europa para leitores ávidos de notícias sobre um Brasil desconhecido, antes \"velado\" pela Coroa portuguesa.\n\nA pergunta: como esses relatos contribuíram para a construção da **identidade europeia**?",
        "Os viajantes descreviam o Brasil como lugar **exótico** (natureza estranha, costumes \"atrasados\", escravidão, indígenas \"selvagens\"). Ao mostrar o outro como diferente e menos civilizado, o europeu reforçava a imagem de si mesmo como **civilizado**, no sentido iluminista. A identidade se constrói pelo contraste. Resposta **C**.",
        {"A": "Os relatos do século XIX eram sobretudo científicos (naturalistas, botânicos), não narrativas heroicas de conquista.",
         "B": "Muitos viajantes criticavam a escravidão; e não a viam como \"fator de humanização\".",
         "D": "No século XIX predominavam na Europa teorias raciais que viam a mestiçagem de forma **negativa**.",
         "E": "Os relatos descreviam os indígenas, mas isso não contribuiu para preservar suas culturas nem para a identidade europeia."},
        "Identidade se constrói **pelo contraste com o outro**: para se ver como \"civilizada\", a Europa descrevia os trópicos como \"exóticos\".",
        [rec("as85", "correta", "Plataforma Assaad")],
        [cl(HIS, HISC, "Brasil Império", "Viajantes europeus no Brasil após 1808"),
         cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Exotismo e ideia iluminista de civilização")],
        "**Objetivo:** analisar como a produção de relatos construiu memórias e identidades.\n\n**O que facilita:** pouca coisa; o texto não fala em exotismo nem em identidade europeia.\n\n**O que dificulta:** é preciso inferir que a imagem do \"outro\" ajuda a definir a si mesmo; A é muito atraente pela fama da natureza tropical nos relatos. Foi uma das questões mais difíceis da prova (faixa \"impossível\").\n\n**Dados do INEP:** habilidade H2 (analisar a produção da memória pelas sociedades humanas); impossível (cerca de 813 pontos).",
        "Mostre gravuras de Debret e Rugendas e trechos de relatos de Saint-Hilaire ou Spix e Martius. Peça que os alunos identifiquem palavras que mostram estranhamento e julgamento do europeu.",
        "Acervos de viajantes do século XIX são digitalizados por bibliotecas e museus, e pesquisadores relêem essas imagens criticando o olhar eurocêntrico sobre o Brasil.",
        recp("as85"), (AS + "?p=19128", GAB)),
    "86": mc(
        "Texto sobre o conceito de **\"pretuguês\"**, criado por **Lélia Gonzalez**: a tradição africana presente no português falado no Brasil; o ritmo e a entonação seriam herança das línguas dos povos africanos escravizados. Ex.: o \"r\" no lugar do \"l\" (\"framengo\") pode remeter à ausência do \"l\" em línguas do tronco **banto**.\n\nA pergunta: no Brasil, essa tradição foi responsável por quê?",
        "A presença das línguas africanas no português brasileiro mostra que nossa língua é feita de várias heranças. Isso enriquece o **patrimônio cultural** do país, tornando-o **diverso**. Resposta **C**.",
        {"A": "A tradição linguística é uma herança **apesar** do tráfico, não algo que o preservou.",
         "B": "O texto não trata de migrações atuais.",
         "D": "\"Autóctone\" significa nativo da própria terra (indígena); a herança tratada é **africana**.",
         "E": "O texto não fala de comércio."},
        "Cuidado com palavras técnicas: **autóctone** = originário do próprio lugar. Herança africana no Brasil não é autóctone.",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(HIS, DIV, "História cultural dos povos africanos", "Pretuguês: herança africana no português do Brasil"),
         cl(SOC, SOCC, "Relações étnico-raciais", "Lélia Gonzalez e a valorização das matrizes africanas")],
        "**Objetivo:** identificar manifestações da diversidade do patrimônio cultural.\n\n**O que facilita:** o texto fala de herança e tradição.\n\n**O que dificulta:** D atrai quem não conhece o sentido de \"autóctone\".\n\n**Dados do INEP:** habilidade H5 (identificar as manifestações ou representações da diversidade do patrimônio cultural e artístico em diferentes sociedades); fácil (cerca de 557 pontos)."
        + R8.format(c="pela ideia de herança cultural africana como patrimônio e pela exclusão de D pelo sentido de \"autóctone\""),
        "Peça que os alunos listem palavras de origem banta no português (caçula, cafuné, moleque, quitanda, samba). Discuta por que falar \"framengo\" é alvo de preconceito linguístico.",
        "Lélia Gonzalez foi reconhecida postumamente com homenagens e reedições de sua obra, e o conceito de \"pretuguês\" aparece em debates sobre preconceito linguístico e racismo.",
        recp("idx"), FX),
    "87": mc(
        "Texto de João José Reis sobre a Bahia escravista: o **escravo de ganho** tinha de prover o senhor e a si mesmo trabalhando na rua; do ganho dependia sua chance de **comprar a liberdade**. Muitas vezes o ganho vinha do **batuque, da capoeira, da adivinhação**, de curar feitiço ou fabricar amuletos muçulmanos, ocupações lucrativas que favoreceram muitas **alforrias**.\n\nA pergunta: como surgiram algumas práticas culturais afro-brasileiras atuais?",
        "Os escravizados usavam suas práticas culturais (música, luta, religião) para ganhar dinheiro e conseguir a alforria dentro das próprias regras da escravidão. Isso é **aproveitar as frestas do sistema vigente**: brechas que permitiam resistir e melhorar a situação. Resposta **C**.",
        {"A": "As práticas não eram usadas para denunciar a sociedade; eram meios de sobrevivência e ganho.",
         "B": "A riqueza da herança africana existe, mas o texto fala do uso **estratégico** das práticas para obter dinheiro e liberdade.",
         "D": "Não há contestação da religião dominante; até amuletos muçulmanos eram vendidos.",
         "E": "Não se trata de incorporar a disciplina do trabalho forçado; ao contrário, as práticas eram meios de escapar dele."},
        "Quando o texto mostra escravizados usando **as regras do próprio sistema** (o ganho, a compra da alforria) a seu favor, pense em \"brechas\" ou \"frestas\".",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(HIS, DIV, "História cultural dos povos africanos", "Escravos de ganho, capoeira e batuque como caminho para a alforria"),
         cl(HIS, HISC, "Brasil Império", "Resistência escrava na Bahia do século XIX")],
        "**Objetivo:** associar manifestações culturais atuais aos seus processos históricos.\n\n**O que facilita:** a relação entre ganho e alforria está explícita.\n\n**O que dificulta:** B é uma ideia positiva e verdadeira em geral, mas não responde ao \"como estratégia\".\n\n**Dados do INEP:** habilidade H3 (associar as manifestações culturais do presente aos seus processos históricos); dificuldade mediana (cerca de 637 pontos)."
        + R8.format(c="pela relação explícita entre práticas culturais, ganho e alforria e pela exclusão das alternativas que atribuem outra finalidade às práticas"),
        "Explique o que era o escravo de ganho e a alforria comprada. Mostre a roda de capoeira, hoje patrimônio imaterial, e discuta como ela passou de prática perseguida a símbolo nacional.",
        "A roda de capoeira é patrimônio cultural imaterial da humanidade pela UNESCO desde 2014, e terreiros e blocos afro baianos são reconhecidos como patrimônio pelo IPHAN.",
        recp("idx"), FX),
    "88": mc(
        "**Texto I** (Jean-Marie Muller): **a sociedade cultiva a violência**, ensinando-a aos indivíduos como virtude do homem forte, corajoso e honrado, que arrisca morrer por seus \"valores\". **Texto II** (John Gray): a ideia de a humanidade tomar seu destino nas mãos só faz sentido se a espécie tiver consciência e propósito; **as espécies são apenas correntes na flutuação aleatória dos genes**.\n\nA pergunta: que elementos cada texto valoriza como determinantes da condição humana?",
        "O Texto I explica o comportamento humano pelo que a **sociedade ensina** (valores, virtudes): elemento **cultural**. O Texto II o explica pelos **genes** e pela evolução da espécie: elemento **biológico**. Resposta **C**.",
        {"A": "O Texto I fala de valores (ética), mas o Texto II não trata de estética.",
         "B": "Não há nada místico no Texto I; ele fala de aprendizado social.",
         "D": "Os textos não opõem emoção e razão.",
         "E": "\"Possibilismo\" é termo da Geografia; e o Texto II nega justamente a vontade humana de controlar o destino."},
        "Palavras-chave: \"sociedade cultiva, inculcando\" → **cultura**; \"genes, espécie\" → **biologia**.",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Cultura e biologia como explicações da condição humana"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Violência como aprendizado social")],
        "**Objetivo:** comparar pontos de vista sobre a condição humana em fontes diferentes.\n\n**O que facilita:** o vocabulário de cada texto é muito marcado.\n\n**O que dificulta:** pouca coisa; A atrai pela palavra \"valores\".\n\n**Dados do INEP:** habilidade H4 (comparar pontos de vista expressos em diferentes fontes sobre determinado aspecto da cultura); fácil (cerca de 544 pontos)."
        + R8.format(c="pela identificação do vocabulário de cada texto (sociedade/inculcar × genes/espécie) e pela exclusão dos pares que não valem para os dois textos"),
        "Organize um debate: a violência é aprendida ou faz parte da natureza humana? Cada grupo defende uma posição usando um dos textos.",
        "Programas de cultura de paz nas escolas e campanhas contra a violência baseada em ideais de masculinidade partem da ideia de que comportamentos violentos são aprendidos.",
        recp("idx"), FX),
    "89": mc(
        "Texto de Mary Del Priore: um levantamento de 1901 sobre a indústria paulista mostrou que **mulheres** eram cerca de 49,95% do operariado têxtil e **crianças**, 22,79%. Ou seja, **72,74%** dos trabalhadores têxteis eram mulheres e crianças.\n\nA pergunta: a que estava vinculado o cotidiano do trabalho industrial no início do século XX?",
        "Mulheres e crianças eram contratadas porque recebiam salários mais baixos e não havia leis que as protegessem: não havia limite de jornada, idade mínima, férias ou licença. O cotidiano fabril estava ligado à **ausência de direitos sociais**. Resposta **E**.",
        {"A": "Os dados mostram **quem** trabalhava, não o crescimento do número de operários.",
         "B": "As jornadas eram longas; a limitação legal só viria depois, com a legislação trabalhista.",
         "C": "O trabalho têxtil não exigia qualificação, o que permitia empregar crianças.",
         "D": "Os dados falam da composição da mão de obra, não da produtividade das mulheres."},
        "Muitas **crianças** em fábricas = falta de leis trabalhistas. As primeiras leis importantes vieram nas décadas seguintes, sobretudo na Era Vargas (CLT, 1943).",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(HIS, EST, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Mulheres e crianças nas fábricas têxteis de São Paulo (1901)"),
         cl(HIS, HISC, "Brasil República (1889-1930)", "Ausência de legislação trabalhista na Primeira República")],
        "**Objetivo:** identificar registros das condições de trabalho de grupos sociais no início da industrialização.\n\n**O que facilita:** a alta proporção de crianças.\n\n**O que dificulta:** é preciso inferir a falta de direitos a partir dos números; D atrai pela alta presença feminina.\n\n**Dados do INEP:** habilidade H11 (identificar registros de práticas de grupos sociais no tempo e no espaço); fácil (cerca de 584 pontos)."
        + R8.format(c="pela inferência a partir do trabalho infantil em massa e pela conferência da soma (49,95% + 22,79% = 72,74%), além da exclusão das alternativas não sustentadas pelos dados"),
        "Mostre fotos de crianças em fábricas do início do século XX e leia trechos da greve geral de 1917. Compare com o ECA e a idade mínima para trabalhar hoje.",
        "O Brasil ainda registra trabalho infantil, segundo a PNAD Contínua do IBGE, e o 12 de junho é o Dia Mundial contra o Trabalho Infantil.",
        recp("idx"), FX),
    "90": mc(
        "Fala de Manuel Castells: **\"A rede é uma realidade generalizada\"** para a vida cotidiana, as empresas, o trabalho, a cultura, a política e a mídia; entramos plenamente numa **sociedade digital**, e é preciso reexaminar o que se sabia sobre a sociedade industrial.\n\nA pergunta: qual representação do território brasileiro expressa essa concepção? As alternativas são cinco mapas: **A**, o Brasil com **nós ligados por linhas em rede**; **B**, população por cor e raça por estado; **C**, fusos horários; **D**, produção agrícola por município e biomas; **E**, regiões do IBGE com capitais.",
        "A ideia de Castells é a **sociedade em rede**: pontos (cidades, centros) conectados por fluxos (de informação, capital, pessoas). O mapa **A** mostra exatamente isso: nós ligados por linhas que cobrem o território. Resposta **A**.",
        {"B": "Mostra a composição da população por cor/raça, não conexões entre lugares.",
         "C": "Mostra fusos horários, divisão do tempo, não fluxos em rede.",
         "D": "Mostra produção agrícola e biomas, um tema da economia agrária e da natureza.",
         "E": "Mostra a divisão regional em blocos (zonas), não as ligações entre os lugares."},
        "Sociedade em **rede** → procure um mapa de **nós e ligações** (fluxos), não de áreas ou zonas.",
        [rec("idx", "analise", "Plataforma Assaad")],
        [cl(GEO, "Representação espacial", "Projeções cartográficas", "Representação do território como rede de nós e fluxos"),
         cl(GEO, EST, GLOB, "Castells e a sociedade em rede")],
        "**Objetivo:** interpretar representações cartográficas a partir de um conceito (sociedade em rede).\n\n**O que facilita:** só um dos mapas mostra ligações.\n\n**O que dificulta:** quase nada; E atrai quem pensa em organização do território por regiões.\n\n**Dados do INEP:** habilidade H6 (interpretar diferentes representações gráficas e cartográficas dos espaços geográficos); fácil (cerca de 545 pontos)."
        + R8.format(c="pela correspondência entre o conceito de rede (nós e fluxos) e o único mapa com ligações, e pela identificação do tema de cada um dos outros mapas"),
        "Peça que os alunos desenhem o mapa da própria rotina como rede: casa, escola, trabalho, internet, e as conexões entre eles. Compare com o mapa A e discuta o que são \"fluxos\".",
        "A expansão do 5G e dos cabos submarinos de internet que chegam a Fortaleza mostra como as redes de comunicação reorganizam o território brasileiro.",
        recp("idx"), FX),
}

salvar(PROVA, F)

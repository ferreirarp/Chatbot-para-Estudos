#!/usr/bin/env python3
"""ENEM 2018, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 76 a 83.

As resoluções publicadas (Descomplica, Plataforma Assaad, Projeto Agatha) foram achadas numa rodada posterior
de buscas e entram em recursos e fontes; a análise mantém a conferência por dois caminhos (regra 8, sem_fonte).
"""
from base import cl, mc, rec, recp, salvar
from r2018reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar, sem_fonte

registrar()
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
PROD = "Características e transformações das estruturas produtivas"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
HPER = "História: períodos e historiografia (complemento)"
FPER = "Filosofia: períodos e temas (complemento)"
SCON = "Sociologia: conceitos e temas (complemento)"
GCON = "Geografia: conceitos e população (complemento)"

F = {
    "76": mc(
        "Artigos do **Código Penal de 1890** (início da República), no capítulo \"Dos crimes contra a saúde pública\". Art. 156: é crime exercer a medicina, a odontologia ou a farmácia, praticar homeopatia, hipnotismo ou \"magnetismo animal\" **sem estar habilitado** segundo as leis. Art. 158: é crime ministrar ou prescrever, como meio de cura, substância de qualquer reino da natureza, \"exercendo assim o ofício denominado **curandeiro**\".\n\nA pergunta: o que a legislação penal do início da Primeira República evidenciava?",
        "A lei transforma em crime curar sem diploma e, em especial, o ofício de curandeiro (que usa ervas e outras substâncias). Com isso, o Estado apoiava a medicina acadêmica e punia os saberes populares de cura, como os de raizeiros, benzedeiras e pais de santo. A lei evidenciava a **condenação pela ciência dos conhecimentos populares de cura**. Resposta **E**.",
        {"A": "A lei não fala das religiões cristãs nem as acusa de negligência.",
         "B": "A lei não trata das origens das crenças; ela pune práticas.",
         "C": "Se a população preferisse a medicina oficial, não seria preciso criminalizar os curandeiros; a lei sugere o contrário.",
         "D": "A lei só faz sentido porque as práticas populares continuavam muito usadas; não tinham sido abandonadas."},
        "Quem a lei protege (os \"habilitados\") e quem ela pune (o \"curandeiro\")? Que tipo de saber cada um representa?",
        recs(76),
        [cl(HIS, HPER, "Brasil República (1889-1930)", "Código Penal de 1890 e a criminalização do curandeirismo"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Saberes populares de cura x medicina oficial")],
        "**Objetivo:** interpretar uma lei como fonte histórica sobre ciência e cultura popular.\n\n**O que facilita:** a palavra \"curandeiro\" no art. 158.\n\n**O que dificulta:** C e D exigem perceber que uma lei proíbe o que existe, não o que já desapareceu."
        + inep(76)
        + sem_fonte("pela leitura direta: os artigos criminalizam o exercício da cura por quem não tem habilitação oficial e nomeiam o curandeiro, o que é uma condenação dos saberes populares em nome da medicina acadêmica",
                    "por eliminação: A e B não têm apoio no texto, e C e D são contraditas pela própria existência da lei, que só faria sentido se as práticas populares ainda fossem comuns", "E", k=76),
        "Peça que a turma pesquise se o curandeirismo ainda é crime no Código Penal atual (art. 284) e discuta a diferença entre saber tradicional e charlatanismo.",
        "O SUS inclui práticas integrativas e complementares, e o conhecimento tradicional de plantas medicinais é protegido pela Lei 13.123/2015.",
        recsp(76),
        fontes(76)),
    "77": mc(
        "Texto de Leo Waibel (IBGE): a ideia de que a superfície das **chapadas e chapadões** é uma velha peneplanície (superfície aplainada pela erosão) é reforçada por acumulações de areia, cascalho e seixos e pela ocorrência generalizada de **concreções ferruginosas que formam uma crosta laterítica, chamada \"canga\"**.\n\nA pergunta: qual tipo climático favorece esse processo de alteração do solo?",
        "A laterização acontece quando a chuva lava o solo e leva embora os elementos mais solúveis, deixando ferro e alumínio; na estação seca, esses óxidos se concentram e endurecem, formando a canga. O processo é típico do clima **tropical, com sazonalidade das chuvas** (estação chuvosa e estação seca), como no Cerrado das chapadas. Resposta **D**.",
        {"A": "No clima árido falta água para o intemperismo químico e a lixiviação que formam a laterita.",
         "B": "No clima subtropical, com baixas temperaturas, o intemperismo químico é mais lento; não é o ambiente típico da laterização.",
         "C": "O clima temperado de invernos frios também não favorece o intemperismo químico intenso.",
         "E": "Chove muito, mas sem estação seca o ferro não se concentra e endurece com a mesma intensidade; a alternância de chuva e seca é decisiva."},
        "Para formar a crosta, primeiro a água precisa lavar o solo e depois o solo precisa secar e endurecer. Que clima tem as duas fases?",
        recs(77) + [rec("cerrado", "analise")],
        [cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Clima tropical com estação seca e laterização"),
         cl(GEO, NAT, "Os grandes domínios da vegetação no Brasil e no mundo", "Chapadas do Cerrado e crostas lateríticas (canga)")],
        "**Objetivo:** relacionar um processo pedológico (formação de solo) ao clima.\n\n**O que facilita:** o aluno que sabe que chapadas e canga são típicas do Brasil Central.\n\n**O que dificulta:** E atrai porque a lixiviação exige chuva; é preciso lembrar o papel da estação seca. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(77)
        + sem_fonte("pelo processo: a crosta laterítica exige lixiviação na estação chuvosa e concentração e endurecimento dos óxidos de ferro na estação seca, o que aponta para o clima tropical sazonal",
                    "pela localização: chapadas e chapadões com canga são feições típicas do Brasil Central, domínio do Cerrado, cujo clima é tropical com verão chuvoso e inverno seco", "D", k=77),
        "Mostre fotos da canga na Serra dos Carajás ou no Quadrilátero Ferrífero e relacione com a mineração de ferro.",
        "As cangas ferruginosas abrigam espécies de plantas raras e são ameaçadas pela mineração; o tema aparece em licenciamentos ambientais em Minas Gerais e no Pará.",
        recsp(77) + recp("cerrado"),
        fontes(77)),
    "78": mc(
        "Texto do TSE: o debate sobre o voto feminino começou antes da Constituição de 1824, que não proibia nem permitia explicitamente o voto das mulheres. Só em 1932, com o **Código Eleitoral de 1932**, as mulheres obtiveram o direito de votar, o que se concretizou no ano seguinte (eleição de 1933).\n\nA pergunta: que fator contribuiu para a efetivação dessa medida?",
        "O voto feminino veio depois de décadas de luta de movimentos sufragistas (como a Federação Brasileira pelo Progresso Feminino, de Bertha Lutz) e no contexto da Revolução de 1930, que prometia modernizar o sistema eleitoral, com voto secreto e Justiça Eleitoral. Foi resultado da **campanha de extensão da cidadania**. Resposta **E**.",
        {"A": "A cultura patriarcal não foi superada em 1932; continua presente até hoje.",
         "B": "Igrejas protestantes não tiveram papel decisivo na conquista do voto feminino no Brasil.",
         "C": "O governo provisório de Vargas assinou o Código, mas foi a mobilização das mulheres que pressionou o governo, e não o contrário.",
         "D": "As oligarquias perderam espaço em 1930, mas isso não explica especificamente o voto das mulheres."},
        "Quem lutou durante anos pelo voto das mulheres? O que se ampliou com essa conquista?",
        recs(78),
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Voto feminino e o Código Eleitoral de 1932"),
         cl(HIS, HPER, "Era Vargas", "Reformas eleitorais após a Revolução de 1930")],
        "**Objetivo:** explicar a conquista de um direito político.\n\n**O que facilita:** o tema do voto feminino é conhecido.\n\n**O que dificulta:** C atrai porque o Código foi decretado pelo governo revolucionário; é preciso perceber o papel da mobilização das mulheres."
        + inep(78)
        + sem_fonte("pelo processo histórico: o sufragismo brasileiro (Bertha Lutz, Leolinda Daltro) lutava havia décadas pela inclusão das mulheres na cidadania política, e o Código de 1932 ampliou o eleitorado",
                    "por eliminação: A é falsa (o patriarcado persistiu), B não tem base histórica, C inverte a direção da pressão e D não explica por que as mulheres, especificamente, ganharam o voto", "E", k=78),
        "Peça que a turma pesquise Bertha Lutz e Carlota Pereira de Queirós, primeira deputada federal eleita (1933).",
        "As mulheres são mais da metade do eleitorado, mas ainda são minoria no Congresso; a lei exige ao menos 30% de candidaturas femininas por partido.",
        recsp(78),
        fontes(78)),
    "79": mc(
        "Máxima de Epicuro, filósofo do período helenístico: \"**A quem não basta pouco, nada basta.**\"\n\nA pergunta: que virtude essa máxima valoriza?",
        "Para Epicuro, a felicidade (prazer) está em ter poucos desejos e satisfazê-los com moderação; quem sempre quer mais nunca fica satisfeito. Saber se contentar com pouco é controlar os próprios desejos: a **temperança, marcada pelo domínio da vontade**. Resposta **C**.",
        {"A": "A máxima não fala do futuro nem de esperança.",
         "B": "Justiça diz respeito às relações com os outros; a máxima fala do controle dos próprios desejos.",
         "D": "Coragem é enfrentar o perigo; não é o tema.",
         "E": "A prudência (uso correto da razão) está presente na ética de Epicuro, mas a máxima trata de moderar desejos, que é a temperança."},
        "Quem se contenta com pouco está controlando o quê?",
        recs(79),
        [cl(FIL, FPER, "Filosofia antiga", "Epicurismo: moderação dos desejos"),
         cl(FIL, FPER, "Ética e moral", "Temperança como virtude")],
        "**Objetivo:** reconhecer a virtude valorizada por uma máxima filosófica.\n\n**O que facilita:** a frase é curta e conhecida.\n\n**O que dificulta:** E (prudência) também é virtude epicurista, e o aluno pode confundir. Foi uma questão difícil, segundo os dados do INEP."
        + inep(79)
        + sem_fonte("pelo sentido da máxima: contentar-se com pouco é moderar os desejos, e a virtude da moderação dos desejos é a temperança",
                    "pela doutrina de Epicuro: ele distingue desejos naturais e necessários dos vãos e ensina a limitar estes últimos para alcançar a ataraxia (tranquilidade), o que é domínio da vontade sobre os desejos", "C", k=79),
        "Peça que a turma liste desejos do dia a dia e classifique, como Epicuro, em naturais e necessários, naturais e não necessários, e vãos.",
        "Movimentos como o minimalismo e o consumo consciente retomam a ideia epicurista de que ter mais não traz mais felicidade.",
        recsp(79),
        fontes(79)),
    "80": mc(
        "Trecho de Mia Couto (*E se Obama fosse africano?*): em algumas línguas de Moçambique não existe a palavra \"pobre\": \"o indivíduo é pobre quando não tem parentes. A pobreza é a solidão, a ruptura das relações familiares\" que dão apoio à sobrevivência. Os consultores internacionais talvez não considerem \"a destruição dos laços familiares e das relações de entreajuda\"; nações inteiras estão se tornando \"órfãs\".\n\nA pergunta: numa leitura que vai além da economia, a que o autor associa o aumento da pobreza?",
        "Para Mia Couto, ser pobre é ficar sem família e sem a rede de ajuda mútua. O agravamento da pobreza vem da destruição desses laços: a **fragilização das redes de sociabilidade**. Resposta **B**.",
        {"A": "O texto não fala de afirmação de origens ancestrais.",
         "C": "Políticas educacionais não são mencionadas.",
         "D": "A divisão de terras é tema econômico, e o texto não a cita.",
         "E": "Tecnologias de comunicação não aparecem no texto."},
        "Segundo o texto, quando alguém é pobre nessas línguas? O que se rompe?",
        recs(80),
        [cl(SOC, SCON, "Desigualdade e estratificação social", "Pobreza como ruptura de laços sociais (Mia Couto)"),
         cl(SOC, SCON, "Cultura, identidade e alteridade", "Línguas e concepções de pobreza em Moçambique")],
        "**Objetivo:** compreender uma concepção não econômica de pobreza.\n\n**O que facilita:** o texto define pobreza como solidão.\n\n**O que dificulta:** quase nada; as outras alternativas não têm apoio no texto."
        + inep(80)
        + sem_fonte("pela definição dada no texto: pobreza é solidão e ruptura das relações familiares e de entreajuda, isto é, redes de sociabilidade enfraquecidas",
                    "por eliminação: A, C, D e E trazem temas (ancestralidade, educação, terra, tecnologia) que não aparecem no trecho", "B", k=80),
        "Peça que a turma liste as pessoas e instituições a quem recorreria numa emergência e discuta o que acontece com quem não tem essa rede.",
        "Pesquisas sobre solidão, especialmente entre idosos, levaram países como o Reino Unido e o Japão a criar políticas públicas contra o isolamento social.",
        recsp(80),
        fontes(80)),
    "81": mc(
        "Texto I (L. Cunha): as fronteiras, ao mesmo tempo que separam, unem e articulam; por elas passam discursos de legitimação da ordem e de conflito. Texto II (Zygmunt Bauman, *Globalização*): \"as últimas barreiras ao **livre movimento do dinheiro e das mercadorias** e informação [...] andam de mãos dadas com a pressão para **cavar novos fossos e erigir novas muralhas que barrem o movimento daqueles que** [...] perdem suas raízes\".\n\nA pergunta: o que a ressignificação contemporânea da ideia de fronteira compreende?",
        "Na globalização, a fronteira se abre para dinheiro, mercadorias e informações, mas se fecha para pessoas pobres e migrantes, com muros e controles. Ela escolhe o que passa: é a **seletividade dos mecanismos segregadores**. Resposta **E**.",
        {"A": "Bauman diz o contrário: o movimento de pessoas é barrado.",
         "B": "Os textos não falam de limites naturais (rios, montanhas).",
         "C": "A supressão de barreiras vale para dinheiro e mercadorias, mas não para pessoas; a alternativa conta só metade.",
         "D": "Os novos muros mostram que o nacionalismo não se enfraqueceu."},
        "No texto de Bauman, o que passa livremente pelas fronteiras e o que é barrado?",
        recs(81),
        [cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Fronteiras seletivas na globalização (Bauman)"),
         cl(GEO, GCON, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Fronteira e território")],
        "**Objetivo:** interpretar o novo papel das fronteiras na globalização.\n\n**O que facilita:** o contraste no texto de Bauman.\n\n**O que dificulta:** C descreve corretamente a abertura ao capital, e o aluno pode parar aí. Foi uma questão difícil, segundo os dados do INEP."
        + inep(81)
        + sem_fonte("pela leitura do texto II: barreiras caem para capital e mercadorias e sobem para pessoas que perdem suas raízes, o que é uma seleção do que pode atravessar",
                    "por eliminação: A e D contrariam o texto, B não tem base nele e C descreve só a parte aberta da fronteira", "E", k=81),
        "Compare imagens do muro entre EUA e México e de uma zona franca de comércio; discuta para quem cada fronteira está aberta.",
        "Políticas migratórias restritivas nos EUA e na Europa e acordos de livre comércio, como o Mercosul-União Europeia, mostram essa dupla face das fronteiras.",
        recsp(81),
        fontes(81)),
    "82": mc(
        "Texto I: desde 2014 o Sudeste do Brasil percebeu a escassez de água por causa da seca. Texto II: dois mapas da América do Sul (Marengo et al.). No **verão normal**, a umidade da Amazônia (jatos de baixos níveis, JBN) e do Atlântico se junta na **Zona de Convergência do Atlântico Sul (ZCAS)**, faixa de nuvens sobre o Sudeste. No **verão de 2014**, um centro de **alta pressão (\"A\")** se instala sobre o Sudeste e o oceano: o fluxo de umidade é desviado para o sul e para o oeste, a ZCAS não se forma e aparece \"solo seco\".\n\nA pergunta: qual foi a causa natural da seca de 2014 no Sudeste?",
        "Áreas de alta pressão (anticiclones) têm ar descendo e espalhando-se para fora, o que impede a formação de nuvens e bloqueia a chegada de umidade. O mapa de 2014 mostra exatamente isso: o \"A\" sobre o Sudeste desviando os fluxos úmidos. A causa foi a **formação de anticiclone impedindo a entrada de umidade**. Resposta **B**.",
        {"A": "O mapa mostra frente fria (FF), não frente quente.",
         "C": "A nebulosidade aparece perto dos Andes, mas isso não causa a seca no Sudeste.",
         "D": "A frente fria aparece afastada, passando pelo oceano; não houve avanço de massas polares sobre o Sudeste.",
         "E": "O \"A\" indica alta pressão, não baixa."},
        "O que significa o \"A\" no mapa de 2014? Para onde as setas de umidade foram desviadas?",
        recs(82),
        [cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Anticiclone e a seca de 2014 no Sudeste"),
         cl(GEO, NAT, "As questões ambientais contemporâneas", "Crise hídrica de 2014-2015 em São Paulo")],
        "**Objetivo:** ler mapas de dinâmica atmosférica e explicar uma seca.\n\n**O que facilita:** a legenda explica que \"A\" é alta pressão.\n\n**O que dificulta:** termos técnicos (JBN, ZCAS) assustam. Foi uma questão difícil, segundo os dados do INEP."
        + inep(82)
        + sem_fonte("pela legenda e pelo mapa: o \"A\" é o centro de uma anomalia de alta pressão posicionado sobre o Sudeste, e as setas de umidade contornam essa área, que aparece como solo seco",
                    "pelo conceito: anticiclones têm ar descendente e divergente, que inibe nuvens e chuva, enquanto as alternativas A, D e E contradizem os símbolos do mapa (frente fria, massa afastada, alta pressão)", "B", k=82),
        "Compare os dois mapas lado a lado e peça que a turma descreva, em três frases, o caminho da umidade em cada verão.",
        "A crise hídrica de 2014-2015 levou o Cantareira a níveis críticos; secas severas voltaram a atingir o Brasil em 2023 e 2024, inclusive na Amazônia.",
        recsp(82),
        fontes(82)),
    "83": mc(
        "Trecho das *Confissões*, de Santo Agostinho: \"Não é verdade que estão ainda cheios de velhice espiritual aqueles que nos dizem: 'Que fazia Deus antes de criar o céu e a terra? Se estava ocioso [...] por que não ficou sempre assim? Se existiu em Deus um novo movimento, uma vontade nova [...], como pode haver verdadeira eternidade, se n'Ele aparece uma vontade que antes não existia?'\"\n\nA pergunta: a questão da eternidade, como abordada por Agostinho, é exemplo de reflexão filosófica sobre o quê?",
        "A pergunta \"o que Deus fazia antes da criação?\" aplica a Deus a ideia de \"antes\", que pertence ao tempo. Agostinho responde que o tempo foi criado junto com o mundo, e que a eternidade de Deus está fora do tempo, além do que a mente humana consegue imaginar. A reflexão é sobre os limites, a **abrangência da compreensão humana**. Resposta **D**.",
        {"A": "O tema não é a ética (como agir), e sim o tempo e a eternidade.",
         "B": "O texto não discute tradições.",
         "C": "A experiência não dá certezas sobre a eternidade; é justamente onde ela falha.",
         "E": "O tema não é a realidade ao redor, mas algo que a ultrapassa (a eternidade)."},
        "Dá para perguntar o que havia \"antes\" do tempo existir? O que essa pergunta revela sobre o alcance da nossa compreensão?",
        recs(83),
        [cl(FIL, FPER, "Filosofia medieval", "Agostinho: tempo, eternidade e criação"),
         cl(FIL, FPER, "Teoria do conhecimento", "Limites da compreensão humana")],
        "**Objetivo:** identificar o problema filosófico de que trata um texto medieval.\n\n**O que facilita:** pouco; o trecho só apresenta a pergunta dos adversários, sem a resposta de Agostinho.\n\n**O que dificulta:** as alternativas são abstratas, e o aluno precisa conhecer a resposta agostiniana sobre o tempo. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + inep(83)
        + sem_fonte("pelo livro XI das *Confissões*: Agostinho mostra que perguntar pelo \"antes\" da criação aplica categorias temporais ao eterno, o que expõe os limites do entendimento humano",
                    "por eliminação: o texto não trata de ética (A), tradição (B), certezas da experiência (C) nem da realidade circundante (E), mas de uma questão que ultrapassa a experiência", "D", k=83),
        "Leia a frase de Agostinho \"Se ninguém me pergunta, sei o que é o tempo; se quero explicá-lo, não sei\" e peça que a turma tente definir o tempo.",
        "A física contemporânea também discute se faz sentido falar em \"antes\" do Big Bang, pergunta parecida com a que Agostinho enfrentou.",
        recsp(83),
        fontes(83)),
}

salvar(PROVA, F)

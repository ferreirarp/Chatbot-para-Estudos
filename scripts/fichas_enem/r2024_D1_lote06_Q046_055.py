#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 46 a 55 (Ciências Humanas).

URLs: Poliedro Resolve (lista de links lida no lote 1) e resultados do WebSearch desta sessão.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D1_CD1"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-1-03-11-2024-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2024"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/primeiro-dia/{s}/"
PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D1_CD1.pdf"
SLUG = {
    46: "diferencas-entre-os-eventos-geologicos-relatados-decorrem-de-distintas",
    47: "o-texto-dos-sanitaristas-atuantes-nas-decadas-de-1920-e-1930-veicula",
    48: "conforme-o-texto-o-evento-gerou-o-seguinte-impacto-na-relacao-entre-pessoas-e-o-seu-espaco-vivid",
    49: "no-brasil-os-eventos-descritos-ganharam-conotacao-politica-ao-serem-vinculados",
    50: "os-diferentes-pontos-de-vista-presentes-no-texto-expressam-que-o-bispo-era-ao-mesmo-tempo",
    51: "expressao-cultural-descrita-no-texto-foi-rejeitada-no-inicio-da-idade-moderna-por-congregar",
    52: "reivindicacao-movimento-norte-americano-apresentada-no-texto-consiste-na-necessidade-de",
    53: "desproporcao-de-velocidade-e-tempo-de-duracao-nos-tipos-de-inundacao-destacados-e",
    54: "com-base-na-reflexao-suscitada-no-texto-o-preconceito-de-identidade-e",
    55: "esse-texto-reforca-uma-concepcao-metafisica-classica-que-remete-uma",
}
CNN_CLIMA = "https://www.cnnbrasil.com.br/educacao/enem-2024-desafios-brasileiros-na-questao-climatica-e-cop-sao-destaques/"

for n in range(46, 56):
    novo(f"pol{n}", f"Resolução comentada da questão {n} (caderno azul) - Poliedro Resolve", POL.format(n=n), "comentario")
    novo(f"desc{n}", f"Questão {n} da prova azul do 1º dia do ENEM 2024 - Descomplica", DESC.format(s=SLUG[n]), "comentario")
novo("prova24_d1", "Caderno azul do 1º dia do ENEM 2024 (PDF oficial do INEP)", PDF, "dados")
novo("ass53", "Questão 53 do caderno azul do ENEM 2024 - Plataforma Assaad", "https://plataformaassaad.com.br/questao-53-caderno-azul-do-enem-2024/", "comentario")
novo("cnn_clima", "Enem 2024: desafios brasileiros na questão climática e COP são destaques (CNN Brasil)", CNN_CLIMA, "artigo")
novo("mariana_en", "Mariana dam disaster: o rompimento da barragem de Fundão (Wikipédia em inglês)", "https://en.wikipedia.com/wiki/Mariana_dam_disaster", "wikipedia")
novo("mpf_samarco", "Caso Samarco: o desastre (Ministério Público Federal)", "https://www.mpf.mp.br/grandes-casos/caso-samarco/o-desastre", "dados")
novo("fricker_art", "Artigo sobre injustiça epistêmica e testemunhal em Miranda Fricker (PhilArchive)", "https://philarchive.org/archive/SANIED-2", "artigo")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Ciências Humanas; dificuldade {nivel} (nota equivalente {nota}).{extra}"


def pol(n):
    return POL.format(n=n)


def desc(n):
    return DESC.format(s=SLUG[n])


F = {
    "46": mc(
        "Três notícias de tremores de terra:\n- **Texto I:** terremoto de magnitude **5,9** em **Valparaíso**, no litoral do Chile, a 112 km de profundidade;\n- **Texto II:** tremor de magnitude **4,8** em **Atalaia do Norte**, no oeste do Amazonas; o texto diz que eventos ali costumam resultar das atividades da **placa de Nazca**;\n- **Texto III:** tremores de magnitude **3,0** no interior de **São Paulo**, considerados pequenos.\n\nA pergunta: as diferenças entre os eventos decorrem da posição das cidades em relação a quê?",
        "Na costa do Chile, a **placa de Nazca mergulha sob a placa Sul-Americana**: é uma **zona de subducção**, onde ocorrem os terremotos mais fortes. Valparaíso fica bem perto dela. No oeste do Amazonas, os tremores ainda são ligados à placa de Nazca, já mergulhada sob o continente, e chegam mais fracos. O interior de SP fica longe dessa borda, no meio da placa, onde os tremores são pequenos. Quanto mais perto da zona de subducção, maior a magnitude. Resposta **C**.",
        {"A": "Valparaíso fica no litoral, mas Atalaia do Norte e o interior de SP não; e planícies costeiras não produzem terremotos.",
         "B": "Bacias sedimentares no interior do continente não explicam a diferença: o Texto II liga o tremor à placa de Nazca, não a uma bacia.",
         "D": "Denudação é desgaste do relevo pela erosão, um processo **externo**; terremotos vêm de forças **internas** (tectônicas).",
         "E": "Encostas íngremes favorecem deslizamentos, não terremotos de magnitudes diferentes."},
        "Terremoto forte na América do Sul quase sempre aponta para o **encontro das placas de Nazca e Sul-Americana**, no lado do Pacífico. Procure no texto o nome da placa: ele é a pista.",
        [rec("desc46", "correta", "Descomplica"), rec("pol46", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Geografia", "Os domínios naturais e a relação do ser humano com o ambiente", "Estrutura interna da terra", "Zona de subducção de Nazca e magnitude de tremores na América do Sul")],
        "**Objetivo:** relacionar fenômenos sísmicos à dinâmica das placas tectônicas (H26).\n\n**O que facilita:** o Texto II cita a placa de Nazca.\n\n**O que dificulta:** o aluno precisa saber que o encontro entre Nazca e Sul-Americana é uma zona de subducção e localizar as três cidades no mapa.\n\n" + inep("H26", "mediana", 641),
        "Use um mapa de placas tectônicas com a localização das três cidades e peça que os alunos meçam a distância de cada uma até a fossa do Pacífico. Relacione distância e magnitude.",
        "O Chile registra terremotos fortes com frequência; no Brasil, tremores pequenos são comuns e monitorados pela Rede Sismográfica Brasileira.",
        recp("desc46", "pol46"),
        (desc(46), pol(46), PDF)),
    "47": mc(
        "Texto de sanitaristas paulistas das décadas de 1920 e 1930 (Paula Souza e Vieira): \"Tal qual num exército, não se compreende um efetivo composto apenas de **oficiais**. Também na saúde pública, os funcionários técnicos graduados necessitam ser **assistidos por auxiliares** [...]: enfermeiras de saúde pública, educadoras ou visitadoras sanitárias, técnicos de laboratório, inspetores ou guardas etc., para não falarmos no pessoal burocrático\".\n\nA pergunta: que mensagem o texto veicula?",
        "A comparação com o **exército** (oficiais no topo, auxiliares abaixo) organiza a saúde pública em **níveis**: técnicos graduados comandam, auxiliares executam, burocratas apoiam. A mensagem é de **hierarquização profissional**. Resposta **E**.",
        {"A": "O sanitarismo da época teve um lado de controle moral da população, mas **este texto** fala da organização das equipes de saúde, não de moral.",
         "B": "Ideias eugênicas circularam entre médicos dessa época, e por isso a alternativa atrai; mas o trecho não fala de \"melhoria da raça\" nem de controle de quem pode ter filhos.",
         "C": "Não há menção a culturas sendo absorvidas por outras.",
         "D": "Não há discussão sobre identidade; o texto trata de funções e cargos."},
        "Fique no que o texto diz, não no que você sabe sobre a época. Aqui, a comparação com o exército (oficiais × efetivo) é a pista para \"hierarquia\".",
        [rec("desc47", "correta", "Descomplica"), rec("pol47", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("História", "História: períodos e historiografia (complemento)", "Brasil República (1889-1930)", "Sanitarismo paulista e organização das equipes de saúde pública"),
         cl("Sociologia", "Sociologia: conceitos e temas (complemento)", "Trabalho e sociedade", "Hierarquia e divisão do trabalho na saúde pública")],
        "**Objetivo:** interpretar um documento histórico sobre a organização do trabalho (H11).\n\n**O que facilita:** a metáfora militar é clara.\n\n**O que dificulta:** A e B usam conhecimentos reais sobre o sanitarismo da época, mas que não estão no trecho.\n\n**Armadilha principal:** marcar \"imposição eugênica\" (B) por associar sanitaristas dos anos 1920-30 à eugenia, sem que o texto fale disso.\n\n" + inep("H11", "fácil", 532),
        "Compare o texto com a estrutura atual do SUS (médicos, enfermeiros, técnicos, agentes comunitários de saúde). Discuta: a hierarquia ainda existe? Que papel têm os agentes comunitários?",
        "Os agentes comunitários de saúde e de combate a endemias, herdeiros das visitadoras sanitárias, ganharam destaque durante a pandemia de covid-19.",
        recp("desc47", "pol47"),
        (desc(47), pol(47), PDF)),
    "48": mc(
        "Texto sobre o **rompimento da barragem de Fundão**, em Mariana (MG), em **5 de novembro de 2015**. A lama soterrou sonhos e mudou para sempre centenas de vidas em Bento Rodrigues e Paracatu, e, ao longo do rio, atingiu outras famílias. Ao fugirem dos rejeitos, as pessoas deixaram para trás os resquícios da vida que tinham. \"Nada jamais seria igual.\"\n\nA pergunta: que impacto o evento teve na relação entre as pessoas e o espaço vivido?",
        "As pessoas perderam casas, comunidades e lembranças: o lugar onde nasceram e viveram foi destruído. Isso rompe os **laços afetivos com o lugar** (o que a Geografia chama de topofilia ou sentimento de lugar). O impacto foi a **fragilização de vínculos afetivos**. Resposta **C**.",
        {"A": "O texto não fala de leis ou normas ambientais; fala da vida das pessoas atingidas.",
         "B": "É o contrário: o desastre dispersou as comunidades e destruiu os lugares que davam identidade a elas.",
         "D": "A mineração não foi suprimida pelo texto; ele não trata da atividade econômica.",
         "E": "O texto fala de perda, não de recuperação de tradições."},
        "\"Espaço vivido\" e \"lugar\" são conceitos da Geografia ligados a **afeto e memória**. Quando a pergunta usa esses termos, procure alternativas sobre vínculos, pertencimento, identidade.",
        [rec("desc48", "correta", "Descomplica"), rec("mariana_en", "enunciado"), rec("mpf_samarco", "analise", "Ministério Público Federal")],
        [cl("Geografia", "Geografia: conceitos e população (complemento)", "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Lugar e vínculos afetivos após o desastre de Mariana"),
         cl("Geografia", "Os domínios naturais e a relação do ser humano com o ambiente", "As questões ambientais contemporâneas", "Rompimento da barragem de Fundão (2015)")],
        "**Objetivo:** reconhecer impactos de um desastre socioambiental na relação das pessoas com o lugar (H27).\n\n**O que facilita:** o tom do texto é de perda.\n\n**O que dificulta:** é preciso associar \"espaço vivido\" ao conceito de lugar.\n\n" + inep("H27", "fácil", 533),
        "Peça que os alunos escrevam sobre um lugar importante da infância e o que sentiriam se ele desaparecesse. Depois, leia relatos de atingidos de Bento Rodrigues.",
        "Os processos judiciais e os acordos de reparação do desastre de Mariana se arrastaram por anos e voltaram ao noticiário com novos acordos entre empresas e governos.",
        recp("desc48", "mariana_en", "mpf_samarco", "cnn_clima"),
        (desc(48), PDF)),
    "49": mc(
        "Trecho de *1890-1914, no tempo das certezas*, de Angela Marins Costa e Lilia Schwarcz. No fim do século XIX, cresciam as expectativas sobre o século XX, sobretudo em relação à **ciência** e às invenções. No Brasil, entraram rapidamente a **luz elétrica**, o telégrafo, o telefone, o cinematógrafo; o trem elétrico substituiu o a vapor, chegaram o automóvel e até o aeroplano.\n\nA pergunta: a que esses eventos foram vinculados, ganhando conotação política?",
        "O período 1890-1914 é o começo da **República** no Brasil (proclamada em 1889). Os republicanos se apresentavam como o regime do **progresso** e da modernidade (\"Ordem e Progresso\" na bandeira), em oposição ao Império, visto como atrasado. As novidades técnicas viraram símbolo desse projeto. Foram vinculadas à **visão republicana de nação**. Resposta **E**.",
        {"A": "O imperialismo é das potências europeias e dos EUA; no Brasil, as inovações foram usadas como propaganda do novo regime, não de expansão imperialista.",
         "B": "O mercantilismo é a política econômica dos séculos XVI a XVIII, já superada nesse período.",
         "C": "A República separou Estado e Igreja, mas o texto fala de invenções técnicas, não de educação.",
         "D": "A República é o contrário de retomar o absolutismo."},
        "Repare nas datas: 1890-1914 = **Primeira República**. Muitas questões sobre modernização no Brasil desse período ligam técnica e progresso ao projeto republicano.",
        [rec("desc49", "correta", "Descomplica"), rec("pol49", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("História", "História: períodos e historiografia (complemento)", "Brasil República (1889-1930)", "Modernização técnica como símbolo do projeto republicano"),
         cl("História", "Características e transformações das estruturas produtivas", "Revolução Industrial", "Segunda Revolução Industrial: eletricidade, telefone, automóvel")],
        "**Objetivo:** relacionar inovações técnicas a projetos políticos (H16).\n\n**O que facilita:** as datas no título do livro.\n\n**O que dificulta:** é preciso ligar a modernização ao ideário republicano, que o texto não cita.\n\n" + inep("H16", "mediana", 644),
        "Mostre a bandeira republicana com o lema positivista \"Ordem e Progresso\" e imagens da reforma urbana do Rio (início do século XX). Discuta para quem chegaram essas novidades e quem ficou de fora.",
        "O lema \"Ordem e Progresso\" continua na bandeira e é citado em debates sobre o papel do Estado na modernização do país.",
        recp("desc49", "pol49"),
        (desc(49), pol(49), PDF)),
    "50": mc(
        "Trecho de **Eduardo Galeano** sobre **Bartolomeu de Las Casas**, no século XVI. O texto começa: Las Casas é \"o homem mais **odiado** da América, o anti-Cristo dos **senhores**\"; por culpa dele, o imperador promulgou **novas leis** que tiram dos filhos dos conquistadores os indígenas escravizados (\"o que será deles sem os braços que os sustentam nas minas e nas lavouras?\"). Depois, muda: Las Casas é \"o homem mais **amado** da América. Voz dos mudos\", defensor dos que são tratados pior que esterco.\n\nA pergunta: o que os diferentes pontos de vista expressam sobre o bispo?",
        "A primeira metade fala com a voz dos **conquistadores** e seus filhos, que perdiam os indígenas escravizados: para eles, Las Casas era odiado. A segunda fala com a voz dos **indígenas** (\"voz dos mudos\"): para eles, era amado. Ele era **detestado pelos colonizadores e respeitado pelos povos do lugar**. Resposta **B**.",
        {"A": "O rei não o odiava: o imperador **promulgou** as leis que Las Casas defendia.",
         "C": "Os governantes (o imperador) apoiaram as leis, mas o texto não diz que idolatravam Las Casas; e quem o amava eram os indígenas.",
         "D": "A metrópole (a Coroa) atendeu ao bispo; e \"invasores da Espanha\" não faz sentido no texto.",
         "E": "Os excluídos (indígenas) o amavam; o texto não fala de comerciantes de escravizados africanos."},
        "Galeano costuma escrever em **vozes alternadas**. Pergunte, em cada metade do texto: quem está falando? Quem ganha e quem perde com as leis?",
        [rec("desc50", "correta", "Descomplica"), rec("pol50", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("História", "Diversidade cultural, conflitos e vida em sociedade", "A Conquista da América", "Las Casas, as Leis Novas e a escravização indígena"),
         cl("História", "História: períodos e historiografia (complemento)", "Idade Moderna", "Pontos de vista opostos sobre um personagem histórico")],
        "**Objetivo:** identificar pontos de vista diferentes num texto sobre a colonização (H14).\n\n**O que facilita:** a oposição \"mais odiado\" × \"mais amado\".\n\n**O que dificulta:** é preciso identificar quem fala em cada parte.\n\n" + inep("H14", "fácil", 563),
        "Leia trechos da *Brevíssima relação da destruição das Índias*, de Las Casas, e discuta o debate de Valladolid (Las Casas × Sepúlveda) sobre a humanidade dos indígenas.",
        "A memória da conquista e a violência contra os povos originários seguem no debate público latino-americano, com pedidos de reconhecimento histórico e reparação.",
        recp("desc50", "pol50"),
        (desc(50), pol(50), PDF)),
    "51": mc(
        "Texto sobre a **valsa vienense**, \"a mais antiga das danças de salão\". Os pares davam voltas pelo salão em postura fechada. Por ser dançada em **contato íntimo**, encantava a sociedade medieval, mas também era proibida por ferir os \"bons costumes\". Nascida das **danças campestres e folclóricas**, foi abandonada pela aristocracia francesa no século XVI **por sua estreita relação com a cultura plebeia**, e retomada depois.\n\nA pergunta: por que essa expressão cultural foi rejeitada no início da Idade Moderna?",
        "O texto diz com todas as letras: a aristocracia abandonou a valsa \"por sua estreita relação com a **cultura plebeia**\" (do povo comum, origem campestre e folclórica). Ela foi rejeitada por congregar **elementos provenientes de segmentos populares**. Resposta **E**.",
        {"A": "O texto não fala de feitiçaria nem de povos nórdicos.",
         "B": "Não há menção a rituais pagãos; a origem citada é campestre e folclórica.",
         "C": "O Renascimento é a época da rejeição, mas não foi o motivo dela; o texto não fala de regras renascentistas.",
         "D": "A valsa é de origem europeia; o texto não fala de territórios colonizados."},
        "Atenção ao que o texto diz sobre cada época: na Idade Média, o problema era o **contato íntimo**; no século XVI, a **origem plebeia**. A pergunta pede o motivo do início da Idade Moderna.",
        [rec("desc51", "correta", "Descomplica"), rec("pol51", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("História", "Diversidade cultural, conflitos e vida em sociedade", "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Valsa: de dança camponesa a dança de salão"),
         cl("Sociologia", "Sociologia: conceitos e temas (complemento)", "Desigualdade e estratificação social", "Distinção aristocrática e cultura popular")],
        "**Objetivo:** relacionar manifestações culturais a grupos sociais (H5).\n\n**O que facilita:** a causa está explícita no texto.\n\n**O que dificulta:** o texto mistura duas épocas e dois motivos de rejeição.\n\n" + inep("H5", "fácil", 576),
        "Compare a trajetória da valsa com a do samba e do funk no Brasil: práticas populares rejeitadas pelas elites e depois incorporadas. Peça exemplos atuais.",
        "Ritmos de origem popular ainda enfrentam preconceito e, às vezes, tentativas de proibição, como no debate sobre bailes funk.",
        recp("desc51", "pol51"),
        (desc(51), pol(51), PDF)),
    "52": mc(
        "Texto sobre o movimento **Black Lives Matter** (EUA). Ele vai além de um \"nacionalismo estreito\" que se limita a pedir que negros amem, vivam e comprem de negros e que mantém **homens negros heterossexuais** à frente. O BLM valoriza as vidas de negros e negras **homossexuais e transexuais**, pessoas com deficiência, pessoas **sem documentos** ou com antecedentes criminais, **mulheres** e todos os negros de todo o espectro de gêneros.\n\nA pergunta: em que consiste a reivindicação apresentada?",
        "O movimento quer que **todas as pessoas negras** sejam incluídas, não só os homens heterossexuais que historicamente lideravam: mulheres, LGBTQIA+, pessoas com deficiência, imigrantes sem documentos. É a necessidade de **integrar a diversidade do grupo identitário**. Resposta **B**.",
        {"A": "O texto não fala de manter direitos já conquistados, e sim de incluir quem estava fora.",
         "C": "O texto critica justamente um nacionalismo que se fecha no grupo; não fala de preservar culturas africanas.",
         "D": "É o oposto: o movimento combate o racismo; não defende supremacia de nenhum grupo.",
         "E": "O texto critica a liderança só de homens (modelo androcêntrico)."},
        "Quando o texto faz uma **lista** de grupos, pergunte o que ela quer mostrar. Aqui, a lista mostra a variedade dentro da população negra.",
        [rec("desc52", "correta", "Descomplica"), rec("pol52", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Sociologia", "Sociologia: conceitos e temas (complemento)", "Movimentos sociais", "Black Lives Matter e a interseccionalidade"),
         cl("Sociologia", "Formas de organização social, movimentos sociais, pensamento político e ação do Estado", "A luta pela conquista de direitos pelos cidadãos", "Inclusão de diferentes grupos dentro do movimento negro")],
        "**Objetivo:** reconhecer a reivindicação de um movimento social contemporâneo (H10).\n\n**O que facilita:** a lista de grupos incluídos.\n\n**O que dificulta:** quase nada; as outras alternativas contradizem o texto.\n\n" + inep("H10", "fácil", 583),
        "Apresente o conceito de **interseccionalidade** (raça, gênero, classe, sexualidade) e peça exemplos de como uma pessoa pode sofrer mais de uma forma de discriminação ao mesmo tempo.",
        "O Black Lives Matter ganhou projeção mundial em 2020, após o assassinato de George Floyd por um policial nos EUA, com protestos também no Brasil.",
        recp("desc52", "pol52"),
        (desc(52), pol(52), PDF)),
    "53": mc(
        "Gráfico (Instituto Geológico de SP) com dois tipos de inundação, velocidade × tempo de duração:\n- **inundação brusca**: a velocidade sobe muito rápido, chega a um pico alto e cai logo; dura pouco;\n- **inundação gradual**: a velocidade sobe devagar, tem pico baixo e dura bem mais.\n\nA pergunta: o que condiciona essa diferença de velocidade e duração?",
        "A água escorre mais rápido em **terrenos inclinados**: em vales encaixados e encostas íngremes, a chuva chega de uma vez aos rios, causando enxurradas rápidas e curtas (inundação brusca). Em **áreas planas**, a água se espalha devagar e demora a escoar (inundação gradual). A diferença é condicionada pela **declividade do relevo local**. Resposta **C**.",
        {"A": "A variação da radiação solar ao longo do ano influencia o clima, mas não explica a velocidade da água num evento de cheia.",
         "B": "A temperatura média mensal não determina a velocidade de escoamento.",
         "D": "A tectônica forma o relevo em escala de milhões de anos, mas a velocidade da inundação depende diretamente da **inclinação** do terreno local.",
         "E": "A turbidez (quantidade de sedimentos na água) é efeito da enxurrada, não sua causa."},
        "Velocidade de água correndo = **inclinação**. Pense numa rampa: quanto mais inclinada, mais rápido a água desce.",
        [rec("desc53", "correta", "Descomplica"), rec("ass53", "analise", "Plataforma Assaad"), rec("cnn_clima", "enunciado", "CNN Brasil")],
        [cl("Geografia", "Os domínios naturais e a relação do ser humano com o ambiente", "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Inundação brusca × gradual e declividade do relevo"),
         cl("Geografia", "Os domínios naturais e a relação do ser humano com o ambiente", "As questões ambientais contemporâneas", "Desastres hidrológicos e prevenção")],
        "**Objetivo:** interpretar um gráfico e relacioná-lo a processos naturais (H26).\n\n**O que facilita:** o gráfico é simples.\n\n**O que dificulta:** é preciso associar velocidade da água à forma do relevo, o que o texto não diz. Difícil segundo o INEP.\n\n" + inep("H26", "difícil", 679),
        "Faça um experimento com uma calha ou bandeja inclinada em ângulos diferentes e um copo de água. Meça o tempo que a água leva para escorrer. Relacione com o gráfico.",
        "As enchentes do Rio Grande do Sul em 2024 combinaram inundações graduais (em áreas planas, como Porto Alegre) e enxurradas rápidas (nos vales da serra), exemplo concreto da diferença.",
        recp("desc53", "ass53", "cnn_clima"),
        (desc(53), "https://plataformaassaad.com.br/questao-53-caderno-azul-do-enem-2024/", PDF)),
    "54": mc(
        "Trecho de resenha (revista *Princípios*) do livro de **Miranda Fricker** sobre o poder e a ética do conhecimento. Diz que **grupos dominantes** têm mais **credibilidade** e podem desacreditar testemunhos de membros de outros grupos com base em **preconceito de identidade** (gênero e raça). Assim, \"um falante recebe menos credibilidade devido ao preconceito do ouvinte\".\n\nA pergunta: o preconceito de identidade é responsável por que tipo de injustiça?",
        "\"Epistêmico\" vem de *episteme*, conhecimento. Quando a palavra de alguém vale menos **só por quem ele é**, essa pessoa é prejudicada como fonte de conhecimento: seu testemunho e suas informações são desvalorizados. É a **injustiça epistêmica**, que prejudica as trocas informacionais. Resposta **D**.",
        {"A": "O texto não trata de padrões de beleza ou do corpo.",
         "B": "Não há nada sobre os sentidos ou a visão.",
         "C": "O problema não é impedir emoções, e sim não acreditar no que a pessoa diz.",
         "E": "Desigualdades econômicas podem existir junto, mas o texto fala de **credibilidade** do que se diz, não de bens materiais."},
        "Palavras como \"credibilidade\", \"testemunho\" e \"falante\" indicam que o tema é **conhecimento e comunicação**: daí \"epistêmica\".",
        [rec("desc54", "correta", "Descomplica"), rec("fricker_art", "analise"), rec("pol54", "analise", "Poliedro Resolve")],
        [cl("Filosofia", "Filosofia: períodos e temas (complemento)", "Teoria do conhecimento", "Injustiça epistêmica (Miranda Fricker)"),
         cl("Filosofia", "Filosofia: períodos e temas (complemento)", "Ética e moral", "Preconceito de identidade e credibilidade do testemunho")],
        "**Objetivo:** reconhecer um conceito filosófico contemporâneo a partir do texto (H12).\n\n**O que facilita:** o texto descreve bem o fenômeno.\n\n**O que dificulta:** é preciso saber que \"epistêmico\" se refere a conhecimento.\n\n" + inep("H12", "mediana", 600),
        "Peça exemplos de situações em que alguém não foi levado a sério por causa de gênero, raça, idade ou sotaque (em consultas médicas, na escola, em delegacias). Relacione com o conceito de Fricker.",
        "O conceito de injustiça epistêmica tem sido usado em debates sobre atendimento de mulheres e pessoas negras na saúde e na justiça, quando seus relatos são desacreditados.",
        recp("desc54", "fricker_art"),
        (desc(54), pol(54), PDF)),
    "55": mc(
        "Trecho de **Michel Foucault** (*O corpo utópico*). Ele descreve, com certa ironia, como a alma funcionaria no corpo: aloja-se nele, mas sabe escapar (pelos olhos, nos sonhos, na morte). \"Minha alma durará muito tempo [...] quando meu corpo vier a apodrecer.\" A alma é \"meu corpo luminoso, purificado, virtuoso [...]\".\n\nA pergunta: a que remete a concepção metafísica clássica reforçada no texto?",
        "O trecho separa **alma** (eterna, pura, luminosa) e **corpo** (que apodrece). Essa separação em duas partes opostas, com a alma valendo mais, é o **dualismo** da metafísica clássica (de Platão e, mais tarde, de Descartes). É um **pensamento dicotômico**. Resposta **B**.",
        {"A": "Não há premissas e conclusão formais; o texto descreve uma visão de mundo.",
         "C": "A natureza não é o tema; o tema é a relação corpo-alma.",
         "D": "O texto não monta uma argumentação para provar algo; é uma descrição poética.",
         "E": "Não há crítica à individualidade; a alma é tratada como \"minha\", individual."},
        "\"Dicotomia\" = divisão em duas partes opostas. Corpo × alma, matéria × espírito, sensível × inteligível são as dicotomias clássicas da metafísica.",
        [rec("desc55", "correta", "Descomplica"), rec("pol55", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Filosofia", "Filosofia: períodos e temas (complemento)", "Filosofia antiga", "Dualismo corpo-alma na metafísica clássica"),
         cl("Filosofia", "Filosofia: períodos e temas (complemento)", "Filosofia contemporânea", "Foucault e o corpo utópico")],
        "**Objetivo:** reconhecer o dualismo corpo-alma como concepção metafísica (H3).\n\n**O que facilita:** a oposição alma eterna × corpo que apodrece.\n\n**O que dificulta:** é preciso conhecer o termo \"dicotômico\".\n\n" + inep("H3", "fácil", 574),
        "Compare o trecho com a alegoria da caverna e o *Fédon*, de Platão, e com Descartes (*res cogitans* × *res extensa*). Depois, discuta as críticas contemporâneas a esse dualismo.",
        "Debates sobre mente e cérebro, inteligência artificial e consciência retomam a velha pergunta sobre a relação entre corpo e mente.",
        recp("desc55", "pol55"),
        (desc(55), pol(55), PDF)),
}

if __name__ == "__main__":
    salvar(PROVA, F)

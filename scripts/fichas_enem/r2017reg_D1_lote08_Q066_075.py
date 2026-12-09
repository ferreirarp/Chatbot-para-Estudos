#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 66 a 75."""
from base import cl, mc, salvar
from r2017reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
FOR = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
EST = "Características e transformações das estruturas produtivas"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
HC = "História: períodos e historiografia (complemento)"
FC = "Filosofia: períodos e temas (complemento)"
SC = "Sociologia: conceitos e temas (complemento)"
GC = "Geografia: conceitos e população (complemento)"
POS = "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI"

F = {
    "66": mc(
        "Texto de Émile Bréhier: \"Uma conversação de tal natureza **transforma o ouvinte**; o contato de Sócrates paralisa e embaraça; **leva a refletir sobre si mesmo** [...]\". Os temperamentais, como Alcibíades, sabem que encontrarão junto dele todo o bem de que são capazes, mas fogem porque receiam essa influência, \"que os leva a se censurarem\". É sobretudo aos jovens que Sócrates tenta imprimir sua orientação.\n\nA pergunta: em que se baseava o modo de vida socrático evidenciado no texto?",
        "Sócrates conversava, perguntava e mostrava as contradições do interlocutor, até que ele percebesse a própria ignorância e passasse a pensar por si (a ironia e a maiêutica). Essa \"conversação que transforma\" é o **método dialético**. Resposta **B**.",
        {"A": "Sócrates questionava as crenças tradicionais, inclusive as míticas; não as contemplava.",
         "C": "Relativizar a verdade era próprio dos sofistas; Sócrates buscava a verdade pela investigação.",
         "D": "A retórica (arte de convencer) era ensinada pelos sofistas e criticada por Sócrates, que queria fazer pensar, não persuadir.",
         "E": "Investigar a natureza (a arché) era a preocupação dos pré-socráticos; Sócrates voltou a filosofia para o ser humano e a ética."},
        "O texto fala de \"conversação\" que faz o ouvinte \"refletir sobre si mesmo\". Que método de Sócrates usa o diálogo para isso?",
        recs(66),
        [cl(FIL, FC, "Filosofia antiga", "Sócrates: diálogo, ironia e maiêutica"),
         cl(FIL, FC, "Lógica e argumentação", "Método dialético socrático x retórica sofista")],
        "**Objetivo:** reconhecer o método socrático e distingui-lo de sofistas e pré-socráticos.\n\n**O que facilita:** a palavra \"conversação\".\n\n**O que dificulta:** D (retórica) também envolve fala e persuasão; é preciso saber que Sócrates se opunha aos sofistas."
        + inep(66),
        "Faça um \"diálogo socrático\" na sala: escolha uma pergunta (\"o que é justiça?\") e vá questionando cada definição dada pelos alunos.",
        "Métodos de ensino baseados em perguntas (como os debates e a aprendizagem por investigação) são herdeiros do diálogo socrático.",
        recsp(66),
        fontes(66)),
    "67": mc(
        "Texto de Ernani Carvalho: a maioria dos países ocidentais democráticos adotou o **Tribunal Constitucional** como mecanismo de controle dos demais poderes. Com isso, o governo, além de negociar com o Parlamento, teve de se preocupar em não infringir a Constituição. Essa nova arquitetura institucional viabilizou a **participação do Judiciário nos processos decisórios**.\n\nA pergunta: no caso brasileiro, que consequência teve essa mudança?",
        "No Brasil, o Supremo Tribunal Federal passou a decidir temas que, em princípio, caberiam ao Congresso (por exemplo, ao julgar a constitucionalidade de leis e ao decidir sobre direitos quando o Legislativo não legisla). Esse fenômeno é chamado **judicialização de questões próprias da esfera legislativa**. Resposta **D**.",
        {"A": "No Brasil, os ministros do STF são indicados pelo presidente e aprovados pelo Senado, não eleitos.",
         "B": "O texto não trata das relações entre União, estados e municípios.",
         "C": "O controle feito pelo Tribunal é parte do sistema de freios e contrapesos; ele não o suspende.",
         "E": "O texto fala do papel político do Judiciário, não da carreira de seus funcionários."},
        "Se o Judiciário passa a participar das decisões políticas, que tipo de assunto ele começa a decidir?",
        recs(67),
        [cl(SOC, SC, "Poder, Estado e cidadania", "Judicialização da política e papel do STF"),
         cl(SOC, FOR, "A luta pela conquista de direitos pelos cidadãos", "Controle de constitucionalidade e separação de poderes")],
        "**Objetivo:** compreender o fenômeno da judicialização da política.\n\n**O que facilita:** o texto fala explicitamente da participação do Judiciário nas decisões.\n\n**O que dificulta:** C usa \"freios e contrapesos\", termo conhecido, mas com sentido invertido."
        + inep(67),
        "Peça que a turma pesquise um julgamento recente do STF sobre um tema de grande repercussão e discuta se deveria ser decidido pelo Congresso ou pela Justiça.",
        "Decisões do STF sobre temas como redes sociais, drogas e terras indígenas mantêm vivo o debate sobre os limites entre Judiciário e Legislativo.",
        recsp(67),
        fontes(67)),
    "68": mc(
        "Texto de Rogério Haesbaert sobre gaúchos e baianos no \"novo\" Nordeste: \"Ao destruir uma paisagem de **árvores de troncos retorcidos, folhas e arbustos ásperos sobre os solos ácidos**, não raro laterizados ou tomados pelas formas bizarras dos **cupinzeiros**, essa modernização lineariza\" a paisagem.\n\nA pergunta: o processo descrito ocorre em uma área com predomínio de que vegetação e clima?",
        "Árvores tortas, folhas ásperas, solos ácidos e cupinzeiros descrevem o **Cerrado**, que no oeste da Bahia foi ocupado pela soja de migrantes do Sul. O Cerrado tem vegetação **tropófila** (adaptada a uma estação seca e outra chuvosa) e **clima tropical**. Resposta **A**.",
        {"B": "Vegetação xerófila e clima semiárido descrevem a Caatinga; o \"Nordeste\" do título atrai, mas a paisagem descrita é de cerrado.",
         "C": "Vegetação hidrófila e clima equatorial descrevem a Amazônia, com árvores altas e retas.",
         "D": "Vegetação aciculifoliada (folhas em agulha) e clima subtropical descrevem a Mata de Araucárias, no Sul.",
         "E": "Floresta semidecídua e clima tropical úmido descrevem a Mata Atlântica do interior, sem troncos retorcidos e cupinzeiros típicos."},
        "Troncos retorcidos e cupinzeiros: em que bioma brasileiro essa paisagem é típica?",
        recs(68, ("cerrado", "analise")),
        [cl(GEO, DOM, "Os grandes domínios da vegetação no Brasil e no mundo", "Cerrado: vegetação tropófila e clima tropical"),
         cl(GEO, EST, "Produção e transformação dos espaços agrários", "Expansão da soja no oeste baiano (Matopiba)")],
        "**Objetivo:** identificar o bioma pela descrição da paisagem.\n\n**O que facilita:** os elementos típicos do Cerrado (troncos tortos, cupinzeiros, solo ácido).\n\n**O que dificulta:** o título fala em \"Nordeste\" e leva à Caatinga (B); e a palavra \"tropófila\" pode ser desconhecida."
        + inep(68),
        "Mostre fotos dos biomas brasileiros sem legenda e peça que a turma identifique cada um pelas características da vegetação.",
        "O Cerrado tem registrado altas taxas de desmatamento, sobretudo na região do Matopiba (Maranhão, Tocantins, Piauí e Bahia), segundo o monitoramento do Inpe.",
        recsp(68, "cerrado"),
        fontes(68)),
    "69": mc(
        "Texto de Alexandre Murta: a instalação de uma refinaria obedece a fatores técnicos; um dos mais importantes é a **localização, que deve ser próxima tanto dos centros de consumo como das áreas de produção**. A Petrobras tem refinarias distribuídas estrategicamente pelo país, processando petróleo nacional ou importado.\n\nA pergunta: segundo o texto, qual é o fator determinante para a instalação das refinarias?",
        "Para ficar perto de quem produz o petróleo e de quem consome os derivados, a refinaria precisa estar ligada a eles por oleodutos, portos, rodovias e ferrovias. O fator é a proximidade a **espaços com infraestrutura de circulação**. Resposta **E**.",
        {"A": "O texto não cita empresas petroquímicas; fala de consumo e produção.",
         "B": "A refinaria produz derivados; ela não precisa ficar perto de zonas que os importam.",
         "C": "Polos tecnológicos não são mencionados como fator.",
         "D": "Mão de obra não aparece no texto como critério."},
        "Como o petróleo chega à refinaria e como a gasolina chega ao consumidor? O que é preciso existir entre esses lugares?",
        recs(69),
        [cl(GEO, GC, "Fontes de energia e matriz energética", "Localização de refinarias de petróleo"),
         cl(GEO, EST, "Diferentes formas de organização da produção", "Fatores locacionais da indústria")],
        "**Objetivo:** identificar fatores de localização industrial.\n\n**O que facilita:** o texto diz que a localização deve ser próxima de consumo e produção.\n\n**O que dificulta:** a alternativa certa não repete o texto; exige a inferência de que proximidade depende de transporte."
        + inep(69),
        "Peça que a turma localize num mapa as refinarias brasileiras e observe se ficam perto de portos, grandes cidades ou campos de petróleo.",
        "A discussão sobre transição energética coloca em debate o futuro das refinarias e a ampliação de biocombustíveis no Brasil.",
        recsp(69),
        fontes(69)),
    "70": mc(
        "Texto de Georges Duby sobre a Idade Média: era sobretudo a **lã** que compradores vindos de **Flandres ou da Itália** procuravam por toda parte. Para satisfazê-los, as raças de ovelhas foram melhoradas ao longo do século XIII, e as abadias da Ordem de Cister, com os métodos mais racionais de criação de gado, tiveram papel determinante nisso.\n\nA pergunta: a relação entre aperfeiçoamento pastoril e avanço técnico resultou de quê?",
        "Flandres e as cidades italianas eram os grandes centros de tecelagem da época. A procura de lã por essas cidades, com seus mercadores e artesãos, estimulou a melhoria das ovelhas no campo. Isso resultou do **desenvolvimento da vida urbana**. Resposta **B**.",
        {"A": "A Europa feudal se baseava na servidão, não na escravidão; e o texto não fala em mão de obra.",
         "C": "O texto não trata de impostos.",
         "D": "Não há padronização da produção; há melhoria das raças em lugares diferentes.",
         "E": "O texto não fala de divisão de terras."},
        "Quem procurava a lã? De onde vinham esses compradores e o que faziam com ela?",
        recs(70),
        [cl(HIS, HC, "Idade Média", "Renascimento comercial e urbano e a demanda por lã"),
         cl(HIS, EST, "Diferentes formas de organização da produção", "Abadias cistercienses e técnicas pastoris")],
        "**Objetivo:** relacionar transformações no campo ao crescimento das cidades medievais.\n\n**O que facilita:** a menção a compradores de Flandres e da Itália.\n\n**O que dificulta:** o aluno precisa saber que essas regiões eram centros têxteis urbanos; o texto não diz isso."
        + inep(70),
        "Mostre um mapa das rotas comerciais da Europa no século XIII e peça que a turma localize Flandres, as cidades italianas e as feiras de Champagne.",
        "A Ordem de Cister ainda existe e mantém mosteiros, inclusive no Brasil.",
        recsp(70),
        fontes(70)),
    "71": mc(
        "Infográfico da *Folha de S.Paulo* \"Ranking da eficiência\", com as dez maiores usinas do Brasil, os lagos desenhados na mesma escala, a área alagada (mil km²) e a potência (mil MW): Itaipu 1,4 e 14; **Belo Monte 0,5 e 11,2**; Tucuruí 3,5 e 8,7; Jirau 0,3 e 3,8; Ilha Solteira 1,2 e 3,4; Xingó 0,1 e 3,2; Santo Antônio 0,4 e 3,2; Marimbondo 0,4 e 1,4; Serra da Mesa 1,8 e 1,3; Sobradinho 4,1 e 1,1.\n\nA pergunta: comparando os dados, que característica territorial positiva tem Belo Monte?",
        "Belo Monte é a segunda maior em potência (11,2 mil MW), mas alaga só 0,5 mil km². Isso dá cerca de 22 MW por km² alagado, contra 2,5 de Tucuruí e 0,3 de Sobradinho (só Xingó, bem menor, tem relação mais alta). A vantagem é o **reduzido espaço relativo inundado**. Resposta **A**.",
        {"B": "O infográfico não traz dados de relevo.",
         "C": "Não há dados de urbanização; e a região de Belo Monte, no Pará, não é das mais urbanizadas do país.",
         "D": "O infográfico não mostra parques industriais.",
         "E": "No mapa, Belo Monte fica no centro do Pará, longe das fronteiras."},
        "Divida a potência pela área alagada de algumas usinas. Como fica Belo Monte em comparação com Tucuruí e Sobradinho?",
        recs(71, ("usina_hidro", "analise")),
        [cl(GEO, GC, "Fontes de energia e matriz energética", "Hidrelétricas: potência x área alagada"),
         cl(GEO, DOM, "As questões ambientais contemporâneas", "Impactos territoriais de Belo Monte")],
        "**Objetivo:** ler um infográfico e comparar dados relativos.\n\n**O que facilita:** os desenhos dos lagos na mesma escala mostram a diferença visualmente.\n\n**O que dificulta:** as outras alternativas trazem informações que o infográfico não tem; o aluno precisa se ater aos dados."
        + inep(71),
        "Peça que a turma calcule a relação MW por km² de todas as usinas e monte um novo ranking. Depois, discuta os impactos de Belo Monte que o infográfico não mostra (povos indígenas, vazão do Xingu).",
        "Belo Monte continua cercada de controvérsia: a usina gera bem abaixo da potência máxima na seca, e a redução da vazão na Volta Grande do Xingu afeta povos indígenas e ribeirinhos.",
        recsp(71, "usina_hidro"),
        fontes(71)),
    "72": mc(
        "Texto de José Bueno Conti: \"Trata-se da **perda progressiva da produtividade de biomas inteiros**, afetando parcelas muito expressivas dos domínios **subúmidos e semiáridos** em todas as regiões quentes do mundo.\" Nessas áreas, a pressão vem da retirada da cobertura florestal, do superpastoreio e da mineração descontrolada, levando à incapacidade de sustentar espécies vegetais.\n\nA pergunta: a que processo o texto se refere?",
        "Perda de produtividade do solo em áreas semiáridas e subúmidas, causada por desmatamento, excesso de gado e mineração, até a terra não sustentar mais vegetação: é a **desertificação de ecossistemas**. Resposta **E**.",
        {"A": "Inversão térmica é um fenômeno atmosférico, comum em cidades no inverno; não reduz a produtividade do solo.",
         "B": "Poluição atmosférica afeta o ar, não é o processo descrito.",
         "C": "Eutrofização é o excesso de nutrientes em corpos d'água, o que leva à proliferação de algas.",
         "D": "A mineração aparece como uma das causas, mas o processo descrito é a perda de produtividade do bioma inteiro."},
        "Que processo transforma áreas semiáridas em terras que não produzem mais quase nada?",
        recs(72),
        [cl(GEO, DOM, "As questões ambientais contemporâneas", "Desertificação em áreas semiáridas e subúmidas"),
         cl(GEO, DOM, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Superpastoreio e desmatamento")],
        "**Objetivo:** identificar a desertificação a partir de suas causas e efeitos.\n\n**O que facilita:** as palavras \"semiáridos\" e \"perda de produtividade\".\n\n**O que dificulta:** D cita algo que está no texto (mineração), mas como causa, não como o processo."
        + inep(72),
        "Peça que a turma localize no mapa do Brasil as áreas suscetíveis à desertificação (como o Seridó, Gilbués e Cabrobó) e pesquise ações de recuperação.",
        "Pesquisadores do Inpe e do Cemaden identificaram, em 2023, a primeira área de clima árido do Brasil, no norte da Bahia, sinal da intensificação da secura no semiárido.",
        recsp(72),
        fontes(72)),
    "73": mc(
        "Texto do IBGE (Oliveira e Oliveira): desde o fim do século XX, a mobilidade da população mudou no Brasil e no mundo: **fluxos migratórios redirecionados para as cidades médias**, em vez dos grandes centros; deslocamentos de curta duração e a distâncias menores; movimentos pendulares mais relevantes, não mais restritos às grandes aglomerações.\n\nA pergunta: a redefinição dos fluxos migratórios internos teve como causa a intensificação de qual processo?",
        "Indústrias saíram das grandes metrópoles (como São Paulo) e foram para cidades médias e do interior, em busca de terrenos e mão de obra mais baratos e incentivos fiscais. Os empregos foram junto, e os migrantes também. A causa é a **desconcentração da atividade industrial**. Resposta **D**.",
        {"A": "O campo se modernizou e recebeu capital; não houve descapitalização do setor primário.",
         "B": "A economia informal existe nas grandes e nas médias cidades; ela não explica a mudança de destino dos migrantes.",
         "C": "O texto e o contexto não indicam impostos sobre moradia como causa.",
         "E": "O setor terciário cresceu nas metrópoles; não há saturação que explique o novo fluxo."},
        "Por que alguém deixaria de migrar para São Paulo e iria para uma cidade média do interior? O que essa cidade passou a oferecer?",
        recs(73),
        [cl(GEO, GC, "População e demografia", "Migração interna para cidades médias"),
         cl(GEO, EST, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Desconcentração industrial")],
        "**Objetivo:** relacionar fluxos migratórios a mudanças na localização da indústria.\n\n**O que facilita:** a menção às cidades médias.\n\n**O que dificulta:** o texto não cita a causa; o aluno precisa trazer o conhecimento sobre desconcentração industrial."
        + inep(73),
        "Peça que a turma entreviste familiares sobre migrações: de onde vieram, para onde foram, por quê. Depois, comparem com os fluxos descritos no texto.",
        "Os dados do Censo 2022 mostraram crescimento populacional mais forte em cidades médias e do interior do que em várias capitais.",
        recsp(73),
        fontes(73)),
    "74": mc(
        "Texto de Fanny Tabak: a participação da mulher no processo de decisão política ainda é extremamente limitada em quase todos os países; as mulheres estão **sub-representadas nos órgãos do poder**, numa proporção que não corresponde ao seu peso na população.\n\nA pergunta: no Poder Legislativo brasileiro, a tentativa de reverter essa sub-representação envolveu a implementação, pelo Estado, de quê?",
        "A lei eleitoral brasileira (Lei 9.504/1997) obriga cada partido a reservar no mínimo 30% das vagas de candidatura para cada sexo, na prática para as mulheres. São as **cotas de gênero nas candidaturas partidárias**. Resposta **B**.",
        {"A": "Leis contra a violência doméstica (como a Lei Maria da Penha) protegem as mulheres, mas não tratam da representação política.",
         "C": "Programas de mobilização nas escolas não são a política adotada para o Legislativo.",
         "D": "Propagandas de voto consciente não miram a desigualdade de gênero na representação.",
         "E": "Depois de 2017, a Justiça Eleitoral passou a exigir que parte do dinheiro público de campanha vá para candidatas, mas isso decorre da própria cota de candidaturas, que é a medida central."},
        "Que medida obriga os partidos a lançar mulheres como candidatas?",
        recs(74),
        [cl(SOC, SC, "Gênero e sexualidade", "Sub-representação feminina e cotas de gênero"),
         cl(SOC, FOR, "A luta pela conquista de direitos pelos cidadãos", "Políticas afirmativas na representação política")],
        "**Objetivo:** reconhecer políticas afirmativas de gênero na política brasileira.\n\n**O que facilita:** é a única alternativa que fala de candidaturas.\n\n**O que dificulta:** E pode atrair quem acompanha as regras atuais de financiamento de campanha."
        + inep(74),
        "Peça que a turma levante quantas mulheres há na Câmara Municipal da cidade e na bancada do estado na Câmara dos Deputados e calcule a porcentagem.",
        "Mesmo com as cotas, as mulheres ocupam menos de um quinto das cadeiras da Câmara dos Deputados, e casos de candidaturas \"laranjas\" seguem sendo investigados.",
        recsp(74),
        fontes(74)),
    "75": mc(
        "Notícia da *Folha* (2012): palestinos se reuniram em Ramallah, na Cisjordânia, para acompanhar a votação da resolução que reconheceu a Palestina como **Estado observador não membro** da ONU. Aprovada por 138 dos 193 votos da Assembleia-Geral, a resolução elevou o status palestino; houve festa nas ruas.\n\nA pergunta: o que a resolução referendou?",
        "A votação na Assembleia-Geral mostrou que a maioria dos países apoia o reconhecimento de um Estado palestino. A resolução referendou o **apoio da comunidade internacional à demanda nacional** palestina. Resposta **D**.",
        {"A": "A resolução não definiu fronteiras; elas continuam em disputa.",
         "B": "Uma mudança de status na ONU não muda, por si, a qualidade de vida da população.",
         "C": "Não houve tratado de paz com Israel.",
         "E": "A Palestina virou observadora **não membro**; não foi equiparada aos Estados-membros, que votam na Assembleia."},
        "Repare no tipo de status conquistado: \"observador não membro\". O que mudou de fato, e o que a votação mostrou?",
        recs(75),
        [cl(GEO, FOR, POS, "Reconhecimento da Palestina como Estado observador na ONU"),
         cl(HIS, FOR, POS, "Conflito israelo-palestino e organismos multilaterais")],
        "**Objetivo:** interpretar o significado político de uma resolução da ONU.\n\n**O que facilita:** o número de votos (138 de 193) mostra o apoio.\n\n**O que dificulta:** E parece certa para quem não percebe a diferença entre observador e membro pleno."
        + inep(75),
        "Mostre um mapa da Cisjordânia e de Gaza e discuta o que falta para a Palestina ser um Estado-membro pleno da ONU (decisão do Conselho de Segurança).",
        "Desde 2023, a guerra em Gaza levou mais países a reconhecer formalmente o Estado palestino, mas a adesão plena à ONU segue barrada no Conselho de Segurança.",
        recsp(75),
        fontes(75)),
}

salvar(PROVA, F)

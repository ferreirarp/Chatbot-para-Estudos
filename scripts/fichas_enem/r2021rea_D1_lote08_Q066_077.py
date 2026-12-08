#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 66 a 77."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D1_CD1"
GEO, HIS, SOC, FIL = "Geografia", "História", "Sociologia", "Filosofia"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
GEOP = "Geopolítica e conflitos entre os séculos XIX e XX"
K = "https://old.kuadro.com.br/gabarito/enem%20ppl/2021/"
EH = "https://enemhub.com.br/questao/"


def kq(chave, caminho, desc):
    novo(chave, f"ENEM PPL 2021: {desc}, resolução comentada (Kuadro)", K + caminho, "comentario")
    return K + caminho


u66 = kq("k66", "historia/enem-ppl-2021-o-barroco-foi-o-estilo-das-formas-dr/72465", "o Barroco e a Contrarreforma")
u67 = kq("k67", "historia/enem-ppl-2021-a-produo-de-um-ou-dois-cultivos-de-e/72466", "o legado do colonialismo na África")
u68 = kq("k68", "geografia/enem-ppl-2021-texto-i-o-uso-do-cerrado-pelas-popul/72467", "Cerrado indígena e desenvolvimento sustentável")
u69 = kq("k69", "historia/enem-ppl-2021-em-minas-gerais-pernambuco-e-outras-/72468", "exclusão por qualidade de sangue na América portuguesa")
u70 = kq("k70", "geografia/enem-ppl-2021-existe-um-processo-cada-vez-maior-de/72469", "Castells e a globalização da mão de obra")
u71 = kq("k71", "sociologia/enem-ppl-2021-a-antiga-condio-de-emprego-construa-/72470", "Bauman e o mundo do trabalho")
u72 = kq("k72", "historia/enem-ppl-2021-o-equador-foi-o-primeiro-pas-do-mund/72471", "direitos da natureza no Equador")
u73 = kq("k73", "filosofia/enem-ppl-2021-para-rawls-a-estrutura-bsica-mais-ju/72472", "Rawls e o véu da ignorância")
u74 = kq("k74", "historia/enem-ppl-2021-hoje-o-rio-de-janeiro-famoso-pela-be/72473", "o Rio antes da Reforma Pereira Passos")
u75 = kq("k75", "historia/enem-ppl-2021-lendo-atentamente-os-autos-da-devass/72474", "identidades regionais na Inconfidência Mineira")
u76 = kq("k76", "historia/enem-ppl-2021-polemizando-contra-a-tradicional-tes/72475", "Aristóteles e Hobbes sobre a sociedade")
u77 = kq("k77", "historia/enem-ppl-2021-o-nacionalismo-curdo-um-nacionalismo/72476", "o nacionalismo curdo")
novo("eh69", "ENEM PPL 2021, História: Em Minas Gerais, Pernambuco e outras partes do Brasil (EnemHub)", EH + "enem-2021-ppl-historia-008", "comentario")
novo("eh73", "ENEM PPL 2021, Filosofia: Para Rawls, a estrutura básica mais justa (EnemHub)", EH + "enem-2021-ppl-filosofia-006", "comentario")

F = {
    "66": mc(
        "Texto de L. R. Lopez: o **Barroco** foi o estilo das formas dramáticas, grandiosas, com muito dourado. Exprimiu as incertezas da Idade Moderna e foi **usado pela Igreja da Contrarreforma como propaganda**, para atrair os fiéis pela pompa e magnificência, reproduzindo o Céu nos templos.\n\nA pergunta: o Barroco foi historicamente uma resposta a quê?",
        "A **Contrarreforma** foi a reação da Igreja Católica à **Reforma Protestante** (Lutero, Calvino), que contestou a autoridade do papa, tanto espiritual (doutrina, indulgências) quanto terrena (riqueza e poder político da Igreja). O Barroco, como propaganda da Contrarreforma, respondia a essas **contestações ao poder do papado**. Resposta **A**.",
        {"B": "A Igreja não reagia a oposições ao absolutismo; muitos reis católicos eram aliados da Contrarreforma.",
         "C": "Divisões da nobreza não são a origem do movimento.",
         "D": "A Igreja **condenou** o heliocentrismo (caso Galileu); não reagia a críticas contra ele.",
         "E": "Não se trata de revoltas camponesas contra seitas; o texto liga o Barroco à propaganda da Igreja."},
        "Barroco ↔ **Contrarreforma** ↔ resposta à **Reforma Protestante**. Siga a cadeia de causas.",
        [rec("k66", "correta", "Kuadro")],
        [cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Barroco como arte da Contrarreforma"),
         cl(HIS, HISC, "Idade Moderna", "Reforma Protestante e reação católica")],
        "**Objetivo:** relacionar um estilo artístico ao seu contexto religioso e político.\n\n**O que facilita:** o texto cita a Contrarreforma.\n\n**O que dificulta:** o aluno precisa saber que a Contrarreforma responde à Reforma, e que esta questionava o poder papal; D atrai quem mistura com a revolução científica.\n\n**Dados do INEP:** habilidade H5 (identificar as manifestações ou representações da diversidade do patrimônio cultural e artístico em diferentes sociedades); difícil (cerca de 676 pontos).",
        "Mostre imagens de igrejas barrocas de Minas Gerais e Salvador ao lado de um templo protestante simples. Peça que os alunos expliquem a diferença com base no texto.",
        "As cidades históricas mineiras, com sua arte barroca (Aleijadinho, Ataíde), são patrimônio mundial e recebem turismo religioso em datas como a Semana Santa.",
        recp("k66"),
        (u66,)),
    "67": mc(
        "Texto de A. A. Boahen (*Correio da Unesco*): em 1935, a produção de **um ou dois cultivos de exportação** virou regra na África colonial: cacau na Costa do Ouro, amendoim no Senegal, algodão no Sudão, café em Uganda. O **trabalho forçado** e o **abandono da produção de alimentos** provocaram **desnutrição, fome e epidemias**.\n\nA pergunta: que legado o neocolonialismo deixou nessas áreas, nos termos do texto?",
        "Trabalho forçado, fome e epidemias são violações de direitos básicos: as populações perderam a liberdade e a própria segurança alimentar. O legado foi a **expropriação de direitos humanitários**. Resposta **B**.",
        {"A": "A monocultura de exportação concentrou terras nas mãos de colonos e empresas, não desconcentrou.",
         "C": "Ao contrário: o abandono da produção de alimentos destruiu a autossuficiência.",
         "D": "As técnicas ancestrais de produção de alimentos foram abandonadas, não valorizadas.",
         "E": "As colônias ficaram dependentes das metrópoles; não houve autonomia financeira."},
        "Fome, epidemias e trabalho forçado: pense no que foi **retirado** das populações africanas.",
        [rec("k67", "correta", "Kuadro")],
        [cl(HIS, ORG, GEOP, "Neocolonialismo na África: monocultura de exportação e fome"),
         cl(HIS, DIV, "História cultural dos povos africanos", "Trabalho forçado e destruição da produção de alimentos")],
        "**Objetivo:** identificar consequências do neocolonialismo na África.\n\n**O que facilita:** o texto descreve fome e trabalho forçado.\n\n**O que dificulta:** a expressão \"direitos humanitários\" é pouco usual; os distratores descrevem o contrário do que aconteceu.\n\n**Dados do INEP:** habilidade H18 (analisar diferentes processos de produção ou circulação de riquezas e suas implicações socioespaciais); fácil (cerca de 570 pontos).",
        "Mostre o mapa da partilha da África (Conferência de Berlim) e compare com a pauta de exportação atual de alguns países citados. Discuta a permanência da dependência de poucos produtos.",
        "Muitos países africanos ainda dependem da exportação de poucos produtos primários (cacau, café, minérios), o que os deixa vulneráveis às oscilações de preço no mercado mundial.",
        recp("k67"),
        (u67,)),
    "68": mc(
        "**Texto I:** o uso do **Cerrado** pelos povos indígenas tinha caráter **conservacionista e sagrado**: caça, pesca e coleta só para subsistência; a agricultura abria poucos clarões; o Cerrado era a base da existência desses povos. **Texto II** (Relatório Brundtland): desenvolvimento sustentável é aquele que atende às necessidades do presente **sem comprometer a capacidade das gerações futuras** de atender às suas.\n\nA pergunta: que característica do Texto II amplia a concepção de conservação do Texto I?",
        "O Texto I descreve uma conservação voltada às necessidades **do presente** (subsistência) e ao sagrado. O Texto II acrescenta uma dimensão temporal: pensar nas **gerações futuras**. É a **preocupação com os descendentes**. Resposta **E**.",
        {"A": "Nenhum dos textos defende transformar a natureza em mercadoria.",
         "B": "A valorização cultural (sagrada) da paisagem está no Texto I, não é o que o Texto II acrescenta.",
         "C": "Produção familiar não aparece em nenhum dos textos.",
         "D": "A manutenção da vegetação já está implícita no Texto I; o Texto II não fala de cobertura vegetal."},
        "\"Ampliar\" = acrescentar algo **novo**. Ache no Texto II o que não existe no Texto I: as **gerações futuras**.",
        [rec("k68", "correta", "Kuadro")],
        [cl(GEO, NAT, "Origem e evolução do conceito de sustentabilidade", "Relatório Brundtland e as gerações futuras"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Uso tradicional indígena do Cerrado")],
        "**Objetivo:** comparar concepções de conservação e identificar o elemento novo do conceito de sustentabilidade.\n\n**O que facilita:** a definição de Brundtland é clássica.\n\n**O que dificulta:** B e D descrevem bem o Texto I, mas a pergunta pede o que o Texto II **acrescenta**.\n\n**Dados do INEP:** habilidade H14 (comparar diferentes pontos de vista, presentes em textos analíticos e interpretativos, sobre situação ou fatos de natureza histórico-geográfica); fácil (cerca de 587 pontos).",
        "Peça que os alunos escrevam uma \"carta para o futuro\" explicando como a cidade usa hoje a água ou a vegetação, e o que as próximas gerações vão herdar.",
        "O Cerrado tem registrado altas taxas de desmatamento, e povos indígenas e comunidades tradicionais seguem como guardiões de áreas preservadas do bioma.",
        recp("k68"),
        (u68,)),
    "69": mc(
        "Texto de Stuart Schwartz: em Minas Gerais, Pernambuco e outras partes do Brasil, pessoas **de origem mista** (e até brancos casados com elas) eram **excluídas do governo municipal**, das irmandades leigas, do clero e de certas profissões. Em 1748, a eleição de um homem para a **Câmara de Cachoeira** (BA) foi contestada porque \"sua **qualidade de sangue** ainda era desconhecida\", mesmo ele tendo diploma universitário.\n\nA pergunta: como era marcada a configuração política da América portuguesa no século XVIII?",
        "O texto mostra critérios de \"**pureza de sangue**\" barrando pessoas das **câmaras municipais**, irmandades e clero. A participação nas **instituições locais** era **restrita** pela origem. Resposta **B**.",
        {"A": "A Igreja aparece como uma das instituições que excluíam, não como árbitra de conflitos.",
         "C": "O diploma universitário do candidato **não** bastou; o texto não fala de investimento em educação.",
         "D": "O texto não trata de alforrias.",
         "E": "Havia exclusão de \"certos comércios e profissões\", mas não proibição geral de associações de negócios."},
        "\"Excluídas do governo municipal, das irmandades, do clero...\" = **restrição de participação** nas instituições.",
        [rec("k69", "correta", "Kuadro"), rec("eh69", "enunciado", "EnemHub")],
        [cl(HIS, HISC, "Brasil Colônia", "Pureza de sangue e exclusão nas câmaras municipais coloniais"),
         cl(SOC, SOCC, "Relações étnico-raciais", "Hierarquias raciais na sociedade colonial")],
        "**Objetivo:** reconhecer mecanismos de exclusão política na sociedade colonial.\n\n**O que facilita:** a lista de instituições das quais os mestiços eram excluídos.\n\n**O que dificulta:** C pode atrair por causa do diploma universitário citado.\n\n**Dados do INEP:** habilidade H15 (avaliar criticamente conflitos culturais, sociais, políticos, econômicos ou ambientais ao longo da história); fácil (cerca de 542 pontos).",
        "Explique o que eram os \"estatutos de pureza de sangue\" e as câmaras municipais coloniais. Peça que os alunos comparem com as cotas raciais atuais: o que mudou na lógica de acesso às instituições?",
        "Políticas de ação afirmativa, como as cotas raciais em universidades e concursos (renovadas por lei em 2023), buscam corrigir desigualdades de acesso com raízes históricas como as do texto.",
        recp("k69", "eh69"),
        (u69, EH + "enem-2021-ppl-historia-008")),
    "70": mc(
        "Texto de Manuel Castells (*A sociedade em rede*): há um processo crescente de **globalização da mão de obra especializada**, requisitada no mundo inteiro, que **não seguirá as regras normais** das leis de imigração, do salário e das condições de trabalho.\n\nA pergunta: na globalização, de que depende o tratamento dado ao migrante trabalhador?",
        "Castells diz que a mão de obra **especializada**, por ser muito requisitada, escapa das regras comuns de imigração (vistos facilitados, melhores salários). Quem não é qualificado continua sujeito às barreiras. O tratamento depende da **qualificação profissional**. Resposta **E**.",
        {"A": "O texto não fala da nacionalidade do migrante, e sim da especialização.",
         "B": "Padrão financeiro (renda do migrante) não é o critério citado.",
         "C": "Etnia não aparece no texto.",
         "D": "Desemprego estrutural não é mencionado como fator."},
        "A palavra-chave do texto é **especializada**: o critério é a qualificação.",
        [rec("k70", "correta", "Kuadro")],
        [cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Migração de mão de obra qualificada na globalização"),
         cl(GEO, GEOC, "População e demografia", "Seletividade das políticas migratórias")],
        "**Objetivo:** reconhecer a seletividade dos fluxos migratórios na globalização.\n\n**O que facilita:** \"mão de obra especializada\" aparece duas vezes.\n\n**O que dificulta:** A e C (origem e etnia) são fatores reais de discriminação de migrantes, mas não são os citados no texto.\n\n**Dados do INEP:** habilidade H14 (comparar diferentes pontos de vista sobre situações de natureza histórico-geográfica); fácil (cerca de 546 pontos).",
        "Compare o tratamento dado a um engenheiro de software estrangeiro e a um refugiado sem qualificação formal num país rico. Discuta se é justo e por que os países agem assim.",
        "Países ricos criam vistos especiais para profissionais de tecnologia e saúde enquanto endurecem regras contra migrantes pouco qualificados e refugiados.",
        recp("k70"),
        (u70,)),
    "71": mc(
        "Entrevista com **Zygmunt Bauman**: a **antiga condição de emprego** permitia planejar a vida; trabalhadores e patrões sabiam que se encontrariam amanhã e no ano seguinte, pois **dependiam um do outro**; podiam brigar, mas chegavam a um *modus vivendi* (acordo de convivência). **Nada disso existe hoje**: a maioria das pessoas **não pode planejar o futuro**.\n\nA pergunta: a que repercussão das mudanças no mundo do trabalho Bauman se refere?",
        "Bauman descreve a passagem de um trabalho **estável e previsível** para outro em que não se pode planejar. É a **instabilidade das relações contemporâneas**, ideia central da sua \"modernidade líquida\". Resposta **D**.",
        {"A": "O texto diz que os conflitos de antes acabavam em acordo; não destaca aumento da conflituosidade hoje.",
         "B": "Sindicatos não são mencionados.",
         "C": "O texto não fala de métodos produtivos.",
         "E": "O tema é a incerteza, não a consolidação das camadas sociais."},
        "Bauman = **modernidade líquida**: nada é sólido nem duradouro, nem o emprego.",
        [rec("k71", "correta", "Kuadro")],
        [cl(SOC, SOCC, "Trabalho e sociedade", "Bauman: precarização e incerteza no trabalho"),
         cl(SOC, SOCC, "Teoria sociológica clássica", "Modernidade líquida e instabilidade das relações")],
        "**Objetivo:** compreender a análise de Bauman sobre as transformações do trabalho.\n\n**O que facilita:** \"nada disso existe hoje\" e \"não pode planejar seu futuro\".\n\n**O que dificulta:** A usa a palavra \"brigar\" do texto em sentido diferente.\n\n**Dados do INEP:** habilidade H16 (identificar registros sobre o papel das técnicas e tecnologias na organização do trabalho e/ou da vida social); dificuldade mediana (cerca de 613 pontos).",
        "Peça que os alunos entrevistem alguém da família sobre quanto tempo ficou no primeiro emprego e comparem com a realidade de jovens trabalhadores hoje (contratos temporários, aplicativos).",
        "O trabalho por aplicativos e a chamada \"uberização\" são exemplos atuais da instabilidade descrita por Bauman, e sua regulamentação está em debate no Brasil.",
        recp("k71"),
        (u71,)),
    "72": mc(
        "Texto de Porto-Gonçalves e Quental: o **Equador** foi o primeiro país a pôr os **direitos da natureza** na Constituição. O **movimento indígena-camponês-ambientalista** rejeitou a exploração de petróleo no Parque Nacional Yasuní; o governo de Rafael Correa acatou a reivindicação, numa proposta que não dependia de compensação dos países ricos.\n\nA pergunta: a ação do governo foi resultado de uma mobilização marcada por quê?",
        "Quem rejeitou a exploração de petróleo e pressionou o governo foi o **movimento indígena-camponês-ambientalista**. A mobilização foi marcada pelo **protagonismo dos povos originários**. Resposta **A**.",
        {"B": "Não houve imposição de juízes; houve pressão de movimento social.",
         "C": "O petróleo existia; a decisão foi **não explorá-lo**, não houve redução de recursos.",
         "D": "A mobilização se opunha à exploração comercial, não a promovia.",
         "E": "O texto destaca que a proposta **não** se baseou em compensação dos países ricos."},
        "Ache no texto **quem** se mobilizou: \"movimento indígena-camponês-ambientalista\".",
        [rec("k72", "correta", "Kuadro")],
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Direitos da natureza na Constituição do Equador"),
         cl(SOC, SOCC, "Movimentos sociais", "Protagonismo indígena na defesa do Yasuní")],
        "**Objetivo:** reconhecer o papel dos movimentos indígenas em conquistas socioambientais.\n\n**O que facilita:** o sujeito da mobilização está explícito.\n\n**O que dificulta:** E inverte uma informação do texto.\n\n**Dados do INEP:** habilidade H12 (analisar o papel da justiça como instituição na organização das sociedades); fácil (cerca de 571 pontos).",
        "Apresente o conceito andino de *sumak kawsay* (bem viver) e discuta: a natureza pode ter direitos? Compare com o artigo 225 da Constituição brasileira.",
        "Em 2023, os equatorianos aprovaram em plebiscito a interrupção da exploração de petróleo em parte do Yasuní, decisão inédita no mundo.",
        recp("k72"),
        (u72,)),
    "73": mc(
        "Texto sobre **John Rawls**: a estrutura básica mais justa de uma sociedade é aquela que alguém escolheria **se não soubesse qual seria seu papel** no sistema de cooperação dessa sociedade.\n\nA pergunta: como se chama essa posição hipotética?",
        "Rawls propõe imaginar pessoas escolhendo as regras da sociedade numa \"posição original\", **sem saber** se serão ricas ou pobres, homens ou mulheres, saudáveis ou doentes. Esse desconhecimento é o **véu da ignorância**: como ninguém sabe onde vai cair, todos escolhem regras justas para todos. Resposta **C**.",
        {"A": "O reino de Deus é conceito teológico (Agostinho), não de Rawls.",
         "B": "Utopia (Thomas More) é a sociedade ideal imaginada, não uma posição de escolha sob ignorância.",
         "D": "O estado de natureza é conceito dos contratualistas clássicos (Hobbes, Locke, Rousseau), situação anterior ao Estado.",
         "E": "O cálculo da felicidade é do utilitarismo (Bentham), que Rawls justamente critica."},
        "\"Se não soubesse\" = **ignorância** sobre o próprio lugar na sociedade = **véu da ignorância**.",
        [rec("k73", "correta", "Kuadro"), rec("eh73", "enunciado", "EnemHub")],
        [cl(FIL, FILC, "Filosofia política", "John Rawls: posição original e véu da ignorância"),
         cl(FIL, FILC, "Ética e moral", "Teoria da justiça como equidade")],
        "**Objetivo:** reconhecer um conceito central da filosofia política contemporânea.\n\n**O que facilita:** a pista \"se não soubesse\".\n\n**O que dificulta:** a questão é conceitual pura; quem não conhece Rawls tende a marcar D (estado de natureza), conceito contratualista mais estudado. Por isso foi uma das mais difíceis da prova.\n\n**Dados do INEP:** habilidade H12 (analisar o papel da justiça como instituição na organização das sociedades); dificílima (cerca de 744 pontos).",
        "Faça a dinâmica: a turma decide regras de distribuição de notas ou de lanches **antes** de sortear quem vai ficar com cada papel. Depois, discuta por que as regras escolhidas tendem a ser mais justas.",
        "Debates sobre renda básica, cotas e tributação progressiva costumam recorrer a Rawls para justificar políticas que beneficiam os menos favorecidos.",
        recp("k73", "eh73"),
        (u73, EH + "enem-2021-ppl-filosofia-006")),
    "74": mc(
        "Texto da *Revista de História*: hoje o Rio é a \"Cidade Maravilhosa\", mas antes da **Reforma Pereira Passos** os estrangeiros a chamavam de **\"Porto Sujo\"** e **\"Cidade da Morte\"**. Navios evitavam a Baía de Guanabara; em 1895, 333 dos 340 marinheiros do navio italiano *Lombardia* pegaram **febre amarela**, e 234 morreram.\n\nA pergunta: que fatores explicam esses apelidos?",
        "\"Porto Sujo\" e \"Cidade da Morte\" se explicam por **epidemias** (febre amarela, varíola, peste) e falta de saneamento, agravadas pela **ocupação desordenada**: cortiços superlotados, ruas estreitas, lixo e esgoto a céu aberto. A Reforma Pereira Passos atacou justamente isso. Resposta **B**.",
        {"A": "Dívidas da cidade não explicam o medo dos navios de atracar.",
         "C": "Os apelidos e o exemplo do navio falam de doença, não de crime.",
         "D": "Pobreza contribuía para as condições sanitárias, mas corrupção política não explica os apelidos.",
         "E": "Imigração e êxodo rural ajudaram a lotar a cidade, mas não são, em si, o motivo de \"sujo\" e \"morte\"."},
        "\"Sujo\" + \"morte\" + febre amarela = **insalubridade**. Junte com a causa urbana: **ocupação desordenada**.",
        [rec("k74", "correta", "Kuadro")],
        [cl(HIS, ORG, "Vida urbana", "Insalubridade no Rio e a Reforma Pereira Passos"),
         cl(HIS, HISC, "Brasil República (1889-1930)", "Epidemias e reformas urbanas no início do século XX")],
        "**Objetivo:** relacionar apelidos históricos às condições sanitárias da cidade.\n\n**O que facilita:** o exemplo da febre amarela.\n\n**O que dificulta:** E e D trazem fatores reais do período, mas que não explicam diretamente os apelidos.\n\n**Dados do INEP:** habilidade H26 (identificar em fontes diversas o processo de ocupação dos meios físicos e as relações da vida humana com a paisagem); fácil (cerca de 550 pontos).",
        "Ligue a Reforma Pereira Passos, a campanha de Oswaldo Cruz e a Revolta da Vacina (1904). Discuta quem foi beneficiado e quem foi expulso do centro (origem de favelas nos morros).",
        "Surtos de dengue, chikungunya e febre amarela silvestre e a falta de saneamento em áreas urbanas mostram que a relação entre ocupação desordenada e doenças continua atual.",
        recp("k74"),
        (u74,)),
    "75": mc(
        "Texto de Jancsó e Pimenta: nos **Autos da devassa da Inconfidência Mineira**, os envolvidos se identificam como **\"filhos de Minas\"**, **\"naturais de Minas\"**; a terra era o **\"País de Minas\"**, vista como \"continente\" ou como capitania.\n\nA pergunta: que característica do domínio português na América a identificação revela?",
        "Os inconfidentes não se viam como \"brasileiros\": sua identidade era **regional** (\"País de Minas\"). Isso mostra que a América portuguesa era um conjunto de **capitanias pouco integradas entre si**, cada uma ligada diretamente a Lisboa: a **fragmentação do território** sob controle metropolitano. Resposta **C**.",
        {"A": "Os inconfidentes eram letrados, mas o texto trata de identidade regional, não de atividade intelectual.",
         "B": "As ordens religiosas não são mencionadas.",
         "D": "Os inconfidentes conheciam as ideias revolucionárias (a independência dos EUA); o texto não trata disso.",
         "E": "O texto não fala de povos nativos nem de aculturação."},
        "\"País de Minas\" em vez de \"Brasil\": a identidade era **regional**, sinal de um território fragmentado.",
        [rec("k75", "correta", "Kuadro")],
        [cl(HIS, ORG, "Formação territorial brasileira", "Identidades regionais na América portuguesa"),
         cl(HIS, HISC, "Brasil Colônia", "Inconfidência Mineira e a ideia de \"País de Minas\"")],
        "**Objetivo:** reconhecer a fragmentação territorial e identitária da colônia.\n\n**O que facilita:** as expressões \"filhos de Minas\" e \"País de Minas\".\n\n**O que dificulta:** é preciso inferir uma característica do domínio português a partir de uma identidade regional; D atrai quem associa a Inconfidência às revoluções europeias.\n\n**Dados do INEP:** habilidade H13 (analisar a atuação dos movimentos sociais que contribuíram para mudanças ou rupturas em processos de disputa pelo poder); dificuldade mediana (cerca de 632 pontos).",
        "Mostre um mapa das capitanias no século XVIII e discuta como as pessoas se deslocavam e se comunicavam. Pergunte: quando surgiu a ideia de ser \"brasileiro\"?",
        "Identidades regionais fortes (\"mineiro\", \"gaúcho\", \"baiano\") continuam marcando o Brasil, e debates sobre o pacto federativo retomam a tensão entre regiões e o poder central.",
        recp("k75"),
        (u75,)),
    "76": mc(
        "Texto de U. Nicolau: contra a tese de **Aristóteles**, que via a sociedade como resultado de um **instinto primordial** (o homem é \"animal político\"), **Hobbes** sustenta que no ser humano **não existe sociabilidade instintiva**: entre os indivíduos há só uma mistura de **temor e necessidade**, que, sem a disciplina do **Estado**, geraria violências sem fim.\n\nA pergunta: qual é, respectivamente, a posição de Aristóteles e de Hobbes sobre a constituição da sociedade civil?",
        "Para **Aristóteles**, a sociedade **realiza a natureza** humana: o homem é naturalmente político. Para **Hobbes**, a sociedade é um **artifício** (o contrato e o Estado) criado para **conter** a natureza humana violenta. Resposta **B**.",
        {"A": "Aristóteles não vê a sociedade como instrumento **artificial**; para ele, ela é natural.",
         "C": "Para Aristóteles, a sociedade não é resultado involuntário; e Hobbes fala em disciplinar os impulsos, não em anulá-los.",
         "D": "Nenhum dos dois define a sociedade como desejo da maioria.",
         "E": "\"Expressão da vontade dos governados\" lembra Rousseau ou Locke; Hobbes fala de um poder que disciplina pelo temor."},
        "Aristóteles: sociedade = **natureza** (animal político). Hobbes: sociedade = **artifício** (contrato) contra a guerra de todos contra todos.",
        [rec("k76", "correta", "Kuadro")],
        [cl(FIL, FILC, "Filosofia política", "Natureza x artifício: Aristóteles e Hobbes sobre a sociedade"),
         cl(FIL, FILC, "Filosofia moderna", "Contratualismo de Hobbes")],
        "**Objetivo:** comparar as concepções de Aristóteles e Hobbes sobre a origem da sociedade.\n\n**O que facilita:** o texto apresenta as duas posições.\n\n**O que dificulta:** as alternativas são longas e misturam termos de vários filósofos (A e E).\n\n**Dados do INEP:** habilidade H14 (comparar diferentes pontos de vista sobre situações de natureza histórico-geográfica); dificuldade mediana (cerca de 659 pontos).",
        "Monte um quadro comparativo Aristóteles x Hobbes x Locke x Rousseau (natureza humana, origem da sociedade, papel do Estado). Peça exemplos atuais que cada um usaria para defender sua tese.",
        "Debates sobre segurança pública e o tamanho do poder do Estado frequentemente retomam, mesmo sem citá-lo, o argumento hobbesiano de que sem Estado forte haveria caos.",
        recp("k76"),
        (u76,)),
    "77": mc(
        "Entrevista com Luiz Antônio Araújo: o **nacionalismo curdo** é antigo; os curdos têm língua, cultura, história e tradição próprias. O **Curdistão** chegou a existir no papel num tratado do início dos anos 1920, mas o acordo foi quebrado porque **não interessava aos turcos, ao Irã, à Grã-Bretanha e à França**.\n\nA pergunta: qual é um empecilho para a autodeterminação dessa nação?",
        "Os curdos formam uma nação, mas sem Estado: seu território ficou **dividido entre vários países** (Turquia, Irã, Iraque e Síria), e nenhum deles quer ceder parte de seu território. A **distribuição da população por diferentes países** é o grande obstáculo. Resposta **D**.",
        {"A": "O obstáculo não é natural (montanhas, rios), e sim político.",
         "B": "O petróleo pesa na região, mas o texto não fala de controle religioso sobre reservas.",
         "C": "Os curdos mantêm língua própria; o texto não fala de imposição de idioma europeu.",
         "E": "A divisão do território foi feita por Estados e potências coloniais, não por grupos fundamentalistas."},
        "**Nação** (povo com cultura comum) ≠ **Estado** (território soberano). Os curdos são uma nação **dividida entre Estados**.",
        [rec("k77", "correta", "Kuadro")],
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Questão curda: nação sem Estado"),
         cl(HIS, ORG, GEOP, "Partilha do Oriente Médio após a Primeira Guerra")],
        "**Objetivo:** compreender a questão curda como conflito entre nação e Estado.\n\n**O que facilita:** o texto cita Turquia, Irã e as potências.\n\n**O que dificulta:** E e B usam temas comuns sobre Oriente Médio (fundamentalismo, petróleo) que atraem respostas por associação.\n\n**Dados do INEP:** habilidade H7 (identificar os significados histórico-geográficos das relações de poder entre as nações); difícil (cerca de 712 pontos).",
        "Mostre num mapa a área de população curda e as fronteiras de Turquia, Irã, Iraque e Síria. Compare com outras nações sem Estado (palestinos, bascos, catalães).",
        "Os curdos tiveram papel central na guerra contra o Estado Islâmico na Síria e no Iraque, e o PKK anunciou em 2025 o fim da luta armada contra a Turquia.",
        recp("k77"),
        (u77,)),
}

salvar(PROVA, F)

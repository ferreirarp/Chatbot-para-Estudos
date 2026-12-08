#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 46 a 55."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D1_CD1"
GEO, HIS, SOC, FIL = "Geografia", "História", "Sociologia", "Filosofia"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
REP = "Representação espacial"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
K = "https://old.kuadro.com.br/gabarito/enem%20ppl/2021/"


def kq(chave, caminho, desc):
    novo(chave, f"ENEM PPL 2021: {desc}, resolução comentada (Kuadro)", K + caminho, "comentario")
    return K + caminho


u46 = kq("k46", "geografia/enem-ppl-2021-a-riqueza-que-fez-de-manaus-uma-cida/72394", "a borracha e a riqueza de Manaus")
u47 = kq("k47", "geografia/enem-ppl-2021-a-imagem-ou-modelo-ou-seja-toda-cons/72397", "Raffestin e a cartografia como instrumento de poder")
u48 = kq("k48", "geografia/enem-ppl-2021-uma-nova-modalidade-de-conservao-sur/72399", "Diegues e as origens do ambientalismo")
u49 = kq("k49", "sociologia/enem-ppl-2021-cargos-nas-reas-de-educao-sade-arte-/72402", "profissões ameaçadas pela tecnologia")
u50 = kq("k50", "sociologia/enem-ppl-2021-texto-i-uma-estranha-loucura-apossa-/72405", "Lafargue, Wilde e o trabalho")
u51 = kq("k51", "historia/enem-ppl-2021-foi-no-sculo-xviii-nas-terras-de-uma/72436", "o tombamento de Sobral (CE)")
u52 = kq("k52", "sociologia/enem-ppl-2021-com-direitos-civis-mas-sem-direitos-/72437", "cidadania na Primeira República")
u53 = kq("k53", "geografia/enem-ppl-2021-em-finais-do-sculo-xix-o-boom-da-exp/72438", "a correria na Amazônia da borracha")
u54 = kq("k54", "historia/enem-ppl-2021-entre-as-muitas-batalhas-destaca-se-/72439", "Rosa Parks e o boicote aos ônibus de Montgomery")
u55 = kq("k55", "geografia/enem-ppl-2021-nos-romances-clssicos-do-sculo-xix-s/72440", "Piketty, capital e renda nos romances do século XIX")

F = {
    "46": mc(
        "Texto da *National Geographic*: a riqueza que fez de **Manaus** uma cidade cosmopolita veio da **seringueira**. No fim do século XIX, a borracha causou furor num mundo em **expansão industrial**. Em 1920, o látex respondia por um quarto das exportações brasileiras e saía da Amazônia direto para a **Europa e os Estados Unidos**, onde **fábricas** produziam de espartilhos a zepelins.\n\nA pergunta: que papéis essa atividade deu ao Brasil e à Europa, respectivamente?",
        "O Brasil extraía e exportava o **látex** (matéria-prima); a Europa (e os EUA) o transformavam, nas fábricas, em produtos novos da era industrial, de molas a zepelins. Brasil = **provedor de matéria-prima**; Europa = **produtor de inovação tecnológica**. É a divisão internacional do trabalho típica da época. Resposta **D**.",
        {"A": "O texto não fala de formação de mão de obra em nenhum dos lados.",
         "B": "Os papéis estão invertidos e errados: o Brasil não fornecia manufaturados, e a Europa não distribuía produção artesanal, e sim industrial.",
         "C": "A extração do látex não renovou técnicas; e a Europa não despachava insumos, ela os **recebia**.",
         "E": "\"Criador de trocas\" e \"inventor de câmbios\" não descrevem a relação produtiva mostrada no texto."},
        "**Divisão internacional do trabalho** (séc. XIX-XX): periferia exporta matéria-prima; centro industrializa e inova.",
        [rec("k46", "correta", "Kuadro")],
        [cl(HIS, EST, "Economia agro-exportadora brasileira", "Ciclo da borracha e divisão internacional do trabalho"),
         cl(GEO, EST, "Diferentes formas de organização da produção", "Extrativismo amazônico e indústria europeia")],
        "**Objetivo:** reconhecer a posição do Brasil na divisão internacional do trabalho durante o ciclo da borracha.\n\n**O que facilita:** o texto mostra a borracha saindo crua e virando produto nas fábricas estrangeiras.\n\n**O que dificulta:** C mistura um termo correto (extrativismo) com papéis trocados.\n\n**Dados do INEP:** habilidade H18 (analisar diferentes processos de produção ou circulação de riquezas e suas implicações socioespaciais); fácil (cerca de 539 pontos).",
        "Mostre fotos do Teatro Amazonas e compare com as condições de vida dos seringueiros. Pergunte: quem ficou com a riqueza da borracha? Depois, discuta por que o ciclo terminou (concorrência das plantações asiáticas).",
        "O Brasil continua exportando sobretudo commodities (soja, minério, petróleo) e importando produtos de alta tecnologia, debate presente nas discussões sobre reindustrialização.",
        recp("k46"),
        (u46,)),
    "47": mc(
        "Texto do geógrafo Claude Raffestin: **a imagem ou modelo**, isto é, toda construção da realidade, **é um instrumento de poder**, desde as origens do homem. Passamos a agir mais sobre as imagens (simulacros) do que sobre os próprios objetos. Seria possível estudar os **sistemas de representação** em ligação com **as classes que detinham o poder** ao longo da história.\n\nA pergunta: nessa perspectiva, a cartografia moderna passou a representar a Terra dando ênfase a quê?",
        "Se toda representação é instrumento de poder, o mapa não é neutro: ele mostra o mundo do ponto de vista de quem o produz. A cartografia moderna, feita pelas potências europeias, colocou em destaque as **áreas de domínio hegemônico** (a Europa no centro e ampliada, as colônias como territórios a controlar). Resposta **B**.",
        {"A": "Escala é recurso técnico (grau de redução do real); o texto trata de poder, não de escala.",
         "C": "A cartografia moderna é posterior ao heliocentrismo; não enfatiza a teoria geocêntrica.",
         "D": "Projeções equivalentes buscam preservar áreas, o oposto de privilegiar o centro de poder; e o texto não trata de tipos de projeção.",
         "E": "Legendas coloridas são recurso gráfico, sem relação com a tese do texto."},
        "Leia a tese: **representação = poder**. A alternativa certa liga o mapa a **quem domina**.",
        [rec("k47", "correta", "Kuadro")],
        [cl(GEO, REP, "Projeções cartográficas", "Cartografia como instrumento de poder (Raffestin)"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Território e poder na representação do espaço")],
        "**Objetivo:** compreender a cartografia como construção ideológica.\n\n**O que facilita:** o texto liga representação e classes dominantes.\n\n**O que dificulta:** D (projeções) e A (escalas) usam termos técnicos de cartografia que atraem quem não leu a tese do texto.\n\n**Dados do INEP:** habilidade H7 (identificar os significados histórico-geográficos das relações de poder entre as nações); difícil (cerca de 670 pontos).",
        "Compare um mapa-múndi de Mercator com a projeção de Peters e com um mapa \"de cabeça para baixo\" (como o *América invertida*, de Torres García). Pergunte: por que a Europa aparece no alto e no centro?",
        "Plataformas como o Google Maps também fazem escolhas de representação (fronteiras disputadas aparecem de forma diferente conforme o país do usuário), mostrando que o mapa segue sendo ferramenta política.",
        recp("k47"),
        (u47,)),
    "48": mc(
        "Texto de Antônio Carlos Diegues: no **Terceiro Mundo**, uma nova forma de conservação nasceu da união entre movimentos de camponeses, pescadores, ribeirinhos e povos da floresta com ambientalistas para quem a crise ambiental está ligada à **crise do modelo de desenvolvimento**, à miséria e à degradação. Nos **países do Norte**, o ambientalismo surgiu da **rejeição do industrialismo e de seus valores consumistas**, nasceu \"com a opulência das nações ricas\" e raramente incluiu a pobreza.\n\nA pergunta: tanto nos países centrais quanto nos periféricos, o que deu origem aos movimentos ambientalistas?",
        "As motivações são diferentes (no Norte, o excesso de consumo; no Sul, a miséria e a degradação), mas a origem é a mesma: o **modelo de desenvolvimento** em vigor. No Norte, por sua **expansão** (industrialismo, opulência, consumismo); no Sul, por sua **exaustão** (crise, miséria). Resposta **D**.",
        {"A": "O texto não fala de cooperação científica.",
         "B": "Os movimentos socialistas não são mencionados como origem do ambientalismo.",
         "C": "O texto não trata da divisão geopolítica (Guerra Fria) como causa.",
         "E": "A luta pela terra aparece só nos países periféricos, e não como problema \"resolvido\"."},
        "Quando a pergunta diz \"**tanto** nos centrais **quanto** nos periféricos\", procure a causa comum por trás das diferenças.",
        [rec("k48", "correta", "Kuadro")],
        [cl(GEO, NAT, "Origem e evolução do conceito de sustentabilidade", "Ambientalismo no Norte e no Sul segundo Diegues"),
         cl(SOC, SOCC, "Movimentos sociais", "Socioambientalismo de povos tradicionais")],
        "**Objetivo:** comparar as origens do ambientalismo em países centrais e periféricos.\n\n**O que facilita:** o texto descreve as duas origens.\n\n**O que dificulta:** a resposta exige abstrair (expansão = Norte, exaustão = Sul); nenhuma alternativa repete palavras do texto.\n\n**Dados do INEP:** habilidade H10 (reconhecer a dinâmica da organização dos movimentos sociais e a importância da participação da coletividade na transformação da realidade histórico-geográfica); difícil (cerca de 687 pontos).",
        "Apresente Chico Mendes e as reservas extrativistas como exemplo do ambientalismo do Sul, e o Greenpeace dos anos 1970 como exemplo do Norte. Peça que os alunos comparem as bandeiras de cada um.",
        "O conceito de \"justiça climática\" (os países mais pobres sofrem mais os efeitos de uma crise causada sobretudo pelos ricos) está no centro das conferências do clima, como a COP30 em Belém.",
        recp("k48"),
        (u48,)),
    "49": mc(
        "Reportagem da BBC sobre estudo da Universidade de Oxford: cargos em **educação, saúde, arte, mídia, gestão, negócios e finanças** têm maior chance de sobreviver aos avanços da tecnologia. A informatização continuará eliminando profissões, principalmente as que **não exigem habilidades criativas**, sociais e de percepção espacial sofisticada.\n\nA pergunta: a análise é determinista porque restringe a áreas específicas o uso de qual característica?",
        "O texto supõe que **criatividade** só existe em certas áreas (arte, educação, gestão...) e que as demais profissões não a exigem, por isso seriam substituídas. Restringir a **capacidade inventiva** a algumas áreas é o traço determinista: qualquer trabalho pode envolver criatividade. Resposta **B**.",
        {"A": "Segurança previdenciária não aparece no texto.",
         "C": "Estabilidade no emprego não é a característica restringida pelo texto.",
         "D": "\"Atividade qualificada\" é amplo e o texto não diz que só as áreas citadas são qualificadas; ele fala de habilidades criativas.",
         "E": "Formalidade (carteira assinada) não é discutida."},
        "Ache no texto a **característica** que separa quem \"sobrevive\" de quem é eliminado: habilidades **criativas**.",
        [rec("k49", "correta", "Kuadro")],
        [cl(SOC, SOCC, "Trabalho e sociedade", "Automação, desemprego tecnológico e determinismo"),
         cl(SOC, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Profissões ameaçadas pela informatização")],
        "**Objetivo:** reconhecer uma visão determinista sobre tecnologia e trabalho.\n\n**O que facilita:** o texto cita \"habilidades criativas\".\n\n**O que dificulta:** o termo \"caráter determinista\" assusta; e D (atividade qualificada) parece sinônimo.\n\n**Dados do INEP:** habilidade H20 (selecionar argumentos favoráveis ou contrários às modificações impostas pelas novas tecnologias à vida social e ao mundo do trabalho); fácil (cerca de 591 pontos).",
        "Peça que os alunos escolham uma profissão \"ameaçada\" (caixa, motorista, operador de telemarketing) e listem situações em que ela exige criatividade ou relação humana. O exercício desmonta o determinismo.",
        "A inteligência artificial generativa passou a afetar justamente profissões ditas \"criativas\" (ilustração, redação, tradução), o que contradiz previsões como a do estudo citado.",
        recp("k49"),
        (u49,)),
    "50": mc(
        "**Texto I** (Paul Lafargue, *O direito à preguiça*): uma **estranha loucura** domina os operários do capitalismo: **o amor pelo trabalho**, levado até o **esgotamento das forças vitais** do indivíduo e de sua prole. **Texto II** (Oscar Wilde): \"Vivemos numa época em que as pessoas são **tão trabalhadoras que ficam estúpidas**\".\n\nA pergunta: a que conceito sociológico apontam os textos?",
        "Os dois textos falam de um trabalho que **esgota e embrutece** quem o faz, e que o trabalhador abraça como se fosse paixão, sem perceber que trabalha contra si. É o conceito de **alienação** (Marx): o trabalhador se afasta de si mesmo, do produto e da consciência de sua condição. Resposta **A**.",
        {"B": "Higienismo é o movimento de saúde pública e controle sanitário das cidades; não é o tema.",
         "C": "Passividade é ideia vaga; os textos falam de trabalho excessivo, não de inércia.",
         "D": "Emancipação seria a libertação do trabalhador, o oposto do que os textos descrevem.",
         "E": "Mercantilização (transformar algo em mercadoria) tem relação com o capitalismo, mas os textos destacam a perda de si e o embrutecimento pelo trabalho."},
        "\"Loucura\", \"estúpidas\", trabalhar até o esgotamento **por paixão**: o trabalhador não percebe sua situação. Isso é **alienação**.",
        [rec("k50", "correta", "Kuadro")],
        [cl(SOC, SOCC, "Trabalho e sociedade", "Alienação do trabalho na sociedade capitalista"),
         cl(SOC, SOCC, "Teoria sociológica clássica", "Marx e a crítica ao trabalho alienado")],
        "**Objetivo:** associar críticas ao trabalho no século XIX ao conceito de alienação.\n\n**O que facilita:** é conceito muito cobrado no ENEM.\n\n**O que dificulta:** E (mercantilização) também é conceito marxista.\n\n**Dados do INEP:** habilidade H14 (comparar diferentes pontos de vista sobre situações de natureza histórico-geográfica); facílima (cerca de 525 pontos).",
        "Mostre a cena da linha de montagem de *Tempos modernos* (Chaplin) e peça que os alunos expliquem, com as próprias palavras, o que é alienação a partir dela.",
        "O debate sobre a semana de quatro dias, o fim da escala 6x1 e o *burnout* retoma a crítica ao excesso de trabalho feita por Lafargue.",
        recp("k50"),
        (u50,)),
    "51": mc(
        "Texto do IPHAN: a **Vila Distinta e Real de Sobral** (CE) surgiu no século XVIII, perto do Rio Acaraú, que ligava Pernambuco, Piauí e Maranhão. O **tombamento** de Sobral teve como peculiaridade o envolvimento dos moradores, e a cidade conserva construções em estilos colonial, eclético, *art déco* e vernacular.\n\nA pergunta: o que a condição atribuída ao conjunto arquitetônico (o tombamento) proporcionou?",
        "**Tombar** um bem é reconhecê-lo como patrimônio e protegê-lo por lei, para que não seja destruído ou descaracterizado. Com o tombamento, as construções de vários períodos de Sobral foram preservadas como testemunhos da história: **preservação de artefatos de memória**. Resposta **E**.",
        {"A": "O tombamento protege bens materiais; não tem como objetivo harmonizar espaços sociais.",
         "B": "O texto trata de arquitetura, não de reservas ecológicas.",
         "C": "Tombar não amplia conjuntos residenciais; restringe alterações neles.",
         "D": "O texto não fala de comunidades de pescadores."},
        "**Tombamento** = proteção legal de um bem cultural (material) para preservar a memória.",
        [rec("k51", "correta", "Kuadro")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Tombamento e patrimônio histórico: o caso de Sobral (CE)"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Construções como fontes e lugares de memória")],
        "**Objetivo:** compreender a função do tombamento.\n\n**O que facilita:** a palavra \"tombamento\" e a lista de estilos arquitetônicos.\n\n**O que dificulta:** quase nada; questão facílima, exige conhecer o termo.\n\n**Dados do INEP:** habilidade H2 (analisar a produção da memória pelas sociedades humanas); facílima (cerca de 531 pontos).",
        "Pesquise com a turma bens tombados na cidade ou no estado. Discuta a diferença entre patrimônio material (tombamento) e imaterial (registro).",
        "Debates sobre demolição de prédios antigos e sobre a ocupação de centros históricos mostram os conflitos entre preservação e interesses imobiliários.",
        recp("k51"),
        (u51,)),
    "52": mc(
        "Texto de Hebe Mattos sobre a **Primeira República** (1889-1930): mulheres, milhões de **camponeses iletrados** (na maioria não brancos), imigrantes recém-chegados e **ex-escravizados** tinham direitos civis, mas **não direitos políticos**. Mesmo assim, **agiram politicamente** e influíram no rumo da república.\n\nA pergunta: por que meio esses grupos exerceram a cidadania nas primeiras décadas da República?",
        "Sem direito ao voto (analfabetos e mulheres não votavam), esses grupos se manifestaram **fora das urnas**: revoltas como Canudos, a Revolta da Vacina, a Revolta da Chibata, o Contestado e greves operárias. Foi a **irrupção de levantes populares**. Resposta **D**.",
        {"A": "O sufrágio não era universal: analfabetos e mulheres estavam excluídos, e o voto era aberto e controlado pelos coronéis.",
         "B": "Não houve programa de democratização do ensino que desse voz a esses grupos.",
         "C": "A aliança de oligarquias (política dos governadores) era o instrumento das elites, não desses grupos.",
         "E": "O discurso eugenista era usado **contra** esses grupos, para justificar sua exclusão."},
        "Se o texto diz que o grupo **não tinha direitos políticos**, a participação veio por outros caminhos: protestos, revoltas, greves.",
        [rec("k52", "correta", "Kuadro")],
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Cidadania e revoltas populares na Primeira República"),
         cl(HIS, HISC, "Brasil República (1889-1930)", "Exclusão política e participação popular")],
        "**Objetivo:** identificar formas de participação política de grupos excluídos do voto.\n\n**O que facilita:** o texto diz \"sem direitos políticos\".\n\n**O que dificulta:** o aluno precisa lembrar as revoltas do período e que o sufrágio era restrito (A é armadilha para quem acha que a República trouxe voto universal).\n\n**Dados do INEP:** habilidade H24 (relacionar cidadania e democracia na organização das sociedades); dificuldade mediana (cerca de 652 pontos).",
        "Divida a turma em grupos para pesquisar Canudos, Revolta da Vacina, Revolta da Chibata, Contestado e Greve Geral de 1917, e apresentar quem participou e o que reivindicava.",
        "Movimentos sociais e protestos de rua seguem como forma de participação política além do voto, como mostraram as manifestações de 2013 no Brasil.",
        recp("k52"),
        (u52,)),
    "53": mc(
        "Texto de Carlos Walter Porto-Gonçalves: no fim do século XIX, o **boom do látex** (usado em correias, fios elétricos, pneus) fez surgir na Amazônia brasileira, colombiana e boliviana a **correria**: a prática de **correr atrás dos indígenas para matá-los** e dominar seus territórios para produzir látex.\n\nA pergunta: pelo que ficou marcado o sistema produtivo amazônico nesse momento?",
        "A correria era a **perseguição e o extermínio de indígenas** para tomar suas terras. O sistema da borracha ficou marcado pela **subjugação dos povos originários**. Resposta **A**.",
        {"B": "O texto não fala de esgotamento de recursos; fala de violência contra os indígenas.",
         "C": "Não havia cooperativas; o sistema era de exploração (aviamento) e violência.",
         "D": "A industrialização acontecia na Europa e nos EUA, não na Amazônia.",
         "E": "As terras tomadas eram **territórios indígenas**, não terras improdutivas desapropriadas por lei."},
        "A própria definição de \"correria\" no texto entrega a resposta: matar indígenas para tomar territórios.",
        [rec("k53", "correta", "Kuadro")],
        [cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Violência contra indígenas no ciclo da borracha (as correrias)"),
         cl(GEO, EST, "Diferentes formas de organização da produção", "Extrativismo do látex na Amazônia")],
        "**Objetivo:** reconhecer a violência contra povos indígenas no ciclo da borracha.\n\n**O que facilita:** o texto define a correria.\n\n**O que dificulta:** B e D parecem plausíveis para quem pensa só na economia.\n\n**Dados do INEP:** habilidade H17 (analisar fatores que explicam o impacto das novas tecnologias no processo de territorialização da produção); dificuldade mediana (cerca de 606 pontos).",
        "Relacione com o caso do rio Putumayo, denunciado por Roger Casement no início do século XX, e com a situação atual de terras indígenas invadidas.",
        "Invasões de terras indígenas por garimpo e desmatamento (como na Terra Yanomami) mostram que a violência contra povos originários associada a atividades econômicas persiste.",
        recp("k53"),
        (u53,)),
    "54": mc(
        "Texto da *Ciência Hoje*: entre as batalhas do movimento negro nos EUA, destaca-se a **dessegregação dos ônibus de Montgomery** (Alabama). O estopim foi a prisão da costureira **Rosa Parks**, que se recusou a ceder o assento a um homem branco. O **boicote** começou em dezembro de 1955: a população negra preferia andar quilômetros a pé a sofrer as humilhações do transporte segregado.\n\nA pergunta: o que exigia esse movimento social?",
        "O boicote de Montgomery faz parte do **movimento pelos direitos civis**, que exigia o fim da segregação racial e a **extensão dos direitos civis** (igualdade de tratamento, acesso a lugares públicos, voto) à população negra. Resposta **E**.",
        {"A": "O movimento não tinha como objetivo implantar o socialismo.",
         "B": "A escravidão já havia sido abolida nos EUA em 1865.",
         "C": "A proteção da militância não era a reivindicação central; era a igualdade de direitos.",
         "D": "O voto feminino foi conquistado nos EUA em 1920 e não era a pauta do boicote."},
        "**Segregação** (Leis Jim Crow) x **direitos civis**: o movimento queria igualdade perante a lei.",
        [rec("k54", "correta", "Kuadro")],
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Movimento pelos direitos civis nos EUA: o boicote de Montgomery"),
         cl(SOC, SOCC, "Relações étnico-raciais", "Segregação racial e resistência negra")],
        "**Objetivo:** identificar a pauta do movimento pelos direitos civis nos EUA.\n\n**O que facilita:** o nome de Rosa Parks é muito conhecido.\n\n**O que dificulta:** B confunde com a luta abolicionista do século XIX.\n\n**Dados do INEP:** habilidade H25 (identificar estratégias que promovam formas de inclusão social); fácil (cerca de 540 pontos).",
        "Monte uma linha do tempo: abolição (1865), Leis Jim Crow, boicote de Montgomery (1955), Lei dos Direitos Civis (1964). Compare com a situação da população negra no Brasil pós-abolição.",
        "O movimento Black Lives Matter e debates sobre racismo estrutural mostram que a luta por igualdade de direitos continua nos EUA e no Brasil.",
        recp("k54"),
        (u54,)),
    "55": mc(
        "Texto de Thomas Piketty (*O capital no século XXI*): nos romances de **Balzac** e **Jane Austen**, era evidente que um **capital** rendia por ano cerca de **5%**. Por isso, os escritores diziam apenas que um personagem tinha **50 000 francos ou 2 000 libras de renda**, sem dizer se vinha **da terra** ou de **juros da dívida pública**: pouco importava, porque a renda era segura e mantinha a estratificação social.\n\nA pergunta: a que aspectos da dinâmica europeia do período remete essa equivalência entre capital e renda?",
        "Para todo patrimônio ser expresso numa **renda em dinheiro** previsível (terra ou títulos, tanto faz), a economia já precisava estar amplamente **monetarizada**. E os **juros da dívida pública** mostram que os Estados se **financiavam** tomando empréstimos dos rentistas, que viviam desses juros. Resposta **E**.",
        {"A": "O texto não trata de conflitos de classe nem de migrações; fala de uma renda estável que **reproduzia** a estratificação.",
         "B": "Não há referência a individualismo ou ao aumento do consumo.",
         "C": "Ciência e cidades não aparecem no texto.",
         "D": "A renda da terra mantinha a estrutura social e fundiária; o texto não fala de desconcentração de terras."},
        "Duas pistas no texto: tudo é medido em **dinheiro** (francos, libras) e uma das fontes é a **dívida pública**. Cada pista corresponde a uma metade da resposta.",
        [rec("k55", "correta", "Kuadro")],
        [cl(HIS, EST, "Revolução Industrial", "Economia de rentistas na Europa do século XIX segundo Piketty"),
         cl(HIS, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Dívida pública, juros e monetarização")],
        "**Objetivo:** relacionar uma informação econômica de romances do século XIX à dinâmica da economia europeia.\n\n**O que facilita:** pouco; foi a questão mais difícil da prova de Humanas.\n\n**O que dificulta:** a resposta exige inferir dois processos (monetarização e financiamento do Estado) a partir de detalhes do texto (francos e libras de renda; juros da dívida pública). Os distratores trazem temas clássicos do século XIX (conflito de classes, urbanização, consumo) que atraem quem responde pelo período e não pelo texto.\n\n**Conta de apoio:** a 5% ao ano, uma renda de 50 000 francos corresponde a um capital de 50 000 / 0,05 = 1 000 000 de francos (conferido em Python); é essa equivalência fixa que permitia omitir a natureza do capital.\n\n**Dados do INEP:** habilidade H18 (analisar diferentes processos de produção ou circulação de riquezas e suas implicações socioespaciais); dificílima (cerca de 738 pontos).",
        "Peça que os alunos calculem o capital equivalente às rendas citadas (50 000 francos e 2 000 libras a 5%) e discutam: quem vivia assim? Leia um trecho de *Orgulho e preconceito* em que a renda de Mr. Darcy é mencionada.",
        "As ideias de Piketty sobre concentração de renda e herança alimentam o debate sobre taxação de grandes fortunas, discutido no Brasil e no G20.",
        recp("k55"),
        (u55,)),
}

salvar(PROVA, F)

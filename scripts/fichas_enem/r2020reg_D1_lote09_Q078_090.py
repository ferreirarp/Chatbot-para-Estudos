#!/usr/bin/env python3
"""ENEM 2020, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 78 a 90."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_regular_D1_CD1"
GEO, HIS, SOC, FIL = "Geografia", "História", "Sociologia", "Filosofia"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
PROD = "Diferentes formas de organização da produção"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2020/primeiro-dia/{s}/"

SLUG = {
    78: "caracteristica-organizacional-modelo-em-questao-requerida-no-contexto-de-crise-foi-oa",
    79: "comparacao-mencionada-no-texto-foi-possivel-em-razao-da-seguinte-caracteristica",
    80: "de-acordo-com-o-texto-visibilidade-de-seringueiros-amazonicos-foi-estabelecida-pela-relacao-entre",
    81: "o-texto-explicita-premissas-da-expansao-ultramarina-portuguesa-ao-buscar-justificar",
    85: "os-fragmentos-das-materias-jornalisticas-sobre-o-acontecimento-embora-com-percepcoes-diversas",
    86: "esse-documento-elaborado-no-contexto-da-revolucao-francesa-reflete-uma-profunda-mudanca-social-ao",
    87: "naquele-contexto-emergencia-sistema-de-governo-mencionada-no-excerto-promoveu-oa",
    88: "considerando-analise-dos-textos-condicao-atual-desse-rio-tem-como-origem-2",
    89: "segundo-o-autor-qual-e-origem-conhecimento-humano",
    90: "sobre-tragedia-de-mariana-os-textos-apresentam-divergencia-quanto-aoa",
    82: "caracteristica-fisica-que-justifica-ficacao-homem-nos-locais-apresentados-no-texto-e",
    83: "um-motivo-que-explica-ambientacao-da-pratica-descrita-no-texto-encontra-se-noa",
    84: "qual-feicao-fisiografica-e-gerada-pelo-processo-tectonico-apresentado",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")

# páginas da Plataforma Assaad que a busca associou a cada questão
ASS = {78: "https://plataformaassaad.com.br/?p=11903", 79: "https://plataformaassaad.com.br/?p=11937",
       80: "https://plataformaassaad.com.br/?p=12037", 81: "https://plataformaassaad.com.br/?p=12039",
       85: "https://plataformaassaad.com.br/?p=12050", 86: "https://plataformaassaad.com.br/?p=12143",
       87: "https://plataformaassaad.com.br/?p=12146", 88: "https://plataformaassaad.com.br/?p=12148",
       89: "https://plataformaassaad.com.br/?p=12156",
       90: "https://plataformaassaad.com.br/questao-90-caderno-azul-do-enem-2020/"}
for k, u in ASS.items():
    novo(f"ass{k}", f"Questão {k}: resolução comentada (Plataforma Assaad)", u, "comentario")
# resoluções do Projeto Agatha Edu que a busca mostrou para as questões 79, 80 e 81
AG = {79: "https://projetoagathaedu.com.br/resolucao-questoes-enem/historia/contemporanea-1/01-enem-2020-o-fenomeno-historico-conhecido-como-trafico-de-coolies-esteve-associado-diretamente-ao.php",
      80: "https://projetoagathaedu.com.br/resolucao-questoes-enem/sociologia/movimentos-sociais/03-enem-2020-os-seringueiros-amazonicos-eram-invisiveis-no-cenario-nacional-nos-anos-1970-comecaram-a-se.php",
      81: "https://projetoagathaedu.com.br/resolucao-questoes-enem/historia/colonia-1/04-enem-2020-porque-todos-confessamos-nao-se-poder-viver-sem-alguns-escravos-que-busquem-a-lenha-e-a.php"}
for k, u in AG.items():
    novo(f"agatha{k}", f"Questão {k}: resolução comentada (Projeto Agatha Edu)", u, "comentario")


def sem(k, c, l):
    """Nota de fontes: a resolução publicada foi achada numa segunda rodada de buscas."""
    outras = "a análise da Plataforma Assaad" + (" e a resolução do Projeto Agatha Edu" if k in AG else "")
    return (f"**Fontes:** a resolução da Descomplica indica a letra {l}, a mesma do gabarito oficial; "
            f"também consultamos {outras}. Conferimos por dois caminhos: {c}. Os dois também levam à letra {l}.")


def fontes(k):
    return (((DESC.format(s=SLUG[k]),) if k in SLUG else ()) + ((ASS[k],) if k in ASS else ())
            + ((AG[k],) if k in AG else ()))


F = {
    "78": mc(
        "Ricardo Antunes diz que o **toyotismo**, a partir dos anos 1970, teve grande impacto no Ocidente, ao se mostrar aos países ricos como opção para superar uma **crise de acumulação** (a crise do modelo fordista, agravada pelos choques do petróleo).\n\nA pergunta: qual característica organizacional do toyotismo foi requerida nesse contexto de crise?",
        "O toyotismo trocou a produção em massa com grandes estoques (fordismo) pelo ***just in time***: produzir só o necessário, na hora certa, conforme os pedidos. Com mercados em crise, era preciso evitar sobras e custos. A característica é a **adequação da produção à demanda**. Resposta **C**.",
        {"A": "Grandes estoques são marca do fordismo; o toyotismo busca o estoque mínimo.",
         "B": "Fabricação em massa padronizada é o modelo fordista que entrou em crise.",
         "D": "A mecanização existe nos dois modelos; o diferencial do toyotismo é a organização flexível, não mais máquinas.",
         "E": "O toyotismo descentraliza: equipes de trabalho multifuncionais participam do controle de qualidade."},
        "Fordismo = **produzir muito e estocar**. Toyotismo = **produzir o que foi pedido** (just in time).",
        [rec("desc78", "correta", "Descomplica"), rec("ass78", "analise", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Trabalho e sociedade", "Toyotismo e acumulação flexível"),
         cl(GEO, EST, PROD, "Just in time: produção ajustada à demanda")],
        "**Objetivo:** identificar a característica central do toyotismo no contexto da crise do fordismo.\n\n**O que facilita:** a comparação entre fordismo e toyotismo é conteúdo clássico.\n\n**O que dificulta:** o texto não descreve o modelo; o aluno precisa lembrar dele.\n\n"
        + sem(78, c="(1) pelo conceito de *just in time*, que define o toyotismo; (2) por eliminação, já que A, B e D descrevem o fordismo e E contraria a organização flexível em equipes", l="C")
        + "\n\n**Dados do INEP:** habilidade H16 de Ciências Humanas; dificuldade fácil (nota equivalente 590).",
        "Monte com a turma um quadro fordismo × toyotismo (estoques, tipo de trabalhador, produção) e use exemplos de produtos feitos sob encomenda.",
        "Compras online com entrega rápida e fábricas que produzem sob pedido seguem a lógica do just in time; a pandemia de covid-19 expôs a fragilidade de cadeias com estoques mínimos.",
        recp("desc78", "ass78"),
        fontes(78)),
    "79": mc(
        "O texto explica o \"**tráfico de coolies**\": entre o fim dos anos 1840 e 1874, milhares de chineses foram levados principalmente para Cuba e Peru como trabalhadores contratados, com muitos abusos no recrutamento. Esse transporte **por meios coativos** (forçados) foi comparado por jornalistas da época ao **tráfico africano de escravos**.\n\nA pergunta: a comparação foi possível por causa de qual característica?",
        "Mesmo com contrato, os coolies eram recrutados à força ou por engano, transportados em condições terríveis e submetidos a trabalho sem liberdade, como os escravizados. O que permite a comparação é o **controle opressivo das vidas dos indivíduos**. Resposta **D**.",
        {"A": "O contrato formal é justamente o que **diferencia** os coolies dos escravizados; não é o ponto em comum.",
         "B": "As origens étnicas eram diferentes (chineses e africanos).",
         "C": "O conhecimento das tarefas não tem relação com a comparação.",
         "E": "O investimento dos empregadores não é o que aproxima os dois sistemas; a coerção é."},
        "Procure no texto o que os dois sistemas têm **em comum**: \"meios coativos\" (coerção, controle).",
        [rec("desc79", "correta", "Descomplica"), rec("agatha79", "correta", "Projeto Agatha Edu"), rec("ass79", "analise", "Plataforma Assaad")],
        [cl(HIS, EST, PROD, "Tráfico de coolies: trabalho contratado e coerção no século XIX"),
         cl(SOC, SOCC, "Trabalho e sociedade", "Formas de trabalho compulsório após a crise do tráfico negreiro")],
        "**Objetivo:** identificar o ponto de comparação entre duas formas de trabalho forçado.\n\n**O que facilita:** a expressão \"meios coativos\".\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n"
        + sem(79, c="(1) pela expressão \"meios coativos\" do texto, que é o traço comum com o tráfico negreiro; (2) por eliminação, já que A é a diferença entre os sistemas e B, C e E não dizem respeito à comparação", l="D")
        + "\n\n**Dados do INEP:** habilidade H18 de Ciências Humanas; dificuldade facílima (nota equivalente 517).",
        "Mostre que, com o fim do tráfico negreiro, vários países buscaram outras formas de mão de obra barata (coolies, imigrantes endividados). Compare com a imigração no Brasil.",
        "O Brasil ainda resgata trabalhadores em condições análogas à escravidão todos os anos, segundo o Ministério do Trabalho, inclusive imigrantes.",
        recp("desc79", "agatha79", "ass79"),
        fontes(79)),
    "80": mc(
        "O texto conta que os **seringueiros** da Amazônia eram invisíveis nos anos 1970. Organizaram-se como movimento agrário no início dos anos 1980 e, nos anos 1990, ganharam reconhecimento nacional, com as primeiras **reservas extrativistas** criadas após o assassinato de **Chico Mendes** (1988). Em vinte anos, passaram da invisibilidade a paradigma de **desenvolvimento sustentável** com participação popular.\n\nA pergunta: a visibilidade dos seringueiros veio da relação entre o quê?",
        "Os seringueiros lutavam pelo direito de continuar vivendo na floresta (terra) e, para isso, defendiam que ela ficasse em pé, contra o desmatamento. A reserva extrativista une as duas coisas. A visibilidade veio da relação entre **reivindicação de terra e preservação de mata nativa**. Resposta **C**.",
        {"A": "O texto não fala de crescimento econômico nem de migração.",
         "B": "A borracha é a atividade dos seringueiros, mas o movimento não ganhou destaque por escassez de recursos.",
         "D": "O reconhecimento veio da luta do movimento, não de incentivo do governo.",
         "E": "Não se trata de modernizar plantio; os seringueiros extraem látex de árvores nativas."},
        "O texto chama os seringueiros de \"movimento **agrário**\" (terra) e \"paradigma de desenvolvimento **sustentável**\" (floresta). Junte as duas palavras.",
        [rec("desc80", "correta", "Descomplica"), rec("agatha80", "correta", "Projeto Agatha Edu"), rec("ass80", "analise", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Movimentos sociais", "Seringueiros, Chico Mendes e reservas extrativistas"),
         cl(GEO, NAT, "Origem e evolução do conceito de sustentabilidade", "Uso sustentável da floresta com participação popular")],
        "**Objetivo:** relacionar a luta de um movimento social à questão ambiental.\n\n**O que facilita:** as palavras \"agrário\", \"reservas extrativas\" e \"sustentável\".\n\n**O que dificulta:** D pode atrair quem acha que as reservas foram iniciativa do governo.\n\n"
        + sem(80, c="(1) pelas palavras do texto (\"movimento agrário\" + \"desenvolvimento sustentável\"); (2) pela história do movimento, que defendia a posse da terra com a floresta em pé (os \"empates\" contra o desmatamento)", l="C")
        + "\n\n**Dados do INEP:** habilidade H22 de Ciências Humanas; dificuldade mediana (nota equivalente 649).",
        "Conte a história de Chico Mendes e dos \"empates\" (seringueiros de mãos dadas diante das motosserras). Pergunte: por que defender a floresta era defender o trabalho deles?",
        "As reservas extrativistas e o combate ao desmatamento na Amazônia seguem centrais na política ambiental; a COP30 foi realizada em Belém em 2025.",
        recp("desc80", "agatha80", "ass80"),
        fontes(80)),
    "81": mc(
        "O texto (da *História da Companhia de Jesus no Brasil*, de Serafim Leite) traz uma justificativa jesuíta: \"todos confessamos não se poder viver sem alguns **escravos**\" que busquem lenha e água, façam o pão e outros serviços que os poucos irmãos não podem fazer. Por isso, a Companhia de Jesus deve ter e adquirir escravos, \"justamente\", pelos meios permitidos, para seus colégios e casas de meninos.\n\nA pergunta: ao buscar justificar o quê, o texto explicita premissas da expansão ultramarina portuguesa?",
        "O texto defende abertamente que a Companhia tenha escravos, apresentando a escravidão como necessária e \"justa\". Ele justifica a **adoção do cativeiro na Colônia**. Resposta **C**.",
        {"A": "A catequese é a missão dos jesuítas, mas o trecho trata de ter escravos para os serviços, não de propagar a fé.",
         "B": "O trabalho braçal é atribuído aos escravos justamente porque não era valorizado.",
         "D": "O texto não trata de vida contemplativa; trata de serviços práticos.",
         "E": "Alfabetização e missões não aparecem no trecho."},
        "Veja o verbo central: a Companhia \"deve **ter e adquirir escravos**\". O texto justifica a escravidão.",
        [rec("desc81", "correta", "Descomplica"), rec("agatha81", "correta", "Projeto Agatha Edu"), rec("ass81", "analise", "Plataforma Assaad")],
        [cl(HIS, HISC, "Brasil Colônia", "Jesuítas e a justificativa da escravidão"),
         cl(HIS, EST, PROD, "Trabalho escravo na sociedade colonial")],
        "**Objetivo:** reconhecer a justificativa da escravidão num documento jesuíta.\n\n**O que facilita:** o texto é explícito.\n\n**O que dificulta:** muitos alunos associam os jesuítas só à catequese e à defesa dos indígenas, e marcam A ou E.\n\n"
        + sem(81, c="(1) pela leitura direta (o texto defende ter e adquirir escravos); (2) por eliminação, já que A, D e E tratam de temas ausentes do trecho e B contraria a lógica de deixar o trabalho braçal aos escravos", l="C")
        + "\n\n**Dados do INEP:** habilidade H11 de Ciências Humanas; dificuldade difícil (nota equivalente 709).",
        "Discuta com a turma a contradição: os jesuítas criticavam a escravização dos indígenas, mas possuíam escravos africanos. Use o texto como fonte.",
        "Instituições religiosas e universidades no mundo têm revisto publicamente seu passado escravista (por exemplo, a Universidade de Georgetown, ligada aos jesuítas).",
        recp("desc81", "agatha81", "ass81"),
        fontes(81)),
    "82": mc(
        "O texto conta que as cidades de Puebla (México) e Legazpi (Filipinas) ficam perto de vulcões muito perigosos, o Popocatépetl e o Mayon. Seus moradores precisam estar prontos para fugir a qualquer hora e fazem parte dos 550 milhões de pessoas que vivem em zonas de risco vulcânico. Mesmo assim, continuam lá.\n\nA pergunta: que característica física justifica a fixação humana nesses locais?",
        "A lava e as cinzas vulcânicas, ao se decomporem, formam **solos muito férteis**, ricos em minerais. Por isso, regiões vulcânicas atraem agricultores há séculos, apesar do risco. Resposta **A**.",
        {"B": "Encostas íngremes dificultam a ocupação; não atraem moradores.",
         "C": "A vegetação pode ser rica, mas por causa do solo fértil; não é o motivo principal.",
         "D": "Drenagem não é característica típica que atraia pessoas para perto de vulcões.",
         "E": "O clima não é ameno por causa dos vulcões; Puebla e Legazpi têm climas diferentes."},
        "Por que alguém moraria perto de um vulcão? Pense no que o vulcão **dá**: solo rico para plantar.",
        [rec("desc82", "correta", "Descomplica")],
        [cl(GEO, NAT, "Estrutura interna da terra", "Vulcanismo e solos férteis"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Ocupação de áreas de risco vulcânico")],
        "**Objetivo:** relacionar uma característica física à ocupação humana de áreas de risco.\n\n**O que facilita:** a ideia de solo vulcânico fértil é conhecida (terra roxa no Brasil vem do basalto).\n\n**O que dificulta:** o texto não dá a resposta; é preciso conhecimento prévio.\n\n**Dados do INEP:** habilidade H26 de Ciências Humanas; dificuldade mediana (nota equivalente 613).\n\n**Fontes:** só encontramos a resolução da Descomplica; o gabarito oficial confirma a letra A.",
        "Relacione com a terra roxa do Paraná e de São Paulo, formada pela decomposição de basalto (rocha vulcânica antiga), e com o café.",
        "Erupções recentes (como as do Etna e as da Islândia) mostram como cidades convivem com vulcões ativos.",
        recp("desc82"),
        fontes(82)),
    "83": mc(
        "Richard Sennett, em *Carne e pedra*, descreve os primeiros cristãos no Império Romano (século II): a jornada de fé começava na **sala de jantar**, sob o teto de uma casa. Na pequena célula cristã, dividia-se a refeição, conversava-se, rezava-se e liam-se cartas de fiéis de outros lugares. O ambiente dava apoio emocional às experiências individuais.\n\nA pergunta: o que explica essa prática acontecer dentro das casas?",
        "No século II, o cristianismo não era aceito pelo Estado romano: os cristãos eram vistos como dissidentes (recusavam o culto ao imperador) e sofriam perseguições. Por isso se reuniam escondidos, nas casas. O motivo é a **decisão política que censurava as manifestações públicas da doutrina dissidente**. Resposta **D**.",
        {"A": "O cristianismo se separava do judaísmo; a regra judaica não explicaria reuniões cristãs em casas.",
         "B": "Não havia lei moralista contra reuniões de jovens.",
         "C": "A adesão do patriciado veio depois e não explica o caráter escondido dos encontros.",
         "E": "A violência contra famílias escravas não é o motivo das reuniões domésticas dos cristãos."},
        "Cristãos antes de Constantino (século IV) = religião **perseguida**. Religião perseguida se reúne em segredo.",
        [rec("desc83", "correta", "Descomplica")],
        [cl(HIS, HISC, "Grécia e Roma antigas", "Primeiros cristãos e perseguições no Império Romano"),
         cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Cristianismo como doutrina dissidente")],
        "**Objetivo:** explicar uma prática religiosa pelo contexto político do Império Romano.\n\n**O que facilita:** a perseguição aos cristãos é conhecida.\n\n**O que dificulta:** o texto não fala de perseguição; o aluno precisa saber o contexto.\n\n**Dados do INEP:** habilidade H15 de Ciências Humanas; dificuldade mediana (nota equivalente 669).\n\n**Fontes:** só encontramos a resolução da Descomplica; o gabarito oficial confirma a letra D.",
        "Mostre a linha do tempo: perseguições, Édito de Milão (313, liberdade de culto) e Édito de Tessalônica (380, cristianismo oficial).",
        "Minorias religiosas ainda se reúnem em casas em países onde sofrem perseguição; no Brasil, a intolerância religiosa atinge sobretudo religiões de matriz africana.",
        recp("desc83"),
        fontes(83)),
    "84": mc(
        "O texto (do livro *Decifrando a Terra*) explica que a colisão entre uma placa **continental** e uma **oceânica** provoca a **subducção** da oceânica sob a continental, formando na borda do continente um **arco magmático** de rochas vulcânicas, com deformações e metamorfismo das rochas.\n\nA pergunta: que feição do relevo é gerada por esse processo?",
        "A compressão na borda do continente dobra e eleva as rochas, formando cordilheiras jovens com vulcões. É o caso dos **Andes**, onde a placa de Nazca mergulha sob a Sul-Americana. Essas cordilheiras são os **dobramentos modernos**. Resposta **E**.",
        {"A": "Planícies abissais ficam no fundo do oceano, longe das bordas de subducção.",
         "B": "Planaltos cristalinos são estruturas antigas e desgastadas (escudos), não formadas por colisão recente.",
         "C": "Depressões absolutas ficam abaixo do nível do mar e não resultam desse processo.",
         "D": "Bacias sedimentares se formam por acúmulo de sedimentos em áreas rebaixadas, não por colisão."},
        "Colisão de placas + vulcões + deformação = **cordilheira jovem** (dobramento moderno), como os Andes.",
        [rec("desc84", "correta", "Descomplica")],
        [cl(GEO, NAT, "Estrutura interna da terra", "Subducção e formação dos dobramentos modernos (Andes)")],
        "**Objetivo:** relacionar um processo tectônico à forma de relevo resultante.\n\n**O que facilita:** o exemplo dos Andes é muito conhecido.\n\n**O que dificulta:** é preciso associar o vocabulário técnico (arco magmático, subducção) a cordilheiras.\n\n**Dados do INEP:** habilidade H29 de Ciências Humanas; dificuldade mediana (nota equivalente 677).\n\n**Fontes:** só encontramos a resolução da Descomplica; o gabarito oficial confirma a letra E.",
        "Compare esta questão com a 67 da mesma prova: placas que se afastam formam riftes; placas que colidem formam dobramentos.",
        "Terremotos frequentes no Chile e no Peru resultam da mesma subducção que formou os Andes.",
        recp("desc84"),
        fontes(84)),
    "85": mc(
        "O texto compara como dois jornais viram o movimento de **Pernambuco em 1817** (Revolução Pernambucana). O *Correio Braziliense* (editado em Londres) disse que a revolta vinha de um \"descontentamento geral\", não de \"maquinações de alguns indivíduos\". A *Gazeta do Rio de Janeiro* (jornal oficial da Corte) chamou-a de \"pontual desvio\", uma \"mancha\" na história portuguesa.\n\nA pergunta: os textos se relacionam a que aspecto do processo de independência?",
        "A Revolução Pernambucana proclamou uma república e rejeitou o domínio do Rio de Janeiro, onde estava a Corte. Os dois jornais divergem sobre o peso da revolta, mas ambos tratam do conflito entre uma província e o centro do poder. O aspecto é a **dissensão entre grupos regionais acerca da configuração político-territorial** (centralização no Rio × autonomia das províncias). Resposta **B**.",
        {"A": "O movimento de 1817 não aboliu a escravidão; a abolição não era o centro da disputa.",
         "C": "Muitos padres participaram da revolta; não houve disputa pela revogação do domínio eclesiástico.",
         "D": "O direito de voto não é o tema dos textos.",
         "E": "O monopólio fundiário não aparece; os jornais falam de descontentamento político com a Coroa."},
        "Pernambuco × Corte no Rio = disputa entre **regiões** sobre **como organizar o território** (centralizar ou dar autonomia).",
        [rec("desc85", "correta", "Descomplica"), rec("ass85", "analise", "Plataforma Assaad")],
        [cl(HIS, ORG, "As lutas pela conquista da independência política das colônias da América", "Revolução Pernambucana de 1817 e projetos regionais"),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Imprensa como fonte: Correio Braziliense × Gazeta do Rio de Janeiro")],
        "**Objetivo:** relacionar visões de jornais da época a um aspecto do processo de independência.\n\n**O que facilita:** a revolta pernambucana é conteúdo conhecido.\n\n**O que dificulta:** os jornais divergem, e o aluno precisa achar o que está **por trás** dos dois (a disputa entre regiões).\n\n"
        + sem(85, c="(1) pelo contexto histórico (a revolta de 1817 contestou o poder centralizado no Rio e proclamou uma república regional); (2) por eliminação, já que A, C, D e E tratam de temas que não aparecem nos textos nem foram o centro do movimento", l="B")
        + "\n\n**Dados do INEP:** habilidade H21 de Ciências Humanas; dificuldade mediana (nota equivalente 638).",
        "Ligue 1817 à Confederação do Equador (1824), também em Pernambuco, para mostrar que a disputa entre centralização e autonomia continuou depois da independência.",
        "Em 2017, o bicentenário da Revolução Pernambucana foi lembrado em Pernambuco, onde a bandeira do estado deriva da bandeira revolucionária.",
        recp("desc85", "ass85"),
        fontes(85)),
    "86": mc(
        "O trecho da **Declaração dos Direitos do Homem e do Cidadão** (1789) diz que a ignorância e o desprezo dos direitos do homem são as causas dos males públicos e que, por isso, os representantes do povo francês declaram os **direitos naturais, inalienáveis e sagrados do homem**, para que todos lembrem seus direitos e deveres.\n\nA pergunta: o documento reflete uma profunda mudança social ao estabelecer o quê?",
        "Antes da Revolução, a França era uma sociedade de ordens: clero e nobreza tinham privilégios legais que o Terceiro Estado não tinha. A Declaração afirma direitos iguais para todos os homens: todos são iguais perante a lei. É a **paridade do tratamento jurídico**. Resposta **D**.",
        {"A": "A Revolução não manteve terras comunais; o tema não aparece no documento.",
         "B": "O documento fala em conservar a Constituição; não suprime o poder constituinte.",
         "C": "A Revolução Francesa é burguesa; ela fortaleceu a sociedade burguesa.",
         "E": "Não há abolição de partidos; o documento trata de direitos."},
        "Direitos \"do homem\" (de **todos**) contra os privilégios de nascimento = **igualdade perante a lei**.",
        [rec("desc86", "correta", "Descomplica"), rec("ass86", "analise", "Plataforma Assaad")],
        [cl(HIS, ORG, "Revoluções sociais e políticas na Europa Moderna", "Revolução Francesa e Declaração dos Direitos do Homem"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Igualdade jurídica e fim dos privilégios de ordem")],
        "**Objetivo:** reconhecer a principal mudança social expressa na Declaração de 1789.\n\n**O que facilita:** o documento é muito conhecido.\n\n**O que dificulta:** o termo \"paridade do tratamento jurídico\" é pouco usual.\n\n"
        + sem(86, c="(1) pelo conteúdo da Declaração (direitos naturais iguais, que acabam com os privilégios das ordens); (2) por eliminação, já que A, B, C e E contradizem o texto ou o caráter burguês da Revolução", l="D")
        + "\n\n**Dados do INEP:** habilidade H22 de Ciências Humanas; dificuldade mediana (nota equivalente 640).",
        "Compare o artigo 1º da Declaração de 1789 com o artigo 5º da Constituição brasileira de 1988 (\"Todos são iguais perante a lei\").",
        "A Declaração Universal dos Direitos Humanos (ONU, 1948) retomou o modelo de 1789 e segue como referência nos debates atuais.",
        recp("desc86", "ass86"),
        fontes(86)),
    "87": mc(
        "O texto diz que, na Grécia, o conceito de povo incluía só os considerados **cidadãos**, o que era muito restritivo. Mesmo assim, a democracia de Atenas nos séculos V e IV a.C. pode ser caracterizada como **direta**.\n\nA pergunta: nesse contexto, a emergência desse sistema de governo promoveu o quê?",
        "Na democracia direta, os próprios cidadãos (homens adultos, livres, filhos de atenienses) votavam as leis na assembleia (Eclésia), sem representantes. O sistema promoveu a **participação no exercício do poder**. Resposta **E**.",
        {"A": "Escolher representantes é próprio da democracia **representativa**, não da direta.",
         "B": "A democracia ateniense enfraqueceu o poder das oligarquias.",
         "C": "Mandatos temporários existiam para alguns cargos, mas não são o traço central da democracia direta.",
         "D": "A democracia ampliou a vida pública dos cidadãos; não causou declínio da participação."},
        "Democracia **direta** = o cidadão decide **pessoalmente**, sem intermediários.",
        [rec("desc87", "correta", "Descomplica"), rec("ass87", "analise", "Plataforma Assaad")],
        [cl(HIS, ORG, "Cidadania e democracia na Antiguidade", "Democracia direta em Atenas"),
         cl(HIS, HISC, "Grécia e Roma antigas", "Cidadania restrita e participação na assembleia")],
        "**Objetivo:** reconhecer a característica central da democracia ateniense.\n\n**O que facilita:** o texto já diz que ela era direta.\n\n**O que dificulta:** A pode confundir quem não diferencia democracia direta e representativa.\n\n"
        + sem(87, c="(1) pelo próprio texto, que define a democracia ateniense como direta (o cidadão exerce o poder pessoalmente); (2) por eliminação, já que A descreve a democracia representativa e B, C e D não correspondem ao que o sistema promoveu", l="E")
        + "\n\n**Dados do INEP:** habilidade H24 de Ciências Humanas; dificuldade mediana (nota equivalente 643).",
        "Faça uma assembleia na sala para decidir algo da turma e compare com a escolha de representantes. Discuta vantagens e limites de cada forma.",
        "Plebiscitos, referendos e consultas públicas pela internet são formas atuais de participação direta.",
        recp("desc87", "ass87"),
        fontes(87)),
    "88": mc(
        "O Texto I é uma foto aérea do **Rio Tietê** em São Paulo, canalizado entre avenidas, cercado por prédios e indústrias. O Texto II diz que o Tietê \"está morto\" em 137 km: segundo a SOS Mata Atlântica, em 2016, de Itaquaquecetuba a Cabreúva (passando pela Região Metropolitana), a água era ruim ou péssima e **sem oxigênio suficiente para abrigar vida**.\n\nA pergunta: considerando os textos, qual é a origem da condição atual do rio?",
        "O trecho morto atravessa a região mais urbanizada e industrializada do país. Esgoto doméstico e resíduos industriais lançados no rio consomem o oxigênio da água. A origem é a **recepção de densa carga de dejetos**. Resposta **C**.",
        {"A": "Valorizar o sítio urbano não mata um rio; o problema é o que se joga nele.",
         "B": "A perda da mata ciliar agrava o problema, mas não explica a falta de oxigênio ao longo da metrópole.",
         "D": "A captação de água da chuva não é a causa da falta de oxigênio.",
         "E": "Defensivos agrícolas são poluentes do campo; o trecho morto é urbano."},
        "\"Sem oxigênio\" + trecho que passa pela metrópole = **esgoto e lixo** consumindo o oxigênio.",
        [rec("desc88", "correta", "Descomplica"), rec("ass88", "analise", "Plataforma Assaad")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Poluição do Rio Tietê por esgoto e efluentes"),
         cl(GEO, ORG, "Vida urbana", "Urbanização, saneamento e rios urbanos")],
        "**Objetivo:** relacionar a degradação de um rio à urbanização.\n\n**O que facilita:** o texto liga o trecho morto à Região Metropolitana.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n"
        + sem(88, c="(1) pela localização do trecho morto (Região Metropolitana de São Paulo, com muito esgoto e indústria); (2) pela química: matéria orgânica de esgoto consome o oxigênio da água, o que explica \"sem oxigênio para abrigar vida\"", l="C")
        + "\n\n**Dados do INEP:** habilidade H27 de Ciências Humanas; dificuldade facílima (nota equivalente 514).",
        "Mostre o relatório anual \"Observando o Tietê\" da SOS Mata Atlântica e peça que a turma compare a extensão da mancha de poluição em anos diferentes.",
        "O Novo Marco Legal do Saneamento (Lei 14.026/2020) prevê universalizar coleta e tratamento de esgoto até 2033; a SOS Mata Atlântica divulga todo ano a mancha de poluição do Tietê.",
        recp("desc88", "ass88"),
        fontes(88)),
    "89": mc(
        "David Hume diz que Adão, mesmo com razão perfeita desde o início, não poderia deduzir da transparência da água que ela o sufocaria, nem da luz e do calor do fogo que ele o queimaria. Nenhum objeto revela, só pelo que aparece aos sentidos, suas causas e efeitos; e a razão, **sem auxílio da experiência**, não chega a conclusões sobre fatos.\n\nA pergunta: segundo o autor, qual é a origem do conhecimento humano?",
        "Para Hume (empirista), só sabemos que a água afoga ou que o fogo queima porque **experimentamos** isso. A razão sozinha não descobre causas e efeitos. A origem do conhecimento é **a vivência dos fenômenos do mundo** (a experiência). Resposta **D**.",
        {"A": "Hume nega ideias inatas; a mente não traz o conhecimento pronto.",
         "B": "A revelação divina não aparece como fonte de conhecimento no texto.",
         "C": "As tradições filosóficas não são citadas como origem do saber.",
         "E": "O texto diz justamente que o raciocínio abstrato, sem experiência, não chega a conclusões sobre fatos."},
        "Frase-chave: \"**sem auxílio da experiência**\" a razão não conclui nada. Hume = empirismo.",
        [rec("desc89", "correta", "Descomplica"), rec("ass89", "analise", "Plataforma Assaad")],
        [cl(FIL, FILC, "Filosofia moderna", "Empirismo de Hume"),
         cl(FIL, FILC, "Teoria do conhecimento", "Experiência como origem do conhecimento sobre causas e efeitos")],
        "**Objetivo:** identificar a tese empirista de Hume sobre a origem do conhecimento.\n\n**O que facilita:** o exemplo de Adão é claro.\n\n**O que dificulta:** E pode atrair quem pensa que a razão perfeita bastaria.\n\n"
        + sem(89, c="(1) pela frase do texto que exige o \"auxílio da experiência\"; (2) pelo conhecimento da posição empirista de Hume, que nega ideias inatas (A) e o raciocínio puro como fonte de saber sobre fatos (E)", l="D")
        + "\n\n**Dados do INEP:** habilidade H1 de Ciências Humanas; dificuldade fácil (nota equivalente 564).",
        "Pergunte à turma como uma criança aprende que o fogo queima. Use a resposta para apresentar o empirismo e contrastar com o racionalismo de Descartes.",
        "Sistemas de inteligência artificial que aprendem com grandes quantidades de dados são às vezes comparados à visão empirista: conhecimento a partir de exemplos.",
        recp("desc89", "ass89"),
        fontes(89)),
    "90": mc(
        "O Texto I traz a hipótese da bióloga Márcia Chame (Fiocruz): o aumento de casos de **febre amarela** em Minas Gerais pode estar ligado à **tragédia de Mariana** (2015), porque muitas cidades com casos ficam perto do Rio Doce, atingido pelos rejeitos. O Texto II traz o biólogo Servio Ribeiro, que acha essa relação remota: o mosquito transmissor vive no interior da floresta, em ocos de árvores e bromélias, não depende de rios, e os rejeitos não chegaram com força para derrubar a floresta nas cidades afetadas.\n\nA pergunta: sobre a tragédia de Mariana, os textos divergem quanto a quê?",
        "Os dois especialistas discordam sobre se o desastre de Mariana teve relação com o **surto de febre amarela**. A divergência é quanto ao **aparecimento de enfermidade endêmica**. Resposta **D**.",
        {"A": "Os dois aceitam que o Rio Doce foi afetado; a poluição não está em disputa.",
         "B": "A área atingida pelo rompimento não é contestada; o que se discute é a relação com a doença.",
         "C": "Ribeiro diz que os rejeitos não derrubaram a floresta nas cidades afetadas, mas isso é argumento dentro da discussão sobre a doença, não o ponto de divergência.",
         "E": "Nenhum dos textos fala de desabrigados."},
        "Em questões com dois textos que discordam, ache **a pergunta** que cada autor responde de forma diferente: \"Mariana causou o surto de febre amarela?\"",
        [rec("desc90", "correta", "Descomplica"), rec("ass90", "analise", "Plataforma Assaad")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Desastre de Mariana e surto de febre amarela"),
         cl(SOC, SOCC, "Ciência, tecnologia e sociedade", "Divergência entre especialistas sobre causa de um surto")],
        "**Objetivo:** identificar o ponto de divergência entre dois textos.\n\n**O que facilita:** os dois textos tratam claramente da febre amarela.\n\n**O que dificulta:** C aparece no Texto II e pode confundir.\n\n"
        + sem(90, c="(1) pela leitura dos dois textos, cuja tese central é a relação (ou não) entre Mariana e o surto de febre amarela; (2) por eliminação, já que A e B são pontos aceitos pelos dois, C é só um argumento do Texto II e E não aparece", l="D")
        + "\n\n**Dados do INEP:** habilidade H14 de Ciências Humanas; dificuldade fácil (nota equivalente 582).",
        "Peça que a turma resuma cada texto numa frase começando por \"Para o autor, Mariana...\" e veja onde as frases se contradizem.",
        "Em 2024 foi assinado o acordo de reparação dos danos do rompimento da barragem de Fundão; casos de febre amarela silvestre seguem reaparecendo em Minas Gerais e São Paulo.",
        recp("desc90", "ass90"),
        fontes(90)),
}

salvar(PROVA, F)

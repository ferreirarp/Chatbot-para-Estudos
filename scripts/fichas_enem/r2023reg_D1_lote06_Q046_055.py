#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 46 a 55."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D1_CD1"
GEO, HIS, FIL, SOC = "Geografia", "História", "Filosofia", "Sociologia"
GEOC = "Geografia: conceitos e população (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2023/enem-dia-1-prova-azul-05-11-2023-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2023"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/1dia/enem2023_1dia.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2023 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    46: "definicao-de-sertao-descrita-no-bordado-associa-esse-recorte-espacial",
    47: "na-perspectiva-autor-tradicoes-e-os-costumes-sociofamiliares-sofreram-alteracoes-no-seculo",
    48: "os-elementos-descritos-no-texto-respeito-da-territorializacao-da-producao-demonstram-que-ha-um",
    49: "politica-demografica-para-provincia-mencionada-nos-textos-e-parte-da-seguinte-acao-estrategica",
    50: "em-relacao-ao-conhecimento-sobre-formacao-cultural-brasileira-iniciativas-como-descrita-no",
    51: "analise-resultado-processo-em-questao-revela-que-o-governo-ingles-foi-incapaz-de-garantir",
    52: "com-base-no-conceito-de-etica-pedagogica-presente-nos-textos-os-educandos-tornam-se-responsaveis",
    53: "qual-dinamica-natural-e-responsavel-pelo-fenomeno-apresentado",
    54: "no-que-se-refere-ao-problema-corpo-filosofia-cartesiana-apresenta-se-como-contraponto-ao",
    55: "no-texto-o-tempo-livre-e-concebido-como",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in range(46, 56):
    novo(f"pol{n}", f"Questão {n}, caderno azul: gabarito e resolução (Poliedro)", POL.format(n=n), "comentario")
novo("sertao", "Sertão nordestino (inclui a história do termo sertão)", "https://pt.wikipedia.org/wiki/Sert%C3%A3o_nordestino", "wikipedia")
novo("campesinato", "Campesinato", "https://pt.wikipedia.org/wiki/Campesinato", "wikipedia")
novo("fronteira_agr", "Fronteira agrícola", "https://pt.wikipedia.org/wiki/Fronteira_agr%C3%ADcola", "wikipedia")
novo("cerrado_bioma", "Cerrado", "https://pt.wikipedia.org/wiki/Bioma_do_cerrado", "wikipedia")
novo("xinjiang", "Xinjiang", "https://pt.wikipedia.org/wiki/Xinjiang_Uygur", "wikipedia")
novo("campos_xinjiang", "Campos de internamento de Xinjiang", "https://pt.wikipedia.org/wiki/Campos_de_internamento_de_Sinqui%C3%A3o", "wikipedia")
novo("eurocentrismo", "Eurocentrismo", "https://pt.wikipedia.org/wiki/Euroc%C3%AAntrico", "wikipedia")
novo("etnocentrismo", "Etnocentrismo", "https://pt.wikipedia.org/wiki/Etnoc%C3%AAntrico", "wikipedia")
novo("balfour", "Declaração Balfour (1917)", "https://pt.wikipedia.org/wiki/Declara%C3%A7%C3%A3o_Balfour_(1917)", "wikipedia")
novo("mandato", "Mandato Britânico da Palestina", "https://pt.wikipedia.org/wiki/Mandato_Brit%C3%A2nico_da_Palestina", "wikipedia")
novo("ped_autonomia", "Pedagogia da Autonomia, de Paulo Freire", "https://pt.wikipedia.org/wiki/Pedagogia_da_Autonomia", "wikipedia")
novo("ped_oprimido", "Pedagogia do Oprimido", "https://pt.wikipedia.org/wiki/Pedagogia_do_Oprimido", "wikipedia")
novo("himalaia", "Himalaias", "https://pt.wikipedia.org/wiki/Cordilheira_do_Himalaia", "wikipedia")
novo("limite_conv", "Limite convergente (colisão de placas)", "https://pt.wikipedia.org/wiki/Zonas_de_converg%C3%AAncia", "wikipedia")
novo("tectonica", "Tectónica de placas", "https://pt.wikipedia.org/wiki/Tect%C3%B3nica_de_placas", "wikipedia")
novo("dualismo", "Dualismo mente-corpo", "https://pt.wikipedia.org/wiki/Dualismo_mente-corpo", "wikipedia")
novo("fen_percepcao", "Fenomenologia da percepção, de Merleau-Ponty", "https://pt.wikipedia.org/wiki/Ph%C3%A9nom%C3%A9nologie_de_la_perception", "wikipedia")
novo("industria_cult", "Indústria cultural", "https://pt.wikipedia.org/wiki/Ind%C3%BAstria_cultural", "wikipedia")
novo("dialetica_escl", "Dialética do Esclarecimento", "https://pt.wikipedia.org/wiki/Dial%C3%A9tica_do_Esclarecimento", "wikipedia")


def fontes(n):
    return (DESC.format(s=SLUG[n]), POL.format(n=n), OBJ)


F = {
    "46": mc(
        "A imagem é um **bordado** feito sobre a fotografia de uma avó. Em linhas coloridas está escrito: \"**Sertão é a avó bordando caminhos com linhas coloridas**\". Fios de várias cores descem da foto.\n\nA pergunta: a que o bordado associa o Sertão?",
        "O bordado não define o Sertão por clima, vegetação ou limites no mapa. Define por uma **pessoa querida** (a avó), por uma **atividade afetiva** (bordar) e por **caminhos** (itinerários). O Sertão aparece como lugar de **memória e afeto**: **vivências e itinerários socioafetivos**. Resposta **C**.\n\nNa Geografia, isso se aproxima do conceito de **lugar**: o espaço vivido, carregado de significado para quem o vive.",
        {"A": "Os \"caminhos\" do bordado são caminhos de vida e de memória, não roteiros turísticos.",
         "B": "\"Holístico\" (visão do todo) não tem relação com o bordado. Os caminhos são afetivos, ligados à avó.",
         "D": "É o oposto da definição do bordado: nada de fronteiras ou limites oficiais.",
         "E": "Bordar aparece como gesto de carinho e memória, não como profissão ou atividade econômica."},
        "Em Geografia, separe **região** (definida por critérios objetivos: clima, economia, limites) de **lugar** (definido pela experiência e pelo afeto). Pistas afetivas (avó, bordado, memória) apontam para lugar.",
        [rec("sertao", "D"), rec("desc46", "correta", "Descomplica"), rec("obj", "analise", "Curso Objetivo")],
        [cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Sertão como lugar de memória e afeto"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Linguagem artística (bordado) como representação do espaço vivido")],
        "**Objetivo:** reconhecer uma representação afetiva do espaço geográfico.\n\n**O que facilita:** o bordado é curto e as palavras (avó, caminhos, linhas coloridas) são claras.\n\n**O que dificulta:** quase nada; as erradas tratam o espaço de modo econômico ou administrativo.\n\n**Dados do INEP:** habilidade H6 de Ciências Humanas; dificuldade facílima (nota equivalente 523).",
        "Peça que cada aluno complete a frase \"[Meu bairro/minha cidade] é...\" com uma imagem afetiva, como no bordado. Depois compare com a definição oficial do lugar (IBGE, mapa) e discuta a diferença entre região e lugar.",
        "O termo \"sertão\" designou por muito tempo o interior do país, de modo genérico, antes de se associar mais ao semiárido nordestino. Hoje ele também é tema de obras de arte, literatura e pesquisas sobre memória.",
        recp("sertao", "obj"),
        fontes(46)),
    "47": mc(
        "O trecho é de uma revista feminina de 1853 (*Novo Correio de Modas*): \"**Felizes tempos eram esses!** As moças iam à missa de madrugada. De dia ninguém as via [...]. Bem razão têm os nossos velhos de chorar por esses tempos, **em que as filhas não sabiam escrever**, e por isso **não mandavam nem recebiam bilhetinhos**.\"\n\nA pergunta: na perspectiva do autor, que fatores alteraram os costumes familiares no século XIX?",
        "O autor (com ironia) lembra um tempo em que as moças ficavam reclusas e **não sabiam escrever**. A mudança que os \"velhos\" lamentam é que agora elas **sabem escrever** e trocam bilhetes: o **letramento** feminino trouxe **transformação cultural** nos costumes familiares. Resposta **D**.",
        {"A": "A leitura está implícita, mas \"mobilidade regional\" não aparece. O passeio de cadeirinha era só uma saída pela cidade.",
         "B": "A missa é citada como costume antigo, não como mudança religiosa. E o texto fala de escrita de bilhetes, não de circulação de impressos.",
         "C": "Imigração não aparece, e a questão não é \"valorizar a língua\", e sim saber escrever.",
         "E": "O texto não fala de escolas nem de reformas pedagógicas; fala do efeito de as moças saberem escrever."},
        "Cuidado com o tom: \"Felizes tempos eram esses!\" pode ser ironia. Mas, irônico ou não, o texto aponta **o que mudou**: antes as moças não escreviam; agora escrevem bilhetinhos.",
        [rec("desc47", "correta", "Descomplica"), rec("obj", "analise", "Curso Objetivo"), rec("pol47", "A", "Poliedro")],
        [cl(HIS, HISC, "Brasil Império", "Letramento feminino e mudança de costumes no século XIX"),
         cl(SOC, SOCC, "Gênero e sexualidade", "Reclusão feminina e acesso à escrita")],
        "**Objetivo:** identificar fatores de mudança cultural num documento histórico.\n\n**O que facilita:** a frase final liga diretamente escrita e mudança.\n\n**O que dificulta:** o tom irônico (\"Felizes tempos\") e a linguagem do século XIX.\n\n**Dados do INEP:** habilidade H9 de Ciências Humanas; dificuldade fácil (nota equivalente 570).",
        "Leia o trecho e pergunte: o autor está realmente com saudade ou está ironizando? Use a discussão para trabalhar fontes históricas (quem escreve, para quem, com que intenção). Relacione com o crescimento da imprensa feminina no Segundo Reinado.",
        "O acesso das mulheres à educação foi lento no Brasil: a primeira lei que permitiu escolas para meninas é de 1827, e o ingresso no ensino superior só foi autorizado em 1879. Hoje as mulheres são maioria entre os estudantes universitários.",
        recp("desc47", "obj"),
        fontes(47)),
    "48": mc(
        "O texto, de uma revista de Geografia, diz que no **Cerrado** o conhecimento local está cada vez mais **subordinado ao agronegócio**: o capital impõe biotecnologia; água, sementes, minerais e terras (bens comuns) viram **propriedade privada**; há mecanização pesada, superexploração, \"**chuvas de veneno**\" e **violência contra a pessoa**.\n\nA pergunta: o que esses elementos mostram sobre a territorialização da produção?",
        "Os camponeses (agricultores familiares, comunidades tradicionais) perdem acesso a terra, água e sementes, sofrem com agrotóxicos e violência. Eles ficam **cercados** pelo agronegócio, que torna **inviável manter as condições de vida** no campo. Resposta **A**.",
        {"B": "Os latifundiários e o agronegócio **ganham** com o processo; não sofrem descaso.",
         "C": "O texto fala de camponeses e de bens comuns, não de assalariados e sindicatos.",
         "D": "Governantes não são citados.",
         "E": "Os empresários do agronegócio são quem impõe o modelo, não quem é assediado. E a mecanização é citada como fator negativo para os camponeses."},
        "Em textos críticos sobre o agronegócio, pergunte: **quem ganha** e **quem perde**? As alternativas que põem quem ganha como vítima estão erradas.",
        [rec("campesinato", "correta"), rec("fronteira_agr", "analise"), rec("desc48", "B", "Descomplica")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Territorialização do agronegócio e subordinação camponesa no Cerrado"),
         cl(GEO, NAT, "As questões ambientais contemporâneas", "Agrotóxicos e privatização de bens comuns")],
        "**Objetivo:** identificar os efeitos sociais da expansão do agronegócio sobre os camponeses.\n\n**O que facilita:** o título do artigo citado (\"subordinação do campesinato\").\n\n**O que dificulta:** o vocabulário acadêmico (\"territorialização\", \"pragatização\") e a palavra \"cerco\", usada em sentido figurado.\n\n**Dados do INEP:** habilidade H17 de Ciências Humanas; dificuldade mediana (nota equivalente 608).",
        "Monte com a turma um quadro de dois lados: o que o agronegócio traz (produção, exportação, PIB) e o que o texto denuncia (concentração de terra, agrotóxicos, perda de modos de vida). Discuta como conciliar produção e direitos das populações do campo.",
        "Dados do MapBiomas mostram que o Cerrado vem perdendo vegetação nativa em ritmo acelerado, principalmente para a soja e a pecuária. Comunidades tradicionais (geraizeiros, quilombolas, indígenas) relatam conflitos por terra e água na região.",
        recp("campesinato", "fronteira_agr", "cerrado_bioma"),
        fontes(48)),
    "49": mc(
        "- **Texto I**: **Xinjiang**, região da China com 25 milhões de habitantes, cerca de 60% de minorias muçulmanas (sobretudo **uigures**), é **estratégica**: faz fronteira com oito países, é peça do projeto Cinturão e Rota e tem as maiores reservas de carvão e gás do país.\n- **Texto II**: Xinjiang recebeu mais de 1,7 milhão de migrantes entre 2000 e 2010, porque o governo dá **subsídios** para **aumentar a proporção de chineses da etnia Han** em relação à população local.\n\nA pergunta: essa política demográfica faz parte de qual ação estratégica do governo chinês?",
        "Uma região de fronteira, rica em recursos, com maioria de outra etnia e religião, pode desenvolver **movimentos separatistas**. Levando chineses Han para lá, o governo **dilui** a maioria local e reforça o controle sobre a área. É uma forma de **assegurar a integridade territorial**. Resposta **E**.",
        {"A": "O texto não diz que os migrantes vão para o campo. O objetivo é mudar a composição étnica, não ocupar áreas rurais.",
         "B": "É o oposto: a política reduz o peso da população muçulmana local.",
         "C": "A política é decidida e financiada pelo governo central; não há descentralização.",
         "D": "Aumentar a proporção de uma etnia sobre as outras vai contra a pluralidade cultural."},
        "Junte as pistas: **fronteira + recursos estratégicos + minoria étnica + migração incentivada** = controle do território. Esse padrão aparece em várias regiões do mundo.",
        [rec("xinjiang", "correta"), rec("campos_xinjiang", "analise"), rec("desc49", "D", "Descomplica")],
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Xinjiang: migração Han e controle territorial chinês"),
         cl(GEO, GEOC, "População e demografia", "Política migratória como estratégia geopolítica")],
        "**Objetivo:** relacionar uma política demográfica a um objetivo geopolítico.\n\n**O que facilita:** o Texto II diz claramente que o objetivo é mudar a proporção étnica.\n\n**O que dificulta:** é preciso inferir o objetivo final (integridade territorial), que não está escrito.\n\n**Dados do INEP:** habilidade H8 de Ciências Humanas; dificuldade fácil (nota equivalente 577).",
        "Mostre Xinjiang no mapa (fronteiras, recursos, rotas do Cinturão e Rota). Compare com outros casos de migração incentivada pelo Estado para controlar territórios (ex.: colonização da Amazônia nos anos 1970 com o lema \"integrar para não entregar\").",
        "Organizações de direitos humanos e governos ocidentais denunciam campos de detenção de uigures em Xinjiang; a China afirma que se trata de centros de combate ao extremismo. O tema segue em disputa no cenário internacional.",
        recp("xinjiang", "campos_xinjiang"),
        fontes(49)),
    "50": mc(
        "O texto apresenta a plataforma digital **Ancestralidades**, que busca **superar a escravidão como principal marca da história do negro** no Brasil e estudar figuras \"ainda **encobertas pela perspectiva histórica imposta pelos colonizadores** da América\".\n\nA pergunta: em relação à formação cultural brasileira, o que iniciativas assim favorecem?",
        "A \"perspectiva imposta pelos colonizadores\" é a visão **eurocêntrica**: a história contada a partir do europeu, em que o negro aparece só como escravizado. Ao recuperar outras figuras e outras histórias, a plataforma faz uma **crítica ao eurocentrismo**. Resposta **E**.",
        {"A": "Tradicionalismo é a defesa de tradições estabelecidas. A plataforma faz o contrário: revê a história tradicional.",
         "B": "Antropocentrismo (o ser humano no centro, em oposição a Deus) é um conceito do Renascimento. Não tem relação com o texto.",
         "C": "Etnocentrismo é julgar outros povos a partir da própria cultura. A plataforma **combate** isso.",
         "D": "Teocentrismo (Deus no centro) é característico da Idade Média e não se relaciona ao tema."},
        "Monte um mini-glossário de \"-centrismos\": **eurocentrismo** (Europa no centro), **etnocentrismo** (minha cultura no centro), **antropocentrismo** (ser humano no centro), **teocentrismo** (Deus no centro). Ele resolve várias questões do ENEM.",
        [rec("eurocentrismo", "correta"), rec("etnocentrismo", "C"), rec("desc50", "analise", "Descomplica")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Crítica ao eurocentrismo na história afro-brasileira"),
         cl(HIS, DIV, "História cultural dos povos africanos", "Revisão historiográfica da trajetória negra no Brasil")],
        "**Objetivo:** reconhecer conceitos das Ciências Humanas (eurocentrismo) aplicados a uma iniciativa atual.\n\n**O que facilita:** a expressão \"perspectiva histórica imposta pelos colonizadores\".\n\n**O que dificulta:** as alternativas são todas \"-ismos\" parecidos; quem confunde os conceitos erra. C (etnocentrismo) é o oposto da resposta e atrai pela semelhança.\n\n**Dados do INEP:** habilidade H5 de Ciências Humanas; dificuldade mediana (nota equivalente 635).",
        "Peça que cada aluno pesquise uma personalidade negra brasileira pouco conhecida (cientista, artista, liderança) e apresente sua história sem começar pela escravidão. Relacione com a Lei nº 10.639/2003, que tornou obrigatório o ensino de história e cultura afro-brasileira.",
        "A Lei nº 10.639/2003 completou 20 anos em 2023. Iniciativas digitais, como bancos de biografias e museus virtuais, buscam ampliar o conhecimento sobre a contribuição negra à história do país.",
        recp("eurocentrismo", "etnocentrismo"),
        fontes(50)),
    "51": mc(
        "O texto traz a **Declaração Balfour** (1917): o governo britânico apoia \"o estabelecimento na **Palestina** de um **lar nacional para o povo judeu**\" e promete que \"**nada será feito que possa prejudicar os direitos civis e religiosos das comunidades não judaicas** na Palestina\".\n\nA pergunta: analisando o resultado desse processo, que objetivo o governo inglês não conseguiu garantir?",
        "A declaração tentava conciliar duas coisas: um lar judeu **e** os direitos das comunidades árabes que já viviam ali. Na prática, durante o Mandato Britânico (1920-1948) cresceram os **conflitos** entre judeus e árabes pela terra, e os britânicos se retiraram em 1948 sem resolver a questão. O governo inglês foi incapaz de **mediar os conflitos territoriais**. Resposta **C**.",
        {"A": "O bem-estar social não era o objetivo da declaração nem o critério do resultado.",
         "B": "A declaração não trata de negociar apoio muçulmano. A promessa era não prejudicar os direitos das comunidades não judaicas, o que diz respeito a convivência e território.",
         "D": "\"Cooperação regional\" é vago e não aparece como objetivo britânico no texto.",
         "E": "O texto não fala de governos autocráticos."},
        "Leia o documento e pergunte: o que ele **promete**? Depois pergunte: o que **aconteceu**? A resposta está no que foi prometido e não se cumpriu (aqui, conciliar os dois povos no mesmo território).",
        [rec("balfour", "correta"), rec("mandato", "analise"), rec("desc51", "B", "Descomplica")],
        [cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Declaração Balfour e origem do conflito na Palestina"),
         cl(HIS, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Raízes da questão israelo-palestina")],
        "**Objetivo:** relacionar um documento histórico às suas consequências.\n\n**O que facilita:** o próprio texto mostra a tensão entre as duas promessas.\n\n**O que dificulta:** exige saber o que aconteceu depois (Mandato, conflitos, criação de Israel em 1948). A alternativa B soa plausível porque a declaração menciona as comunidades não judaicas.\n\n**Dados do INEP:** habilidade H1 de Ciências Humanas; dificuldade mediana (nota equivalente 647).",
        "Faça uma linha do tempo com a turma: Declaração Balfour (1917), Mandato Britânico (1920-1948), Plano de Partilha da ONU (1947), criação de Israel e Nakba (1948). Discuta como promessas contraditórias de potências coloniais alimentaram conflitos que duram até hoje.",
        "O conflito entre Israel e o Hamas iniciado em outubro de 2023, um mês antes desta prova, trouxe de volta ao centro do noticiário a história da região. A Declaração Balfour é frequentemente citada como ponto de partida dessa história.",
        recp("balfour", "mandato"),
        fontes(51)),
    "52": mc(
        "- **Texto I** (Paulo Freire): \"Como **presença consciente no mundo** não posso escapar à **responsabilidade ética** [...]. Se sou puro produto da determinação genética ou cultural ou de classe, sou irresponsável pelo que faço\".\n- **Texto II**: Freire construiu uma pedagogia da esperança. A história **não está pronta**; as desigualdades são **construídas socialmente**, por isso os educandos devem **tomar consciência da realidade para transformá-la**.\n\nA pergunta: com base nessa ética pedagógica, os educandos se tornam responsáveis por quê?",
        "Para Freire, não somos simples produtos das circunstâncias: somos responsáveis por agir. E como as desigualdades foram construídas pela sociedade, podem ser **transformadas** por ela. Os educandos, conscientes da realidade, tornam-se responsáveis pela **participação sociopolítica**. Resposta **A**.",
        {"B": "Freire não fala de definir padrões estéticos ou culturais. Fala de transformar a realidade social.",
         "C": "A competição econômica é contrária ao sentido coletivo da pedagogia de Freire.",
         "D": "É o contrário: a consciência crítica serve para **transformar**, não para manter o que existe.",
         "E": "Mobilidade **individual** (subir na vida sozinho) não é o foco. A transformação em Freire é coletiva."},
        "Paulo Freire = **consciência crítica + transformação da realidade**. Se a alternativa fala em manter, competir ou subir sozinho, ela não combina com ele.",
        [rec("ped_autonomia", "correta"), rec("ped_oprimido", "analise"), rec("desc52", "E", "Descomplica")],
        [cl(FIL, FILC, "Ética e moral", "Ética da responsabilidade em Paulo Freire"),
         cl(FIL, FILC, "Filosofia política", "Educação como prática de transformação social")],
        "**Objetivo:** compreender o conceito de ética pedagógica em Paulo Freire.\n\n**O que facilita:** o Texto II diz \"tomarem consciência da sua realidade para, assim, transformá-la\".\n\n**O que dificulta:** E pode atrair quem pensa a educação como ferramenta de ascensão individual.\n\n**Dados do INEP:** habilidade H23 de Ciências Humanas; dificuldade mediana (nota equivalente 635).",
        "Pergunte à turma: que problema da escola ou do bairro vocês poderiam mudar? Proponha um pequeno projeto (diagnóstico, proposta, ação) e relacione com a ideia freireana de que conhecer a realidade é o primeiro passo para transformá-la.",
        "Paulo Freire é o Patrono da Educação Brasileira e um dos autores mais citados do mundo na área de educação. *Pedagogia do Oprimido* é estudado em universidades de vários países.",
        recp("ped_autonomia", "ped_oprimido"),
        fontes(52)),
    "53": mc(
        "O texto descreve o **Himalaia**: a maior cordilheira do planeta, com mais de 50 milhões de anos, as quinze maiores montanhas do mundo e mais de cem picos acima de 7.000 m. O **Everest** (8.848 m) \"**continua crescendo**\" a cada ano.\n\nA pergunta: que dinâmica natural explica o fenômeno?",
        "O Himalaia é um **dobramento moderno**: nasceu da **colisão entre a placa Indo-Australiana e a placa Euro-Asiática**. Como a placa indiana continua empurrando para o norte, a crosta se dobra e sobe, e as montanhas **continuam crescendo**. Resposta **B**: **encontro de placas tectônicas**.",
        {"A": "Não há vulcões ativos formando o Himalaia. Cordilheiras vulcânicas são outro tipo de relevo.",
         "C": "O intemperismo **desgasta** as rochas. Ele rebaixa o relevo; não faz montanhas crescerem.",
         "D": "A erosão pelo vento também desgasta e transporta sedimentos; não ergue montanhas de 8 mil metros.",
         "E": "Derreter geleiras não faz montanha crescer. É um efeito do clima, não a causa do relevo."},
        "Montanhas que **sobem** = forças **internas** (tectônica). Intemperismo, erosão e vento são forças **externas** e **desgastam** o relevo.",
        [rec("himalaia", "correta"), rec("limite_conv", "analise"), rec("tectonica", "dica"), rec("desc53", "C", "Descomplica")],
        [cl(GEO, NAT, "Estrutura interna da terra", "Himalaia: dobramento moderno por colisão de placas"),
         cl(GEO, NAT, "Estrutura interna da terra", "Agentes internos (tectonismo) e externos (intemperismo, erosão) do relevo")],
        "**Objetivo:** relacionar a formação de cordilheiras à tectônica de placas.\n\n**O que facilita:** a ideia de que a montanha \"continua crescendo\" aponta para forças internas.\n\n**O que dificulta:** é preciso distinguir agentes internos e externos do relevo.\n\n**Dados do INEP:** habilidade H26 de Ciências Humanas; dificuldade mediana (nota equivalente 594).",
        "Faça a demonstração clássica: empurre duas toalhas (ou folhas de papel) uma contra a outra sobre a mesa e observe as dobras. Compare com o mapa das placas tectônicas e localize outros dobramentos modernos (Andes, Alpes).",
        "A região do Himalaia é sismicamente ativa por causa da colisão das placas. Terremotos fortes, como o do Nepal em 2015, são consequência dessa mesma dinâmica.",
        recp("himalaia", "limite_conv", "tectonica"),
        fontes(53)),
    "54": mc(
        "Merleau-Ponty escreve: eu poderia concluir que a raiva é um **pensamento** e que, como todo pensamento (\"assim como **Descartes** o mostrou\"), **não poderia residir em nenhum fragmento de matéria**; a raiva seria, portanto, **espírito**. \"Porém, quando me volto para minha própria **experiência** da raiva, devo confessar que ela não estava fora do meu corpo, mas **inexplicavelmente nele**.\"\n\nA pergunta: no problema do corpo, por que a filosofia de Descartes é o contraponto do texto?",
        "Para Descartes, existem **duas substâncias distintas**: o pensamento (*res cogitans*, a mente) e a matéria (*res extensa*, o corpo). Por isso a raiva, sendo pensamento, \"não poderia residir em matéria\". Merleau-Ponty contesta isso: pela **experiência**, a raiva está **no corpo**. O contraponto é a **visão dualista** de Descartes. Resposta **A**.",
        {"B": "Naturalismo explica a mente como parte da natureza física. Descartes faz o contrário: separa a mente da matéria.",
         "C": "\"Realismo\" (o mundo existe independente de nós) não é o ponto em discussão, que é a relação entre mente e corpo.",
         "D": "É a armadilha: dizer que a raiva \"seria espírito\" soa idealista. Mas o idealismo nega ou subordina a matéria, e Descartes **aceita** a existência da matéria (o corpo) como outra substância. O traço que se opõe a Merleau-Ponty é a separação em duas substâncias, isto é, o dualismo.",
         "E": "Intencionalidade (a consciência sempre é consciência **de algo**) é um conceito da fenomenologia, a corrente do próprio Merleau-Ponty. Não é o contraponto cartesiano."},
        "Descartes = **dualismo** (mente e corpo são duas substâncias). Fenomenologia (Merleau-Ponty) = **corpo vivido** (a consciência está encarnada). Guarde esse par.",
        [rec("dualismo", "correta"), rec("fen_percepcao", "analise"), rec("desc54", "D", "Descomplica")],
        [cl(FIL, FILC, "Filosofia moderna", "Dualismo cartesiano: res cogitans e res extensa"),
         cl(FIL, FILC, "Filosofia contemporânea", "Fenomenologia de Merleau-Ponty: o corpo vivido")],
        "**Objetivo:** identificar a tese cartesiana (dualismo) contraposta pela fenomenologia.\n\n**O que facilita:** o texto explica a posição de Descartes (pensamento não reside na matéria).\n\n**O que dificulta:** todas as alternativas são rótulos filosóficos (\"naturalista\", \"realista\", \"idealista\", \"intencionalista\"); sem domínio do vocabulário, o aluno chuta. D é muito atraente porque a raiva \"seria espírito\". Isso explica o desempenho baixíssimo.\n\n**Dados do INEP:** habilidade H1 de Ciências Humanas; dificuldade \"impossível\" (nota equivalente 798), a questão mais difícil do 1º dia.",
        "Peça que os alunos descrevam, sem falar de pensamento, como sentem raiva, medo ou vergonha no corpo (coração acelerado, rosto quente). Depois apresente as duas posições: Descartes (a emoção é da mente) × Merleau-Ponty (a emoção é vivida no corpo).",
        "A neurociência e as ciências cognitivas atuais discutem a \"cognição corporificada\", ideia inspirada em parte por Merleau-Ponty: pensar e sentir envolvem o corpo inteiro, não só o cérebro.",
        recp("dualismo", "fen_percepcao"),
        fontes(54)),
    "55": mc(
        "Adorno e Horkheimer escrevem: \"A **diversão é o prolongamento do trabalho** sob o capitalismo tardio\". As pessoas buscam diversão para escapar do trabalho mecanizado e se recompor para voltar a ele. Mas a mecanização domina também o lazer e **determina a fabricação das mercadorias destinadas à diversão**, e a pessoa só consegue perceber \"**as cópias que reproduzem o próprio processo de trabalho**\".\n\nA pergunta: como o texto concebe o tempo livre?",
        "No tempo livre, a pessoa **consome produtos culturais** (filmes, música, programas) que são **fabricados pela mesma lógica industrial** do trabalho. Ou seja, o lazer não escapa do capitalismo: é outra face dele. É o conceito de **indústria cultural**. Resposta **A**.",
        {"B": "É o oposto do texto. Para os autores, o lazer **não** realiza as potencialidades humanas; repete a lógica do trabalho.",
         "C": "O texto diz que a diversão serve para \"se pôr de novo em condições\" de trabalhar, mas isso é parte da crítica: o descanso existe para voltar a produzir. Não é um equilíbrio positivo.",
         "D": "\"Necessidades artificiais\" é uma ideia próxima da crítica da Escola de Frankfurt, mas não é o que **este** texto diz. Ele fala de mercadorias feitas no mesmo processo produtivo.",
         "E": "O texto não fala em organizar o ócio e o prazer; fala de como a lógica industrial domina o lazer."},
        "**Indústria cultural** (Adorno e Horkheimer): a cultura vira mercadoria produzida em série, e o lazer passa a reproduzir a lógica do trabalho. Ao ver \"diversão\" + \"capitalismo\" + \"mercadoria\", pense nesse conceito.",
        [rec("industria_cult", "correta"), rec("dialetica_escl", "analise"), rec("desc55", "C", "Descomplica")],
        [cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Lazer como prolongamento do trabalho"),
         cl(FIL, FILC, "Filosofia contemporânea", "Escola de Frankfurt: crítica da indústria cultural")],
        "**Objetivo:** compreender o conceito de indústria cultural aplicado ao tempo livre.\n\n**O que facilita:** a frase de abertura (\"diversão é o prolongamento do trabalho\").\n\n**O que dificulta:** C repete uma ideia do texto (recuperar-se para trabalhar) sem o sentido crítico.\n\n**Dados do INEP:** habilidade H21 de Ciências Humanas; dificuldade fácil (nota equivalente 577).",
        "Peça que a turma anote o que fez no último fim de semana de lazer e identifique quantas atividades foram consumo de produtos da indústria cultural (séries, redes, jogos). Discuta: o lazer é livre ou é guiado pelo mercado?",
        "Plataformas de *streaming* e redes sociais usam algoritmos para manter as pessoas consumindo conteúdo pelo maior tempo possível. Muitos analistas retomam a ideia de indústria cultural para discutir esse modelo.",
        recp("industria_cult", "dialetica_escl"),
        fontes(55)),
}

salvar(PROVA, F)

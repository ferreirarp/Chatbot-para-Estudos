#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 66 a 75 (Ciências Humanas).

URLs: Poliedro Resolve (lista de links lida no lote 1) e resultados do WebSearch desta sessão.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D1_CD1"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-1-03-11-2024-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2024"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/primeiro-dia/{s}/"
PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D1_CD1.pdf"
SLUG = {
    66: "em-1960-primeira-pilula-anticoncepcional-foi-comercializada-nos-eua-e-em-poucos-anos-o-metodo",
    67: "internet-fortalece-o-engajamento-e-visibilidade-de-populacoes-tradicionais-e-indigenas-por-meio",
    68: "uma-unica-arvore-joga-entre-300-e-1000-litros-de-agua-por-dia-para-atmosfera-considerando",
    69: "atribuo-causa-desse-florescimento-esteril-um-sistema-de-educacao-falso-extraido-de-livros-sobre",
    70: "cada-objeto-e-em-si-mesmo-um-sistema-funcionando-sistemicamente-um-grande-supermercado",
    71: "26a-conferencia-clima-das-nacoes-unidas-foi-realizada-com-perspectiva-de-que-os-paises",
    72: "a-realidade-abordada-no-texto-indica-a-necessidade-de-se-promover-uma-etica-interpessoal-centrada-no",
    73: "no-inicio-seculo-xx-incorporacao-da-tecnica-de-producao-descrita-no-texto-promoveu-uma",
    74: "o-reconhecimento-da-festa-descrita-no-texto-como-patrimonio-historico-encontra-sustentacao-noa",
    75: "no-periodo-iluminista-os-espacos-sociais-mencionados-contribuiram-para",
}
FIL = "Filosofia: períodos e temas (complemento)"
SOC = "Sociologia: conceitos e temas (complemento)"
HIST = "História: períodos e historiografia (complemento)"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
DN73 = "https://diariodonordeste.verdesmares.com.br/ceara/cordel-casamento-e-racismo-veja-como-o-ceara-foi-citado-em-questoes-do-enem-2024-1.3579022"

for n in range(66, 76):
    novo(f"pol{n}", f"Resolução comentada da questão {n} (caderno azul) - Poliedro Resolve", POL.format(n=n), "comentario")
    novo(f"desc{n}", f"Questão {n} da prova azul do 1º dia do ENEM 2024 - Descomplica", DESC.format(s=SLUG[n]), "comentario")
novo("prova24_d1", "Caderno azul do 1º dia do ENEM 2024 (PDF oficial do INEP)", PDF, "dados")
novo("cnn_clima", "Enem 2024: desafios brasileiros na questão climática e COP são destaques (CNN Brasil)", "https://www.cnnbrasil.com.br/educacao/enem-2024-desafios-brasileiros-na-questao-climatica-e-cop-sao-destaques/", "artigo")
novo("dn73", "Cordel, casamento e racismo: veja como o Ceará foi citado em questões do Enem 2024 (Diário do Nordeste)", DN73, "artigo")
novo("est_caiu", "Caiu no Enem 2024: confira assuntos que foram temas das questões do exame (Estratégia Vestibulares)", "https://vestibulares.estrategia.com/portal/noticias/caiu-no-enem-2024-confira-assuntos-que-foram-temas-das-questoes-do-exame/", "artigo")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Ciências Humanas; dificuldade {nivel} (nota equivalente {nota}).{extra}"


def pol(n):
    return POL.format(n=n)


def desc(n):
    return DESC.format(s=SLUG[n])


F = {
    "66": mc(
        "Texto da revista *História, Ciências, Saúde — Manguinhos*: em 1960, a primeira **pílula anticoncepcional** foi vendida nos EUA e logo se espalhou pelo mundo, inclusive pelo Brasil. Aqui, sua chegada coincidiu com as **discussões neomalthusianas** sobre crise demográfica (a ideia de que o crescimento populacional precisava ser contido), com a modernização acelerada e com o crescimento da indústria farmacêutica multinacional.\n\nA pergunta: qual foi o efeito social desse avanço tecnológico?",
        "A pílula deu às pessoas um meio prático de decidir **quando e quantos filhos ter**, e chegou junto com o debate sobre controle da natalidade. Isso colocou em discussão pública temas antes restritos à vida privada: contracepção, número de filhos, papel da mulher. O efeito foi a **ampliação do debate público sobre o planejamento familiar**. Resposta **C**.",
        {"A": "A pílula precisava (e precisa) de receita e acompanhamento; os médicos **continuaram** com papel central na regulação da fecundidade.",
         "B": "O debate moral (sobretudo religioso) sobre a pílula continuou; e o texto não fala de mídia estatal.",
         "D": "O texto cita a indústria farmacêutica multinacional, mas não diz que a pesquisa científica foi centralizada no sistema privado de saúde.",
         "E": "Houve reações religiosas, mas o efeito geral foi de mais escolha e debate, não de enrijecimento da vida doméstica."},
        "Neomalthusianismo + nova tecnologia contraceptiva = discussão sobre **controle de natalidade e planejamento familiar**. Guarde essa relação.",
        [rec("desc66", "correta", "Descomplica"), rec("pol66", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("História", HIST, "República populista (1945-1964)", "Chegada da pílula anticoncepcional ao Brasil nos anos 1960"),
         cl("Geografia", "Geografia: conceitos e população (complemento)", "População e demografia", "Neomalthusianismo e planejamento familiar")],
        "**Objetivo:** relacionar uma inovação tecnológica a mudanças sociais (H16).\n\n**O que facilita:** a menção às discussões sobre crise demográfica.\n\n**O que dificulta:** é preciso saber o que é neomalthusianismo.\n\n" + inep("H16", "fácil", 579),
        "Apresente as teorias demográficas (malthusiana, neomalthusiana, reformista) e mostre a queda da taxa de fecundidade no Brasil desde os anos 1960. Discuta o papel da pílula nessa mudança.",
        "A taxa de fecundidade no Brasil está abaixo do nível de reposição, segundo o IBGE, e o envelhecimento da população voltou ao centro do debate demográfico.",
        recp("desc66", "pol66"),
        (desc(66), pol(66), PDF)),
    "67": mc(
        "Texto do *Nexo Jornal*: a internet fortalece o engajamento e a **visibilidade** de populações tradicionais e indígenas (redes sociais, rádios, mídia digital). Também promove a criação de **mercados** e inovação no financiamento, **integrando pequenos agricultores e produtores da floresta a cadeias de abastecimento maiores**.\n\nA pergunta: como a tecnologia amplia a rentabilidade dessas comunidades?",
        "Com a internet, os produtos das comunidades chegam a mais compradores e a cadeias maiores, e elas ganham acesso a financiamento. Isso **valoriza o que é produzido localmente** e aumenta a renda. A tecnologia possibilita a **valorização da economia local**. Resposta **A**.",
        {"B": "A visibilidade cultural aparece, mas a pergunta é sobre **rentabilidade** (renda); projetos culturais não são o mecanismo descrito.",
         "C": "O texto não fala em criar regras comerciais.",
         "D": "Não há menção a escolas ou infraestrutura educacional.",
         "E": "O texto não fala de qualificação profissional, muito menos de torná-la homogênea."},
        "Quando a pergunta fala em **rentabilidade**, procure no texto as palavras ligadas a dinheiro e mercado (\"mercados\", \"financiamento\", \"cadeias de abastecimento\").",
        [rec("desc67", "correta", "Descomplica"), rec("pol67", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Geografia", "Características e transformações das estruturas produtivas", "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Internet e economia de comunidades tradicionais"),
         cl("Geografia", DOM, "Origem e evolução do conceito de sustentabilidade", "Bioeconomia e produtos da floresta")],
        "**Objetivo:** relacionar tecnologias de comunicação a mudanças econômicas locais (H19).\n\n**O que facilita:** o texto cita mercados e cadeias de abastecimento.\n\n**O que dificulta:** B atrai pela parte inicial do texto (visibilidade cultural).\n\n" + inep("H19", "fácil", 537),
        "Pesquise com a turma exemplos de cooperativas da Amazônia que vendem pela internet (castanha, açaí, artesanato). Discuta vantagens e riscos da entrada nesses mercados.",
        "A chamada bioeconomia da floresta em pé ganhou espaço no debate ambiental, especialmente com a COP30 em Belém.",
        recp("desc67", "pol67"),
        (desc(67), pol(67), PDF)),
    "68": mc(
        "**Texto I**: uma única árvore lança entre **300 e 1.000 litros de água por dia** na atmosfera; como uma pessoa consome no mínimo 120 litros por dia, uma árvore poderia \"produzir água\" para até oito pessoas.\n**Texto II**: a Amazônia perdeu, em setembro de 2021, mais de 4 mil campos de futebol de floresta por dia; no mês, **1.224 km²** devastados, a pior marca para setembro em 10 anos (dados do Imazon).\n\nA pergunta: para a Amazônia, o que a relação entre os textos indica que diminui?",
        "As árvores devolvem água ao ar pela **evapotranspiração**; esse vapor sobe, forma nuvens e cai como **chuva convectiva**, muito típica da Amazônia (as \"chuvas da tarde\" de Belém, citadas na fonte). Menos floresta significa menos vapor e, portanto, **menor intensidade de chuvas convectivas**. Resposta **E**.",
        {"A": "Os ventos alísios dependem da circulação geral da atmosfera, não do desmatamento local.",
         "B": "O desmatamento tende a **aumentar** o aquecimento do solo exposto, não a reduzi-lo.",
         "C": "A temperatura do oceano não depende do desmatamento amazônico, e os textos não falam disso.",
         "D": "Ao trocar floresta escura por pasto ou solo claro, a refletividade (albedo) tende a **aumentar**, não a diminuir."},
        "Árvore → transpiração → vapor → nuvem → chuva. Se o texto fala de árvore \"jogando água na atmosfera\" e de desmatamento, a consequência é **menos chuva**.",
        [rec("desc68", "correta", "Descomplica"), rec("pol68", "analise", "Poliedro Resolve"), rec("cnn_clima", "enunciado", "CNN Brasil")],
        [cl("Geografia", DOM, "Situação geral da atmosfera e classificação climática", "Evapotranspiração e chuvas convectivas na Amazônia"),
         cl("Geografia", DOM, "As questões ambientais contemporâneas", "Desmatamento e redução das chuvas")],
        "**Objetivo:** relacionar desmatamento e dinâmica climática (H29).\n\n**O que facilita:** o Texto I liga árvore e água na atmosfera.\n\n**O que dificulta:** é preciso conhecer o termo \"chuva convectiva\" e perceber que D e B iriam no sentido oposto.\n\n" + inep("H29", "fácil", 582),
        "Conta rápida com a turma: 1.000 L ÷ 120 L ≈ 8 pessoas (por isso \"até oito\"). Depois, apresente os \"rios voadores\": a umidade da Amazônia que leva chuva ao Centro-Sul do Brasil.",
        "Secas severas na Amazônia nos últimos anos, com rios em níveis muito baixos, reforçaram o debate sobre o papel da floresta no ciclo da água.",
        recp("desc68", "pol68", "cnn_clima"),
        (desc(68), pol(68), PDF)),
    "69": mc(
        "Trecho de **Mary Wollstonecraft**, *Reivindicação dos direitos da mulher* (século XVIII). Ela atribui o \"florescimento estéril\" das mulheres a uma **educação falsa**, baseada em livros escritos por homens que veem as mulheres \"mais como fêmeas do que como criaturas humanas\" e querem torná-las \"damas sedutoras\" em vez de esposas afetuosas e mães racionais. Por isso, as mulheres desejam apenas inspirar amor, \"quando deveriam nutrir uma ambição mais nobre e **exigir respeito por suas capacidades e virtudes**\".\n\nA pergunta: o que a autora reivindica para as mulheres?",
        "Wollstonecraft critica a educação que reduz a mulher a objeto de sedução e pede que ela seja respeitada por suas **capacidades e virtudes**, como ser humano racional. Ela reivindica a **valorização de seu papel social**. Resposta **C**.",
        {"A": "Neste trecho, ela não fala de política; e \"recuperação\" pressupõe que as mulheres já tinham participação política, o que o texto não diz.",
         "B": "Não há menção a salário.",
         "D": "Ela critica justamente quem vê as mulheres só pelo lado biológico (\"fêmeas\"); não pede distinção de padrões biológicos.",
         "E": "Cargos públicos não são mencionados no trecho."},
        "Fique no trecho: palavras como **educação, capacidades, virtudes, respeito** indicam o foco moral e social. Não projete na autora pautas que ela não cita aqui (voto, salário, cargos).",
        [rec("desc69", "correta", "Descomplica"), rec("pol69", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Filosofia", FIL, "Filosofia moderna", "Mary Wollstonecraft e a educação das mulheres"),
         cl("Sociologia", SOC, "Gênero e sexualidade", "Crítica à educação que reduz a mulher à sedução")],
        "**Objetivo:** reconhecer reivindicações de uma pensadora iluminista (H22).\n\n**O que facilita:** o fim do trecho diz o que ela quer.\n\n**O que dificulta:** quase nada; questão \"para não zerar\" segundo o INEP.\n\n" + inep("H22", "para não zerar", 427),
        "Compare Wollstonecraft com Rousseau (que defendia uma educação para as mulheres voltada a agradar os homens) e com a *Declaração dos Direitos da Mulher e da Cidadã*, de Olympe de Gouges.",
        "A desigualdade de gênero na educação e no trabalho segue em pauta; no Brasil, as mulheres hoje são maioria entre os concluintes do ensino superior, mas ainda ganham menos.",
        recp("desc69", "pol69"),
        (desc(69), pol(69), PDF)),
    "70": mc(
        "Trecho de **Milton Santos** (*A natureza do espaço*). Cada objeto funciona como um **sistema**: um supermercado ou shopping não existiria sem **vias rápidas**, estacionamentos, **transporte público com horários regulares** e coordenação interna. Armazéns, silos, **portos**, rede **rodoviária** e, sobretudo, **ferroviária** são exemplos de objetos complexos e sistêmicos.\n\nA pergunta: para que o território é cada vez mais dotado desses objetos?",
        "Todos os exemplos são de objetos que servem para **fazer circular** pessoas, mercadorias, informações: vias, transporte, portos, ferrovias, armazéns. O território é equipado para intensificar a **dinamização dos fluxos**. Resposta **E**.",
        {"A": "Silos, portos e ferrovias servem à produção e circulação; o texto não fala em desindustrialização.",
         "B": "Os objetos exigem **coordenação** (horários regulares, organização interna), não desregulamentação.",
         "C": "O texto fala de redes que ligam lugares, ou seja, de circulação; não de concentrar a produção.",
         "D": "Não há nada sobre renda."},
        "Em Milton Santos, \"fixos\" (objetos no território: estradas, portos) servem aos \"fluxos\" (o que circula). Viu lista de infraestrutura de transporte? Pense em fluxos.",
        [rec("desc70", "correta", "Descomplica"), rec("pol70", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Geografia", "Características e transformações das estruturas produtivas", "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Fixos e fluxos em Milton Santos"),
         cl("Geografia", "Geografia: conceitos e população (complemento)", "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Objetos técnicos e organização do território")],
        "**Objetivo:** reconhecer a função de objetos técnicos na organização do espaço (H17).\n\n**O que facilita:** os exemplos são todos de transporte e armazenagem.\n\n**O que dificulta:** o vocabulário de Milton Santos (\"sistemicamente\") pode assustar.\n\n" + inep("H17", "fácil", 558),
        "Peça que a turma mapeie os objetos técnicos que sustentam um supermercado do bairro (rodovias, centros de distribuição, portos de onde vêm os produtos). Introduza os conceitos de fixos e fluxos.",
        "Gargalos logísticos (estradas, ferrovias, portos) aparecem com frequência no noticiário sobre o escoamento da safra brasileira.",
        recp("desc70", "pol70"),
        (desc(70), pol(70), PDF)),
    "71": mc(
        "Texto (*Nexo Jornal*) sobre a **COP-26**, conferência do clima da ONU. Ela foi realizada para que os países ampliassem seus compromissos e evitassem um aquecimento acima de **1,5 °C**, meta discutida desde o Acordo de Paris (2015). A **pressão do setor empresarial** teve impacto positivo: o movimento Empresários pelo Clima, liderado pelo CEBDS, reuniu 119 CEOs e 14 instituições privadas de diversos setores. O Brasil saiu com o compromisso de reduzir **50%** dos gases de efeito estufa até 2030 em relação a 2005 (antes, a meta era de 43%).\n\nA pergunta: o compromisso do Brasil resultou de tensionamentos promovidos por quem?",
        "Duas pressões aparecem: a da **conferência da ONU**, um organismo **supranacional** que cobra metas mais ambiciosas, e a do **setor empresarial organizado** (CEBDS, CEOs), parte da **sociedade civil**. O compromisso resultou da pressão de **organismos supranacionais e sociedade civil**. Resposta **D**.",
        {"A": "Povos ribeirinhos e segmentos culturais não aparecem no texto.",
         "B": "Não há menção a blocos econômicos nem a militares.",
         "C": "Cientistas e universidades não são citados como agentes da pressão neste texto.",
         "E": "Não há nada sobre turismo; e o governo é quem **assume** o compromisso, não quem pressiona."},
        "Identifique **quem age** no texto: a ONU (COP) e as empresas organizadas. Depois traduza para categorias: ONU = supranacional; empresas, ONGs, movimentos = sociedade civil.",
        [rec("desc71", "correta", "Descomplica"), rec("cnn_clima", "enunciado", "CNN Brasil"), rec("pol71", "analise", "Poliedro Resolve")],
        [cl("Geografia", "Formas de organização social, movimentos sociais, pensamento político e ação do Estado", "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "COP-26 e metas climáticas do Brasil"),
         cl("Geografia", DOM, "As questões ambientais contemporâneas", "Mudanças climáticas e redução de emissões")],
        "**Objetivo:** identificar atores sociais em negociações ambientais internacionais (H9).\n\n**O que facilita:** o texto cita a ONU e o setor empresarial.\n\n**O que dificulta:** é preciso classificar empresários como sociedade civil e a ONU como organismo supranacional.\n\n" + inep("H9", "mediana", 623),
        "Simule uma COP em sala: grupos representam países, empresas, ONGs e povos tradicionais. Ao fim, discuta quem pressionou quem e que metas foram acordadas.",
        "O Brasil sediou a COP30, em Belém, em 2025, o que trouxe de volta o debate sobre metas de redução de emissões e desmatamento.",
        recp("desc71", "cnn_clima", "pol71"),
        (desc(71), pol(71), PDF)),
    "72": mc(
        "Texto da *Revista Educação Especial*: a pessoa com deficiência (visual, auditiva, física ou mental) está em posição de **grande vulnerabilidade** em relação às pessoas sem deficiência, com forte **assimetria nas relações de poder**. Essa assimetria aumenta conforme a severidade do caso e se a pessoa pertencer a outro grupo de risco, como mulher ou criança.\n\nA pergunta: que ética interpessoal a realidade descrita pede?",
        "Se há vulnerabilidade e desigualdade de poder, a resposta ética é **cuidar, proteger e valorizar** a pessoa, reconhecendo sua dignidade. É uma ética centrada no **cuidado, proteção e valorização dos indivíduos**. Resposta **A**.",
        {"B": "\"Perdão e tolerância dos responsáveis\" trata como aceitável a situação de abuso; o texto pede o contrário: proteger quem é vulnerável.",
         "C": "Cercear e controlar entidades não é uma ética **interpessoal**; e o texto não fala de entidades.",
         "D": "Leis e punição podem ajudar, mas são respostas jurídicas, não uma ética das relações entre pessoas.",
         "E": "Fechar-se em si mesmo (ensimesmamento) e ser indulgente com os agentes não enfrenta a vulnerabilidade."},
        "\"Ética interpessoal\" = como as pessoas devem tratar umas às outras. Diante de vulnerabilidade, pense em **cuidado**.",
        [rec("desc72", "correta", "Descomplica"), rec("pol72", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Filosofia", FIL, "Ética e moral", "Ética do cuidado e pessoas com deficiência"),
         cl("Sociologia", "Formas de organização social, movimentos sociais, pensamento político e ação do Estado", "A luta pela conquista de direitos pelos cidadãos", "Vulnerabilidade e direitos das pessoas com deficiência")],
        "**Objetivo:** reconhecer princípios éticos diante de situações de vulnerabilidade (H25).\n\n**O que facilita:** as outras alternativas destoam muito.\n\n**O que dificulta:** quase nada; questão \"para não zerar\" segundo o INEP.\n\n" + inep("H25", "para não zerar", 417),
        "Discuta a Lei Brasileira de Inclusão e o conceito de capacitismo. Peça que a turma avalie a acessibilidade da escola e proponha melhorias.",
        "O debate sobre capacitismo e acessibilidade aparece cada vez mais na mídia, no esporte paralímpico e em discussões sobre inclusão escolar.",
        recp("desc72", "pol72"),
        (desc(72), pol(72), PDF)),
    "73": mc(
        "Trecho de **Gilmar de Carvalho** sobre a **xilogravura** no cordel. As capas dos folhetos, ilustradas com postais fotográficos, desenhos ou cenas de filmes, demoravam mais de uma semana para virar clichês (matrizes de impressão) em Recife ou Fortaleza. Por isso, **santeiros e artesãos locais** passaram a cortar na **umburana** (madeira fácil de talhar e abundante) princesas, dragões e cangaceiros.\n\nA pergunta: no início do século XX, o que essa técnica renovou?",
        "A xilogravura mudou **as capas** dos folhetos: em vez de fotos e clichês feitos longe, imagens talhadas em madeira por artesãos da região, com estilo próprio. Isso renovou a **aparência visual dos livretos**, ou seja, a **estética editorial**. Resposta **D**.",
        {"A": "Os folhetos de cordel são literatura popular; o texto não fala de jornalismo.",
         "B": "O texto trata das **capas**, não das histórias. A narrativa em versos continuou a mesma; mudou a imagem que a acompanhava.",
         "C": "Artesãos passaram a talhar matrizes, mas isso não configura renovação da indústria regional; o foco é visual.",
         "E": "A xilogravura de cordel é uma arte **popular**, feita por santeiros e artesãos, não cultura erudita."},
        "Repare **em que parte do folheto** a mudança aconteceu: nas capas. Capa, ilustração e impressão são assunto de **edição** (estética editorial), não do texto.",
        [rec("desc73", "correta", "Descomplica"), rec("dn73", "enunciado", "Diário do Nordeste"), rec("pol73", "analise", "Poliedro Resolve")],
        [cl("História", "Diversidade cultural, conflitos e vida em sociedade", "Cultura Material e imaterial", "Xilogravura nas capas de cordel"),
         cl("Artes", "Produção e recepção de textos artísticos", "Artes Visuais", "Xilogravura popular nordestina")],
        "**Objetivo:** reconhecer transformações em uma manifestação cultural popular (H5).\n\n**O que facilita:** o texto fala de capas e imagens.\n\n**O que dificulta:** B é muito atraente, porque cordel é literatura; é preciso perceber que só a capa mudou. O INEP classificou a questão como \"impossível\" (nota equivalente 806), sinal de que a maioria errou.\n\n**Armadilha principal:** marcar \"narrativa literária\" (B) por associar cordel a literatura, sem notar que o texto trata da produção das capas.\n\n" + inep("H5", "impossível", 806),
        "Faça uma oficina de \"xilogravura\" com isopor (bandejas) e tinta, criando capas para cordéis escritos pela turma. Mostre obras de J. Borges e outros xilogravadores nordestinos.",
        "A literatura de cordel foi reconhecida como patrimônio cultural imaterial brasileiro pelo Iphan, e a xilogravura de cordel influencia designers e artistas contemporâneos.",
        recp("desc73", "dn73", "pol73"),
        (desc(73), DN73, PDF)),
    "74": mc(
        "Texto sobre o **Círio de Nazaré**, festa anual em Belém (PA), no segundo domingo de outubro. Sua estrutura vem do catolicismo devocional português do século XV. Até 1789 havia só ladainhas e novenas; em 1790, a Igreja autorizou a festa; a primeira procissão foi em 1793. Com mais de duzentos anos, a festa reúne \"um extenso mosaico de elementos integrados\".\n\nA pergunta: em que se apoia o reconhecimento da festa como patrimônio?",
        "O Círio é uma **celebração**: procissão, devoção, música, comidas, saberes que se repetem todo ano. Bens desse tipo são **imateriais** e são protegidos pelo **registro** (no Brasil, pelo Iphan), e não pelo tombamento, usado para bens materiais como prédios. O reconhecimento se apoia no **registro de bens culturais de natureza imaterial**. Resposta **B**.",
        {"A": "Políticas locais podem apoiar a festa, mas o reconhecimento como patrimônio nacional se faz pelo registro de bem imaterial.",
         "C": "Tombamento é para bens **materiais** (prédios, sítios); uma festa não se tomba. E não há sítio arqueológico privado envolvido.",
         "D": "\"Salvaguarda de elementos sacros\" restringe a festa ao lado religioso; o texto fala de um mosaico de elementos e o instrumento é o registro.",
         "E": "Ser uma festa cristã não é o critério de reconhecimento; o patrimônio imaterial reconhece manifestações de várias religiões e origens."},
        "Regra prática: **prédio se tomba, festa se registra**. Patrimônio material = tombamento; patrimônio imaterial = registro.",
        [rec("desc74", "correta", "Descomplica"), rec("est_caiu", "enunciado", "Estratégia Vestibulares"), rec("pol74", "analise", "Poliedro Resolve")],
        [cl("História", "Diversidade cultural, conflitos e vida em sociedade", "Cultura Material e imaterial", "Círio de Nazaré como patrimônio imaterial"),
         cl("Sociologia", "Diversidade cultural, conflitos e vida em sociedade", "Cultura Material e imaterial", "Registro × tombamento")],
        "**Objetivo:** reconhecer instrumentos de proteção do patrimônio cultural (H3).\n\n**O que facilita:** é uma festa, claramente imaterial.\n\n**O que dificulta:** é preciso conhecer a diferença entre registro e tombamento; D e E usam o caráter religioso para confundir. Difícil segundo o INEP.\n\n" + inep("H3", "difícil", 663),
        "Monte com a turma uma lista de bens tombados (prédios, conjuntos urbanos) e registrados (festas, saberes, ofícios) da sua região, consultando o site do Iphan.",
        "O Círio de Nazaré reúne multidões em Belém todo mês de outubro e é um dos exemplos mais conhecidos de patrimônio imaterial brasileiro.",
        recp("desc74", "est_caiu", "pol74"),
        (desc(74), pol(74), PDF)),
    "75": mc(
        "Trecho de **Jürgen Habermas** sobre o Iluminismo. Os **salões** permitiam aos escritores entrar no mundo dos poderosos; aos poucos, tornaram-se o reduto dos filósofos do \"Alto Iluminismo\". Os **cafés** eram o oposto: **abertos a todos**, \"a um passo da rua\", ficando com os \"tipos inferiores de literário\". Salões e cafés eram instituições do **espaço público literário** que mostram as bases sociais do Alto e do Baixo Iluminismo.\n\nA pergunta: para que esses espaços contribuíram?",
        "Os dois espaços **separavam** os pensadores por posição social (elite nos salões, escritores menores nos cafés): isso é **segregação**. Ao mesmo tempo, ambos eram lugares de conversa e debate que faziam as ideias **circularem**. Contribuíram para **segregar pensadores e aumentar a circulação de ideias**. Resposta **A**.",
        {"B": "O texto não fala de apoio a revolucionários nem de perseguição à nobreza; os salões até aproximavam escritores da elite.",
         "C": "Não há menção a poetisas ou à proibição de mulheres.",
         "D": "Não há censura nem coibição de patrocínio no texto.",
         "E": "Os espaços **separavam** grupos (não integravam); e o comércio urbano não é o tema."},
        "Quando o texto descreve dois espaços como \"antítese\" um do outro, ele está mostrando uma **divisão social**. Junte isso à função comum dos dois: debater ideias.",
        [rec("desc75", "correta", "Descomplica"), rec("pol75", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("História", "Formas de organização social, movimentos sociais, pensamento político e ação do Estado", "Revoluções sociais e políticas na Europa Moderna", "Salões e cafés no Iluminismo (Habermas)"),
         cl("Filosofia", FIL, "Filosofia moderna", "Esfera pública burguesa e circulação de ideias")],
        "**Objetivo:** reconhecer o papel de espaços sociais na difusão de ideias iluministas (H1).\n\n**O que facilita:** o texto contrapõe salões e cafés.\n\n**O que dificulta:** a alternativa junta duas ideias (segregar e circular) que parecem contraditórias à primeira vista.\n\n" + inep("H1", "fácil", 525),
        "Compare salões e cafés do século XVIII com espaços de debate de hoje (redes sociais, podcasts, grêmios estudantis). Quem tem acesso a cada um? Que ideias circulam?",
        "O conceito de esfera pública, de Habermas, é muito usado para discutir o papel das redes sociais no debate político atual.",
        recp("desc75", "pol75"),
        (desc(75), pol(75), PDF)),
}

if __name__ == "__main__":
    salvar(PROVA, F)

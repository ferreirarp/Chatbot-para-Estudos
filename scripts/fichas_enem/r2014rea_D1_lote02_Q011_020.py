#!/usr/bin/env python3
"""ENEM 2014, 2ª aplicação, 1º dia (caderno 3): fichas das questões 11 a 20 (Ciências Humanas)."""
from base import cl, mc, salvar
from r2014rea_D1_comum import FIL, GEO, HIS, PROVA, SOC, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/"
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026).
# Q12: a resolução do Projeto Agatha indica a letra A (gabarito oficial D) e ficou fora dos recursos.
# Q19: a resolução da Plataforma Assaad indica a letra A (gabarito oficial C) e ficou fora dos recursos.
registrar("11", "justica-e-primeira-virtude-das-instituicoes-sociais-como-verdade-o-e-dos-sistemas/", AS + "?p=26899")
registrar("12", "sendo-os-homens-por-natureza-todos-livres-iguais-e-independentes/", AS + "?p=26901")
registrar("13", "introducao-da-organizacao-cientifica-taylorista-trabalho-e-sua-fusao-com-o-fordismo/", AS + "?p=26902",
          AG + "sociologia/trabalho-1/12-enem-ppl-enem-2014-a-introducao-da-organizacao-cientifica-taylorista-do-trabalho-e-sua-fusao-com-o-fordismo.php")
registrar("14", "nas-ultimas-decadas-tem-se-observado-um-incremento-no-comercio-entre-o-brasil-e-china/", AS + "?p=26908")
registrar("15", "variacao-numero-de-imigrantes-internacionais-no-brasil-verificada-pela-analise-grafico/", AS + "?p=26907")
registrar("16", "trajetorias-de-participacao-das-regioes-sudeste-e-nordeste-apresentadas-no-mapa/",
          AS + "questao-16-caderno-branco-3-do-enem-2014-ppl/")
registrar("17", "em-janeiro-de-1928-tarsila-queria-dar-um-presente-de-aniversario-especial-ao-seu-marido/", AS + "?p=26927")
registrar("18", "mitologia-comparada-surge-no-seculo-xviii-essa-tendencia-influenciou/", AS + "?p=26934")
registrar("19", "areas-em-estabelecimento-de-atividades-economicas-sempre-se-colocaram/",
          agatha=AG + "historia/colonia-1/32-enem-ppl-2014-areas-em-estabelecimento-de-atividades-economicas-sempre-se-colocaram-como-grande.php")
registrar("20", "em-dezembro-de-1945-comecou-uma-greve-de-dois-meses-no-principal/", AS + "?p=26939",
          AG + "historia/contemporanea-3/02-enem-2014-ppl-em-dezembro-de-1945-comecou-uma-greve-de-dois-meses-no-principal-porto-da-africa.php")

ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
CSOC = "Sociologia: conceitos e temas (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
CFIL = "Filosofia: períodos e temas (complemento)"
CGEO = "Geografia: conceitos e população (complemento)"
GLOB = "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais"
LIB = "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX"

F = {
    "11": mc(
        "Trecho de John Rawls (\"Uma teoria da justiça\"; a prova grafou \"Hawls\"): a justiça é a primeira virtude das instituições sociais. Cada pessoa possui uma inviolabilidade fundada na justiça que nem o bem-estar da sociedade como um todo pode ignorar. Por isso, a justiça nega que a perda de liberdade de alguns se justifique por um bem maior partilhado por todos.\n\nA pergunta: qual é o elemento de ação e funcionamento da justiça, segundo o filósofo?",
        "O texto põe no centro **cada pessoa**: cada uma tem uma **inviolabilidade** que nem o bem-estar coletivo pode desrespeitar, e a liberdade de **alguns** não pode ser sacrificada por um bem maior. Para Rawls, a justiça funciona a partir do **indivíduo** e de seus direitos. Resposta **D**.",
        {"A": "O \"povo\" é coletivo; o texto diz justamente que o bem de todos não justifica sacrificar alguns indivíduos.",
         "B": "O Estado organiza as instituições, mas o texto funda a justiça na inviolabilidade de cada pessoa.",
         "C": "O governo não é mencionado como base da justiça.",
         "E": "O magistrado aplica as leis, mas não é o fundamento da justiça no texto."},
        "Quem tem a \"inviolabilidade\" de que o texto fala: o povo, o Estado ou cada pessoa?",
        recs("11"),
        [cl(FIL, CFIL, "Filosofia política", "Rawls: justiça e inviolabilidade do indivíduo"),
         cl(FIL, CFIL, "Filosofia contemporânea", "Uma teoria da justiça (1971)")],
        prof("11",
             "identificar o indivíduo como centro da teoria da justiça de Rawls.",
             "o texto diz \"cada pessoa possui uma inviolabilidade\".",
             "A atrai quem associa justiça ao bem coletivo; o texto rejeita sacrificar alguns pelo bem de todos.",
             "Observação: a prova grafa o autor como \"Hawls\"; o nome correto é John Rawls."),
        "Proponha o \"véu da ignorância\" de Rawls: a turma cria regras para a escola sem saber que papel cada um terá nela, e discute se as regras ficam mais justas.",
        "O debate sobre direitos individuais e interesse coletivo voltou com força em temas como vacinação obrigatória e uso de dados pessoais.",
        recsp("11"),
        fontes("11")),
    "12": mc(
        "Trecho de John Locke (\"Segundo tratado sobre o governo civil\"): sendo os homens, por natureza, livres, iguais e independentes, ninguém pode ser submetido ao poder político de outro sem dar consentimento. A única maneira de alguém renunciar à liberdade natural e entrar na sociedade civil é **concordar com outras pessoas** em unir-se em comunidade para viver com segurança e paz, gozando de suas propriedades e de mais proteção.\n\nA pergunta: segundo Locke, o que cada cidadão deve fazer para viver em sociedade?",
        "Para Locke, a sociedade civil nasce de um **acordo (contrato)**: cada pessoa **consente** em unir-se aos outros e aceitar regras comuns, em troca de segurança e proteção da propriedade. A palavra-chave do texto é **concordar**. Por isso, o cidadão deve **concordar com as normas estabelecidas para a vida em sociedade**. Resposta **D**.",
        {"A": "O texto diz que a pessoa renuncia à liberdade natural para entrar na sociedade civil; não a mantém.",
         "B": "Para Locke, os direitos naturais (vida, liberdade, propriedade) não são entregues: a sociedade existe para protegê-los.",
         "C": "É o contrário: ninguém pode ser expulso da propriedade nem submetido sem consentimento; não há submissão ao mais forte.",
         "E": "O texto fala em gozar garantidamente das propriedades, não em renunciar a elas."},
        "Que verbo do texto descreve como a pessoa entra na sociedade civil? É pela força ou pelo consentimento?",
        recs("12"),
        [cl(FIL, CFIL, "Filosofia moderna", "Contratualismo de Locke"),
         cl(FIL, ORG, LIB, "Liberalismo político: consentimento e propriedade")],
        prof("12",
             "reconhecer o consentimento como base da sociedade civil em Locke.",
             "o texto usa \"consentimento\" e \"concordar\".",
             "B atrai quem mistura Locke com outros contratualistas; para Locke, a sociedade protege os direitos naturais em vez de suprimi-los.",
             "Observação: uma resolução publicada (Projeto Agatha) indica outra letra para esta questão; por isso ela não entra nos recursos. As demais resoluções vistas concordam com o gabarito oficial."),
        "Monte com a turma um quadro comparando Hobbes, Locke e Rousseau: estado de natureza, motivo do contrato e papel do Estado.",
        "A ideia de governo baseado no consentimento dos governados, de Locke, aparece na Declaração de Independência dos Estados Unidos e em constituições atuais.",
        recsp("12"),
        fontes("12")),
    "13": mc(
        "Trecho de Ricardo Antunes: a organização científica do trabalho de Taylor, fundida ao fordismo, representou a forma mais avançada da racionalização capitalista do trabalho durante várias décadas do século XX.\n\nA pergunta: para alcançar a eficiência máxima, o que esse modelo faz?",
        "O **taylorismo** estuda cada movimento do trabalhador para eliminar desperdícios; o **fordismo** junta isso à **linha de montagem**. O resultado é a **decomposição da produção em tarefas fragmentadas e repetitivas**: cada trabalhador faz sempre a mesma pequena parte, e as partes se completam no produto final. Resposta **D**.",
        {"A": "Estruturas horizontalizadas e terceirização são marcas do toyotismo, não do taylorismo-fordismo, que é verticalizado.",
         "B": "Trabalhadores polivalentes são típicos do toyotismo; no fordismo o trabalhador é especializado numa única tarefa.",
         "C": "Produção em pequena escala com estoque baixo é o just in time do toyotismo; o fordismo produz em massa.",
         "E": "No fordismo o ritmo é imposto pela linha de montagem, não definido pelo trabalhador."},
        "Pense na linha de montagem: cada trabalhador faz o produto inteiro ou repete sempre a mesma parte?",
        recs("13"),
        [cl(SOC, CSOC, "Trabalho e sociedade", "Taylorismo e fordismo"),
         cl(HIS, PROD, "Diferentes formas de organização da produção", "Linha de montagem e produção em massa")],
        prof("13",
             "identificar a fragmentação das tarefas como característica do taylorismo-fordismo.",
             "o fordismo é tema conhecido.",
             "A, B e C descrevem o toyotismo; quem confunde os modelos erra."),
        "Peça que a turma monte uma \"linha de montagem\" de dobraduras de papel, com cada aluno fazendo uma etapa, e compare com cada aluno fazendo a peça inteira.",
        "Aplicativos de entrega e transporte são vistos por pesquisadores como uma nova forma de controle do ritmo de trabalho, por algoritmos.",
        recsp("13"),
        fontes("13")),
    "14": mc(
        "Dois gráficos do comércio Brasil-China em 2010. Vendas do Brasil para a China (US$ 30,8 bilhões): **básicos 83,7%**, semimanufaturados 11,8%, manufaturados 4,5%. Vendas da China para o Brasil (US$ 25,6 bilhões): **manufaturados 97,5%**, básicos 2,1%, semimanufaturados 0,4%.\n\nA pergunta: o que a comparação entre os gráficos demonstra?",
        "O Brasil vende à China sobretudo **produtos básicos** (83,7%): minério, soja, petróleo, os chamados **commodities**, matérias-primas com preço definido no mercado mundial. A China vende ao Brasil quase só **manufaturados** (97,5%). A comparação mostra a **posição do Brasil como grande exportador de commodities**. Resposta **A**.",
        {"B": "Há complementaridade: o Brasil vende matérias-primas e compra manufaturados, e a China faz o inverso.",
         "C": "Os gráficos mostram o contrário: é o Brasil quem exporta produtos básicos (agrícolas e minerais).",
         "D": "As trocas não são proporcionais: o Brasil exporta só 4,5% de manufaturados e importa 97,5%.",
         "E": "Os manufaturados (que incluem alta tecnologia) são quase tudo o que o Brasil compra da China; a participação não é restrita."},
        "O que o Brasil mais vende para a China? E o que mais compra? Que nome se dá a matérias-primas negociadas no mercado mundial?",
        recs("14"),
        [cl(GEO, PROD, GLOB, "Comércio Brasil-China e exportação de commodities"),
         cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Agronegócio e mineração na pauta exportadora")],
        prof("14",
             "comparar dois gráficos de setores e caracterizar a pauta de exportação brasileira.",
             "os percentuais são muito contrastantes.",
             "E atrai quem lê \"alta tecnologia\" como algo pequeno; é preciso perceber que manufaturados dominam a pauta chinesa."),
        "Peça que a turma consulte dados atuais do comércio exterior brasileiro (Comex Stat, do governo) e veja se o padrão com a China se mantém.",
        "A China segue como a maior parceira comercial do Brasil, com soja, minério de ferro e petróleo à frente das exportações brasileiras.",
        recsp("14"),
        fontes("14")),
    "15": mc(
        "Gráfico do IBGE: número de imigrantes internacionais no Brasil passou de **143 000** (entre 1995 e 2000) para **268 000** (entre 2005 e 2010).\n\nA pergunta: essa variação é resultado direto do quê?",
        "O número de imigrantes quase **dobrou** entre os dois períodos. O período de 2005 a 2010 inclui a **crise econômica internacional de 2008**, que atingiu sobretudo Estados Unidos, Europa e Japão. Muitos brasileiros que viviam nesses países voltaram, e estrangeiros também buscaram o Brasil, que sentiu menos a crise. A variação é resultado da **situação internacional de crise econômica**. Resposta **A**.",
        {"B": "Restrições europeias explicariam desvio de fluxos, mas o principal efeito da crise foi o retorno e a atração para um país menos afetado.",
         "C": "As paisagens naturais não mudaram entre os dois períodos; não explicam a variação.",
         "D": "Não houve, nesse período, mudança na legislação que explique o aumento.",
         "E": "A Copa de 2014 e a Olimpíada de 2016 ainda não tinham acontecido; não explicam o aumento de 2005-2010."},
        "Que grande acontecimento econômico mundial ocorreu entre 2005 e 2010? Como ele afetou os países ricos e o Brasil?",
        recs("15"),
        [cl(GEO, CGEO, "População e demografia", "Imigração internacional no Brasil (2005-2010)"),
         cl(HIS, ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Retorno de emigrantes e novos fluxos")],
        prof("15",
             "relacionar o aumento da imigração para o Brasil à crise econômica internacional de 2008.",
             "o gráfico mostra uma variação simples (quase o dobro).",
             "o gráfico não cita a crise; o aluno precisa ligar o período 2005-2010 a esse acontecimento."),
        "Peça que a turma pesquise de onde vieram os imigrantes recentes no Brasil (Haiti, Venezuela, Bolívia) e quais motivos os trouxeram.",
        "A partir de 2015, a imigração venezuelana se tornou o maior fluxo recente para o Brasil, com acolhimento pela Operação Acolhida em Roraima.",
        recsp("15"),
        fontes("15")),
    "16": mc(
        "Mapa com a participação das regiões no PIB do Brasil em 2002 e 2010 (em %): Norte 4,7 → 5,3; Nordeste **13 → 13,5**; Centro-Oeste 8,8 → 9,3; Sudeste **56,7 → 55,4**; Sul 16,9 → 16,5.\n\nA pergunta: as trajetórias do Sudeste e do Nordeste estão associadas, respectivamente, a quê?",
        "O **Sudeste perdeu** participação e o **Nordeste ganhou**. Isso reflete a **desconcentração industrial**: no Sudeste, os custos subiram (**mão de obra mais cara**, terrenos, impostos), e muitas empresas se mudaram; no Nordeste, governos estaduais ofereceram **incentivos fiscais** (redução de impostos) para atrair indústrias. Resposta **B**.",
        {"A": "A renda média no Sudeste não caiu, e não houve flexibilização ambiental que explique o ganho do Nordeste.",
         "C": "Rodovias e hidrelétricas não explicam a perda de participação do Sudeste nem o ganho do Nordeste.",
         "D": "O setor de serviços não diminuiu no Sudeste, e o agronegócio cresceu mais no Centro-Oeste do que no Nordeste.",
         "E": "Não houve descoberta de grandes jazidas de carvão no Nordeste; o carvão brasileiro fica no Sul."},
        "O Sudeste perdeu ou ganhou participação? E o Nordeste? Por que uma empresa sairia de uma região para outra?",
        recs("16"),
        [cl(GEO, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Desconcentração industrial e guerra fiscal"),
         cl(GEO, CGEO, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Desigualdades regionais no PIB")],
        prof("16",
             "ler a variação regional do PIB e associá-la à desconcentração industrial.",
             "o mapa mostra os números de 2002 e 2010 lado a lado.",
             "as variações são pequenas (cerca de 1 ponto); o aluno precisa reconhecer a tendência, não o tamanho."),
        "Peça que a turma pesquise uma fábrica que se mudou do Sudeste para o Nordeste (setores automotivo ou calçadista) e os motivos alegados.",
        "A reforma tributária aprovada em 2023 prevê reduzir a guerra fiscal entre estados, com a mudança na cobrança dos impostos sobre consumo.",
        recsp("16"),
        fontes("16")),
    "17": mc(
        "Texto I: a pintura **Abaporu**, de Tarsila do Amaral (1928): uma figura humana de pés e mãos enormes e cabeça pequena, sentada ao lado de um cacto, sob o sol. Texto II: Tarsila pintou o quadro de presente para Oswald de Andrade; acharam que parecia uma figura indígena antropófaga, e o nome, em tupi, significa \"homem que come carne humana\". Oswald escreveu o **Manifesto Antropófago** e fundaram o Movimento Antropofágico.\n\nA pergunta: o movimento pretendia se apropriar de quê?",
        "A **antropofagia**, no sentido do movimento, é uma metáfora: assim como certos indígenas comiam o inimigo para absorver suas qualidades, os artistas brasileiros deveriam **\"devorar\" a cultura europeia** (as vanguardas, as técnicas, as ideias) e transformá-la em algo **novo e brasileiro**. Resposta **A**.",
        {"B": "O Modernismo rompeu com a arte clássica e seus ideais de beleza; não queria copiá-los.",
         "C": "O movimento não tinha como objetivo celebrar o ideário republicano.",
         "D": "O movimento usou temas indígenas como metáfora, mas não buscou consagrar técnicas artísticas nativas.",
         "E": "A herança colonial não era o que se queria preservar; o movimento propunha uma nova cultura."},
        "No Manifesto Antropófago, \"devorar\" é uma metáfora. O que os artistas brasileiros deveriam \"devorar\" e o que fariam com isso?",
        recs("17"),
        [cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Modernismo e Movimento Antropofágico"),
         cl(HIS, CHIS, "Brasil República (1889-1930)", "Tarsila do Amaral e Oswald de Andrade")],
        prof("17",
             "compreender a proposta antropofágica de apropriação crítica da cultura europeia.",
             "o texto explica o nome e a origem do movimento.",
             "D atrai quem lê o tema indígena ao pé da letra; o aluno precisa entender a antropofagia como metáfora."),
        "Mostre \"Abaporu\" e \"Antropofagia\" (1929), de Tarsila, e peça que a turma identifique elementos europeus (formas modernas) e brasileiros (cores, temas).",
        "O Abaporu está no Museu de Arte Latino-Americana de Buenos Aires (Malba), e a ideia de antropofagia cultural segue citada em debates sobre identidade brasileira.",
        recsp("17"),
        fontes("17")),
    "18": mc(
        "Trecho de Marcel Detienne: a mitologia comparada surge no século XVIII e influenciou José de Alencar. Inspirado na \"Ilíada\", ele propôs em \"Iracema\" uma espécie de **mito fundador do povo brasileiro**. Assim como a Ilíada liga a formação do povo grego à Guerra de Troia (deflagrada pelo amor proibido de Helena e Páris), Iracema liga a formação do povo brasileiro aos conflitos entre índios e colonizadores, atravessados pelo amor proibido entre Iracema e o português Martim Soares Moreno.\n\nA pergunta: o que a comparação demonstra sobre as duas obras?",
        "As duas obras partem de **fatos históricos** (a guerra de Troia; a colonização do Ceará, com o português Martim Soares Moreno, que existiu) e os transformam em **mito** (amores proibidos, heróis, origens). Com isso, constroem uma **identidade**: a do povo grego e a do povo brasileiro, nascido do encontro entre índio e português. Elas **associam história e mito em suas construções identitárias**. Resposta **C**.",
        {"A": "O texto não trata da combinação entre folclore e cultura erudita.",
         "B": "Resistência e opressão não são o eixo da comparação; o eixo é o mito fundador.",
         "D": "O texto não opõe pacifismo e belicismo.",
         "E": "Revolta e conformismo não aparecem no texto."},
        "Para que serve um \"mito fundador\"? Que parte das obras é história e que parte é mito?",
        recs("18"),
        [cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Iracema como mito fundador"),
         cl(HIS, CHIS, "Brasil Império", "Romantismo e construção da identidade nacional")],
        prof("18",
             "reconhecer a relação entre história e mito na construção de identidades nacionais.",
             "o texto usa a expressão \"mito fundador\".",
             "as alternativas erradas trazem pares de conceitos abstratos; o aluno precisa identificar o par do texto (história e mito)."),
        "Peça que a turma compare Iracema com outro mito fundador (Rômulo e Remo, por exemplo) e identifique o que é história e o que é lenda.",
        "Debates sobre como a escola conta a história dos povos indígenas, previstos na Lei 11.645/2008, retomam a crítica a mitos fundadores idealizados.",
        recsp("18"),
        fontes("18")),
    "19": mc(
        "Trecho de Sheila de Castro Faria: áreas onde se estabeleciam atividades econômicas sempre atraíram pessoas. Foi assim no **litoral nordestino**, no início da colonização, com o pau-brasil, a cana-de-açúcar, o fumo, os alimentos e o comércio; o enriquecimento rápido estimulou o espírito de aventura.\n\nA pergunta: que efeito esse processo trouxe?",
        "As primeiras atividades econômicas da colônia (pau-brasil, cana, fumo) se instalaram **perto do mar**, porque a produção era **exportada** para a Europa pelos portos. Atraídas por essas atividades, as pessoas se **concentraram no litoral**. Esse padrão de ocupação, voltado para o mar, marca o Brasil até hoje. Resposta **C**.",
        {"A": "O lucro do açúcar ia em grande parte para a metrópole; não houve um ambiente intelectual efervescente na colônia nesse período.",
         "B": "As cidades coloniais do início eram pequenas; a riqueza estava nos engenhos, no campo.",
         "D": "A Coroa não favorecia os nascidos na colônia na concessão de títulos de nobreza.",
         "E": "As relações de trabalho se baseavam na escravidão, muito mais desiguais que as da metrópole."},
        "Por onde saíam o pau-brasil e o açúcar para a Europa? Onde, então, as pessoas foram morar?",
        recs("19"),
        [cl(HIS, CHIS, "Brasil Colônia", "Ocupação do litoral e economia açucareira"),
         cl(GEO, ORG, "Formação territorial brasileira", "Concentração populacional no litoral")],
        prof("19",
             "relacionar as primeiras atividades econômicas coloniais à concentração da população no litoral.",
             "o texto cita o litoral nordestino e produtos de exportação.",
             "o efeito (concentração litorânea) não está escrito no texto; o aluno precisa inferi-lo da lógica exportadora.",
             "Observação: uma resolução publicada (Plataforma Assaad) indica outra letra para esta questão; por isso ela não entra nos recursos. As demais resoluções vistas concordam com o gabarito oficial."),
        "Peça que a turma localize num mapa as capitais brasileiras e conte quantas ficam no litoral; depois discuta a relação com a colonização.",
        "Cerca de um quarto da população brasileira vive em municípios da zona costeira, segundo o IBGE, padrão que vem da colonização.",
        recsp("19"),
        fontes("19")),
    "20": mc(
        "Trecho de Cooper, Holt e Scott: em dezembro de 1945 começou uma greve de dois meses no principal porto da África Ocidental Francesa, Dacar. As autoridades só levaram os grevistas de volta ao trabalho com grandes aumentos de salário e aplicando todo o aparato de relações industriais usado na França, como se os grevistas fossem operários industriais modernos.\n\nA pergunta: durante o neocolonialismo, o trabalho forçado foi comum na África. Segundo o texto, sua superação deriva do quê?",
        "Quem mudou a situação foram os **próprios trabalhadores africanos**: a **greve de dois meses** obrigou as autoridades coloniais a conceder aumentos e a tratá-los com as mesmas regras dos operários franceses. A superação deriva da **resistência organizada dos trabalhadores nativos**. Resposta **C**.",
        {"A": "O texto não fala de crítica de intelectuais da metrópole.",
         "B": "Organismos multilaterais não aparecem no texto.",
         "D": "Não houve concessão espontânea dos empresários; as autoridades cederam por causa da greve.",
         "E": "O texto não fala de baixa lucratividade; fala de pressão dos grevistas."},
        "Quem agiu no episódio de Dacar? O que fez as autoridades cederem?",
        recs("20"),
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Greve de Dacar (1945-1946) e trabalho na África colonial"),
         cl(HIS, DIV, "História cultural dos povos africanos", "Resistência africana ao colonialismo")],
        prof("20",
             "identificar a ação dos trabalhadores africanos como motor da mudança nas relações de trabalho.",
             "o texto narra a greve e o resultado.",
             "D atrai quem não percebe que a concessão foi forçada pela greve."),
        "Peça que a turma pesquise movimentos de independência africanos após 1945 e o papel dos sindicatos e greves neles.",
        "Os movimentos operários africanos do pós-guerra ajudaram a abrir caminho para as independências das décadas de 1950 e 1960.",
        recsp("20"),
        fontes("20")),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 16 a 25."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D1_CD1"
LP, SOC, HIS = "Língua Portuguesa", "Sociologia", "História"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
PSOC = "produção literária e processo social"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
DIG = "Estudo dos gêneros digitais"
GRAM = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2023/enem-dia-1-prova-azul-05-11-2023-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2023"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/1dia/enem2023_1dia.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2023 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    16: "nesse-texto-lingua-brasileira-de-sinais-libras",
    17: "o-uso-nao-padrao-dos-colchetes-para-nomear-revista-atribui-lhes-uma-nova-funcao-e-esta",
    18: "embora-oriundas-de-momentos-historicos-diferentes-essas-letras-de-cancao-tem-em-comum",
    19: "o-uso-de-citacao-e-de-dados-estatisticos-nesse-texto-tem-o-objetivo-de",
    20: "nesse-texto-estrategia-usada-para-convencer-o-leitor-de-que-uma-grande-parcela-da-populacao",
    21: "ao-registrarem-usos-regionais-de-termos-da-area-medica-pesquisadores",
    22: "leitura-texto-permite-reconhecer-cantiga-de-voltar-como-patrimonio-linguistico-que",
    23: "representacao-da-mulher-apresentada-no-texto-pode-ser-explicada-pelo-texto-ii-no-que-diz-respeit",
    24: "esse-anuncio-publicitario-veiculado-durante-o-contexto-da-pandemia-de-covid-19-tem-por-finalidade",
    25: "com-perda-de-parte-da-lingua-na-infancia-narradora-tenta-voltar-falar-essa-tentativa-revela",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in range(16, 26):
    novo(f"pol{n}", f"Questão {n}, caderno azul: gabarito e resolução (Poliedro)", POL.format(n=n), "comentario")
novo("libras", "Língua brasileira de sinais (Libras)", "https://pt.wikipedia.org/wiki/L%C3%ADngua_brasileira_de_sinais", "wikipedia")
novo("var_ling", "Variação linguística", "https://pt.wikipedia.org/wiki/Varia%C3%A7%C3%A3o_lingu%C3%ADstica", "wikipedia")
novo("var_diatop", "Variação diatópica (regional)", "https://pt.wikipedia.org/wiki/Varia%C3%A7%C3%A3o_diat%C3%B3pica", "wikipedia")
novo("tropicalia", "Tropicália", "https://pt.wikipedia.org/wiki/Movimento_tropicalista", "wikipedia")
novo("festival67", "Festival de Música Popular Brasileira de 1967 (onde Alegria, alegria foi lançada)", "https://pt.wikipedia.org/wiki/Festival_de_M%C3%BAsica_Popular_Brasileira_1967", "wikipedia")
novo("racismo_estr", "Racismo estrutural", "https://pt.wikipedia.org/wiki/Racismo_estrutural", "wikipedia")
novo("racismo_br", "Racismo no Brasil", "https://pt.wikipedia.org/wiki/Discrimina%C3%A7%C3%A3o_racial_no_Brasil", "wikipedia")
novo("ponciá", "Ponciá Vicêncio, romance de Conceição Evaristo", "https://pt.wikipedia.org/wiki/Ponci%C3%A1_Vic%C3%AAncio", "wikipedia")
novo("jetsons", "Os Jetsons", "https://pt.wikipedia.org/wiki/Os_Jetsons", "wikipedia")
novo("direitos_mulheres", "Direitos das mulheres", "https://pt.wikipedia.org/wiki/Direitos_das_mulheres", "wikipedia")
novo("ligue180", "Ligue 180 (Central de Atendimento à Mulher)", "https://pt.wikipedia.org/wiki/Ligue_180", "wikipedia")
novo("viol_dom", "Violência doméstica no Brasil", "https://pt.wikipedia.org/wiki/Viol%C3%AAncia_dom%C3%A9stica_no_Brasil", "wikipedia")
novo("torto_arado", "Torto Arado, romance de Itamar Vieira Junior", "https://pt.wikipedia.org/wiki/Torto_Arado", "wikipedia")
novo("itamar", "Itamar Vieira Junior", "https://pt.wikipedia.org/wiki/Itamar_Vieira_J%C3%BAnior", "wikipedia")


def fontes(n):
    return (DESC.format(s=SLUG[n]), POL.format(n=n), OBJ)


F = {
    "16": mc(
        "O texto compara: mandioca, macaxeira e aipim são nomes da mesma planta em regiões diferentes. O mesmo acontece na **Libras**: a cor verde tem sinais diferentes no Rio, no Paraná e em São Paulo; \"cerveja\" é sinalizada de um jeito em São Paulo e de outro em Minas. Uma professora da Unesp explica que a língua de sinais **não é universal** e varia conforme a região, a idade e até o gênero de quem sinaliza, e também muda com o tempo.\n\nA pergunta: o que o texto mostra sobre a Libras?",
        "Tudo o que o texto descreve (variação por região, idade, gênero e mudança histórica) é o que acontece com **qualquer língua**, inclusive o português. A comparação com mandioca/macaxeira/aipim deixa isso claro. A Libras **passa por fenômenos de variação linguística como qualquer outra língua**. Resposta **A**.",
        {"B": "Os exemplos mostram **sinais diferentes para o mesmo sentido** (a mesma cor verde, a mesma bebida). Não é o sentido que muda, é a forma.",
         "C": "Trocar o sinal de algumas palavras é variação do vocabulário, não mudança na estrutura (gramática) da língua.",
         "D": "Exagero. É **uma** língua com variantes regionais, assim como o português do Brasil, e não uma língua diferente em cada região.",
         "E": "O texto não diz que as pessoas deixam de se entender. Variação regional não impede a comunicação."},
        "Quando o texto **compara** a Libras com o português (mandioca/aipim), a ideia central é a semelhança: a Libras funciona como as outras línguas.",
        [rec("libras", "correta"), rec("var_diatop", "D"), rec("desc16", "analise", "Descomplica")],
        [cl(LP, ASP, CTX, "Variação regional, etária e de gênero na Libras"),
         cl(LP, "Estudo do texto", "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas", "Texto de divulgação sobre a língua de sinais")],
        "**Objetivo:** reconhecer que a variação linguística também ocorre nas línguas de sinais.\n\n**O que facilita:** a comparação inicial com mandioca/macaxeira/aipim.\n\n**O que dificulta:** B e C usam vocabulário técnico (\"novo sentido\", \"mudança estrutural\") que parece sofisticado; D exagera a ideia de regionalismo.\n\n**Dados do INEP:** habilidade H26 de Linguagens; dificuldade mediana (nota equivalente 562).",
        "Convide a turma a pesquisar em vídeo o sinal de uma mesma palavra em dois estados. Discuta por que a ideia de uma língua de sinais \"universal\" é um mito, e quais países têm línguas de sinais próprias.",
        "A Libras é reconhecida como meio legal de comunicação no Brasil pela Lei nº 10.436/2002. O tema da inclusão de pessoas surdas reaparece no ENEM, que oferece videoprova em Libras.",
        recp("libras", "var_ling"),
        fontes(16)),
    "17": mc(
        "No editorial do primeiro número da revista **]cultura[**, o editor explica o nome: ele \"nasce entre dois **colchetes voltados para fora**\", e isso não é por acaso: são \"sinais **abertos, receptivos, propícios à circulação de ideias**\". A revista continua com assuntos \"saídos das estantes de uma grande livraria\": literatura, sociologia, filosofia, artes.\n\nA pergunta: o uso fora do padrão dos colchetes se relaciona a quê?",
        "Normalmente os colchetes se fecham para dentro: [assim]. Na revista, eles se abrem para fora: ]assim[. O próprio editor dá o sentido: abertura, recepção, circulação de ideias, ideias que vêm dos livros. Os colchetes expressam a **identidade da revista, voltada para a recepção e a promoção de ideias que circulam em livros**. Resposta **D**.",
        {"A": "O editor chama o nome de \"simples\" e \"familiar\". Nada indica público acadêmico especializado.",
         "B": "É o contrário: os colchetes são usados **fora** da norma. O efeito é de criatividade, não de rigor normativo.",
         "C": "A lista (literatura, sociologia, filosofia, artes) é variada, e o editor fala em \"interesses ampliados\". Não há exclusividade.",
         "E": "O texto cita um \"outro visual\", mas os colchetes estão no **nome** e se ligam à identidade da revista, não à organização dos artigos."},
        "Quando o próprio texto **explica** um recurso (\"são sinais abertos, receptivos...\"), a resposta repete essa explicação com outras palavras.",
        [rec("desc17", "correta", "Descomplica"), rec("obj", "E", "Curso Objetivo"), rec("pol17", "analise", "Poliedro")],
        [cl(LP, GRAM, "Sintaxe e pontuação", "Uso não padrão dos colchetes com valor expressivo"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Editorial que explica o nome de uma revista")],
        "**Objetivo:** reconhecer a ressignificação de um sinal gráfico e sua relação com o propósito do texto.\n\n**O que facilita:** o editorial explica o sentido dos colchetes.\n\n**O que dificulta:** as alternativas erradas trazem elementos do texto (\"visual\", temas das humanidades) ligados de forma errada.\n\n**Dados do INEP:** habilidade H27 de Linguagens; dificuldade mediana (nota equivalente 564).",
        "Mostre logotipos que usam sinais gráficos de modo criativo (parênteses, arroba, hashtag) e peça que a turma crie o nome de uma revista da escola usando um sinal de pontuação com sentido próprio, explicando a escolha num pequeno editorial.",
        "Marcas e veículos de comunicação usam cada vez mais sinais gráficos e símbolos digitais nos nomes. A questão mostra que a pontuação pode ganhar sentido expressivo além do uso gramatical.",
        recp("desc17", "obj"),
        fontes(17)),
    "18": mc(
        "Duas letras de Caetano Veloso, de épocas diferentes:\n- **Texto I**, \"Alegria, alegria\" (lançada em 1967): \"O sol nas **bancas de revista** / me enche de alegria e preguiça / **Quem lê tanta notícia**\", \"Por entre **fotos e nomes** / os olhos cheios de cores\".\n- **Texto II**, \"Anjos tronchos\" (2021): \"anjos tronchos do **Vale do Silício**\", \"o vício das **telas**\", \"minha história é um **denso algoritmo**\", \"E mais, e mais, e mais, e mais\".\n\nA pergunta: o que as duas letras têm em comum?",
        "No Texto I, o eu lírico anda no meio de **excesso de notícias, fotos e nomes** das bancas de revista, a mídia de massa dos anos 1960. No Texto II, o excesso vem das **telas e algoritmos** do Vale do Silício (\"mais, e mais, e mais\"). Em cada época, a tecnologia de comunicação produz uma **enxurrada de informação**. É a **percepção da profusão de informações gerada pela tecnologia**. Resposta **B**.",
        {"A": "É a armadilha mais forte: as duas letras têm cores (\"olhos cheios de cores\", \"azuis mais do que azuis\"). Mas no Texto I as cores não criticam nada; fazem parte da alegria do passeio. A cor é detalhe, não o ponto em comum.",
         "C": "Vício e virtude aparecem só no Texto II (\"virtuoso no vício\"). O Texto I não tem esse contraste.",
         "D": "\"Por que não, por que não?\" sugere liberdade no Texto I, mas o Texto II fala de manipulação por algoritmos, não de liberdade de expressão.",
         "E": "\"Vende venda a vendedores\" fala do comércio no Texto II, mas de dados e atenção, não de notícias. O Texto I não critica o comércio de notícias."},
        "Em questões de \"o que os dois textos têm em comum\", teste cada alternativa nos **dois** textos. Se só funciona em um, está errada. E lembre: banca de revista também é tecnologia de informação, a da época.",
        [rec("tropicalia", "correta"), rec("festival67", "analise"), rec("desc18", "A", "Descomplica"), rec("obj", "C", "Curso Objetivo")],
        [cl(LP, LIT, "relações entre literatura, outras artes e outros saberes", "Canções de Caetano Veloso de 1967 e 2021: excesso de informação"),
         cl(LP, DIG, "a função social das novas tecnologias", "Da banca de revista ao algoritmo: tecnologia e informação")],
        "**Objetivo:** comparar duas letras de canção de épocas distintas e identificar um tema comum.\n\n**O que facilita:** o Texto II é explícito sobre tecnologia (Vale do Silício, telas, algoritmo).\n\n**O que dificulta:** perceber as bancas de revista do Texto I como \"tecnologia\" que gera excesso de informação exige repertório histórico. A presença de cores nos dois textos torna A muito atraente. Esse conjunto explica o desempenho muito baixo.\n\n**Dados do INEP:** habilidade H28 de Linguagens; dificuldade classificada como \"impossível\" (nota equivalente 761), a mais difícil da prova de Linguagens.\n\n**Observação:** a referência da prova cita uma edição de 1990, mas \"Alegria, alegria\" foi lançada no festival de 1967.",
        "Toque as duas canções e peça que os alunos listem, em duas colunas, as palavras ligadas a informação e tecnologia. Depois discuta: qual seria a \"banca de revista\" de hoje? O que mudou entre ler jornal na banca e rolar um *feed*?",
        "\"Anjos tronchos\" está no álbum *Meu coco* (2021). O tema das redes sociais e dos algoritmos que disputam nossa atenção está no centro de debates sobre saúde mental, uso de celular nas escolas e regulação das plataformas.",
        recp("tropicalia", "festival67", "obj"),
        fontes(18)),
    "19": mc(
        "O texto começa com uma estrofe do poeta Baticum Proletário (\"São tantas formas de matar um preto [...] O PRETO sempre merece morrer\"), que trabalha com jovens negros da periferia de Fortaleza contra o racismo estrutural. Depois traz dados do **Atlas da Violência**: em 2019, **negros foram 77% das vítimas de homicídio**; um negro tem **quase 2,7 vezes mais chance de ser morto** que um branco.\n\nA pergunta: qual o objetivo da citação e dos dados estatísticos?",
        "A estrofe denuncia, pela arte, que a morte de pessoas negras é tratada como \"justificada\". Os números confirmam isso com dados oficiais. As duas estratégias trabalham juntas para **reforçar a ideia de que os negros são vítimas em potencial da violência**. Resposta **D**.",
        {"A": "O texto valoriza a poesia, mas não diz que as mortes \"crescem a cada dia\". Os dados são de um ano (2019), sem série histórica.",
         "B": "Nenhum dado mede a presença do tema na literatura. \"Crescimento exponencial\" não aparece.",
         "C": "Não há números sobre a quantidade de expressões artísticas. Os dados são sobre homicídios.",
         "E": "O texto fala em \"movimento de resistência crescente\", mas os dados estatísticos não medem participação de jovens. Eles mostram quem morre."},
        "Para saber o **objetivo** de um dado ou de uma citação, pergunte: que ideia ele **comprova**? Aqui, os números falam de quem morre, e não de arte ou de participação.",
        [rec("racismo_estr", "correta"), rec("racismo_br", "analise"), rec("desc19", "E", "Descomplica")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Citação e dados estatísticos como argumentos"),
         cl(SOC, SOCC, "Relações étnico-raciais", "Violência letal contra a população negra")],
        "**Objetivo:** reconhecer a função argumentativa da citação e dos dados estatísticos.\n\n**O que facilita:** os dados são diretos e a estrofe é explícita.\n\n**O que dificulta:** as alternativas erradas inventam relações de crescimento que o texto não sustenta; é preciso ler com atenção a palavra \"crescente\".\n\n**Dados do INEP:** habilidade H23 de Linguagens; dificuldade fácil (nota equivalente 501).",
        "Mostre à turma como o mesmo argumento ganha força com tipos diferentes de prova: um depoimento, um poema, um dado oficial. Peça que escrevam um parágrafo argumentativo usando um dado do Atlas da Violência e uma citação.",
        "O Atlas da Violência, publicado pelo Ipea e pelo Fórum Brasileiro de Segurança Pública, segue mostrando que a maioria das vítimas de homicídio no Brasil é negra. Slams e batalhas de rima se espalharam pelas periferias como forma de expressão política dos jovens.",
        recp("racismo_estr", "racismo_br"),
        fontes(19)),
    "20": mc(
        "Eliane Brum abre o texto com \"No princípio era o verbo\" (frase bíblica) e diz que a linguagem é o mundo que habitamos. Depois afirma que, por séculos, a linguagem serviu para **manter privilégios e deixar os outros de fora**: \"Quem entende **linguagem de advogados, juízes e promotores, linguagem de médicos, linguagem de burocratas, linguagem de cientistas**?\" A maior parte da população foi **impedida de compreender** a linguagem de quem decide seu destino.\n\nA pergunta: que estratégia a autora usa para convencer de que muita gente não entende a linguagem de quem tem poder?",
        "Para sustentar **essa** ideia, a autora lista linguagens especializadas (jurídica, médica, burocrática, científica) e diz que elas funcionam como barreira proposital, uma \"violência\". Ela **critica o obstáculo promovido pelos usos especializados da linguagem**. Resposta **E**.",
        {"A": "A origem religiosa (\"No princípio era o verbo\") abre o texto, mas serve para mostrar a importância da linguagem em geral, não para provar a exclusão da população.",
         "B": "O fim (\"o fim pode ser o silenciamento\") é a conclusão do texto, não o argumento usado para provar que a população não entende quem tem poder.",
         "C": "É a armadilha: o texto de fato descreve a relação entre sociedade e linguagem, mas isso é amplo demais. A pergunta é sobre a estratégia para **uma** ideia específica, e essa estratégia é a crítica às linguagens especializadas.",
         "D": "A pergunta \"o que acontece quando a palavra é destruída?\" aparece, mas trata do tema geral do texto, não de por que a população não entende advogados e médicos."},
        "Quando a pergunta delimita **uma** ideia do texto, ache o parágrafo que trata dela. Aqui é o 3º, com a lista de linguagens de advogados, médicos e burocratas.",
        [rec("desc20", "correta", "Descomplica"), rec("obj", "C", "Curso Objetivo"), rec("pol20", "analise", "Poliedro")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica às linguagens especializadas como forma de exclusão"),
         cl(LP, ASP, CTX, "Jargões profissionais: jurídico, médico, burocrático")],
        "**Objetivo:** identificar a estratégia argumentativa que sustenta uma tese específica do texto.\n\n**O que facilita:** a lista de profissões no 3º parágrafo.\n\n**O que dificulta:** A, B, C e D descrevem partes reais do texto. Só uma sustenta a tese delimitada na pergunta; quem lê a pergunta de modo genérico escolhe C. Isso explica a dificuldade alta.\n\n**Dados do INEP:** habilidade H24 de Linguagens; dificuldade dificílima (nota equivalente 704).",
        "Traga um trecho de contrato, bula de remédio ou sentença judicial e peça que a turma o reescreva em linguagem simples. Discuta quem ganha e quem perde quando um texto é difícil de entender.",
        "Movimentos pela linguagem simples ganharam espaço em órgãos públicos brasileiros, com iniciativas para reescrever comunicados, formulários e decisões judiciais de modo que qualquer cidadão entenda.",
        recp("desc20", "obj"),
        fontes(20)),
    "21": mc(
        "Pesquisadores da Universidade Federal do Ceará fizeram um **dicionário** que traduz sintomas ditos em **linguagem popular** (como *defruço*, *chanha*, *piloura*) para **termos médicos**. Sem conhecer essas palavras, o médico pode errar o diagnóstico. O reitor diz que o trabalho é um registro histórico e uma ferramenta importante, \"porque a comunicação é fundamental na relação médico-paciente\".\n\nA pergunta: ao registrar esses usos regionais, o que os pesquisadores fizeram?",
        "O dicionário serve de ponte: o paciente fala do seu jeito, e o médico consegue entender o que ele está sentindo. Assim, os pesquisadores **propiciaram melhor compreensão dos sintomas dos pacientes**. Resposta **D**.",
        {"A": "Os pesquisadores registraram palavras, não apontaram erros. O risco de erro é do médico que **desconhece** a variedade local, e o dicionário existe para evitar isso.",
         "B": "O texto cita o risco de diagnóstico errado, mas os pesquisadores não \"explicaram problemas\"; criaram uma solução.",
         "C": "Os sintomas são os mesmos; o que muda é o **nome** que o paciente dá a eles.",
         "E": "Não há doenças novas nem exclusivas da região. São nomes populares para sintomas conhecidos."},
        "Em textos sobre variação linguística, separe **a coisa** (o sintoma) do **nome** que ela recebe (a palavra regional). A variação está no nome.",
        [rec("var_diatop", "correta"), rec("desc21", "analise", "Descomplica"), rec("pol21", "A", "Poliedro")],
        [cl(LP, ASP, CTX, "Variação regional no vocabulário de sintomas"),
         cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Comunicação entre médico e paciente")],
        "**Objetivo:** reconhecer a importância social do registro da variação linguística.\n\n**O que facilita:** o texto explica a finalidade do dicionário.\n\n**O que dificulta:** A confunde quem registra a variedade com quem erra por desconhecê-la.\n\n**Dados do INEP:** habilidade H25 de Linguagens; dificuldade fácil (nota equivalente 530).",
        "Peça que os alunos perguntem a avós ou vizinhos como chamam sintomas comuns (dor de barriga, resfriado, tontura) e montem um pequeno glossário da turma. Discuta como isso ajudaria um profissional de saúde vindo de outra região.",
        "Programas que levam médicos a regiões distantes reacendem o tema: profissionais de outros estados ou países precisam entender o vocabulário local dos pacientes. Glossários regionais de saúde ajudam nesse atendimento.",
        recp("var_diatop", "var_ling"),
        fontes(21)),
    "22": mc(
        "No trecho de *Ponciá Vicêncio*, de Conceição Evaristo, Luandi volta à casa da mãe cantando uma **cantiga de voltar**, que aprendeu com o pai quando trabalhavam na terra dos brancos. Era uma canção que **os negros mais velhos ensinavam aos mais novos**; diziam que os homens, **lá na África**, a cantavam ao voltar da pesca ou da caça. Luandi **não entendia as palavras**, mas sabia que era uma língua que alguns negros, principalmente os velhos, **ainda falavam**. Era uma cantiga **alegre**.\n\nA pergunta: por que a cantiga é um patrimônio linguístico?",
        "A cantiga veio da África e passou **de boca em boca**, dos mais velhos para os mais novos, por gerações. Mesmo sem entender as palavras, Luandi a canta e a dança. Ela **preserva a ancestralidade africana por meio da tradição oral**. Resposta **C**.",
        {"A": "A língua **não** está extinta: o texto diz que alguns negros, principalmente os velhos, \"falavam ainda\".",
         "B": "A cantiga não fala de rotina de jovens. Ela vem dos antepassados e é cantada na volta para casa.",
         "D": "As palavras **não** são inteligíveis para Luandi: \"não entendia as palavras do canto\".",
         "E": "É uma \"cantiga alegre\", \"doce e vitoriosa\". Não expressa tristeza."},
        "Fique de olho nas frases do texto que **contradizem** uma alternativa: \"falavam ainda\" (contra A), \"não entendia as palavras\" (contra D), \"cantiga alegre\" (contra E).",
        [rec("ponciá", "correta"), rec("desc22", "analise", "Descomplica"), rec("obj", "A", "Curso Objetivo")],
        [cl(LP, LIT, PSOC, "Tradição oral e ancestralidade africana em Conceição Evaristo"),
         cl(HIS, "Diversidade cultural, conflitos e vida em sociedade", "História cultural dos povos africanos", "Cantos de origem africana transmitidos entre gerações")],
        "**Objetivo:** reconhecer a tradição oral como forma de preservar a memória cultural.\n\n**O que facilita:** o texto explica a origem e a transmissão da cantiga.\n\n**O que dificulta:** pouco; cada alternativa errada é desmentida por uma frase do trecho.\n\n**Dados do INEP:** habilidade H20 de Linguagens; dificuldade fácil (nota equivalente 527).",
        "Peça que os alunos tragam uma música, reza ou brincadeira que aprenderam com pessoas mais velhas da família. Discuta o que se preserva quando algo passa de geração em geração sem ser escrito. Relacione com o jongo e outros patrimônios imateriais afro-brasileiros.",
        "Conceição Evaristo, autora do conceito de \"escrevivência\", tornou-se uma das escritoras mais lidas e estudadas do país, e suas obras aparecem com frequência em vestibulares e em listas de leitura escolar.",
        recp("ponciá"),
        fontes(22)),
    "23": mc(
        "- **Texto I** (crônica): a autora assiste a um episódio de **Os Jetsons**, desenho sobre uma família do futuro. Jane Jetson dirige o carro voador e as **piadinhas machistas** sobre mulher ao volante se acumulam. A autora se espanta: o futuro do desenho tem robôs e carros voadores, mas as **relações entre as pessoas** continuam como no tempo das bisavós.\n- **Texto II** (Maria Rita Kehl): masculino e feminino são **\"formações imaginárias\"** que tentam criar uma diferença radical onde há só **mínimas diferenças**. Até o século 19, homens ocupavam o espaço público e mulheres, a vida privada.\n\nA pergunta: o que, no Texto II, explica a representação da mulher no Texto I?",
        "As piadas sobre Jane Jetson repetem uma ideia antiga (mulher não sabe dirigir) mesmo num futuro imaginário. O Texto II explica de onde isso vem: as diferenças entre homens e mulheres são **construções imaginárias**, e elas se **cristalizaram**, isto é, endureceram e passam de geração em geração. Resposta **C**.",
        {"A": "O Texto II fala da palavra feminina reservada ao espaço doméstico, mas no desenho não há censura: Jane está dirigindo. O problema são as piadas, um estereótipo.",
         "B": "É a armadilha: o Texto II fala da ausência da mulher na vida pública, mas no Texto I Jane **está** no espaço público, ao volante. O que persiste é a imagem estereotipada, não a ausência.",
         "D": "O Texto II diz o contrário: há só \"mínimas diferenças\". As \"limitações\" seriam imaginárias, não inerentes.",
         "E": "Não há dificuldade em atribuir papéis; o problema é que eles são atribuídos de forma rígida e repetida."},
        "Para \"o Texto II explica o Texto I\", ache a **ideia teórica** do Texto II e veja se ela dá conta do **exemplo** do Texto I. Aqui: \"formações imaginárias\" (teoria) explicam as piadas machistas (exemplo).",
        [rec("jetsons", "analise"), rec("direitos_mulheres", "correta"), rec("desc23", "B", "Descomplica"), rec("obj", "D", "Curso Objetivo")],
        [cl(LP, FUN, "Intertextualidade", "Diálogo entre crônica e ensaio sobre papéis de gênero"),
         cl(SOC, SOCC, "Gênero e sexualidade", "Estereótipos de gênero como construções imaginárias")],
        "**Objetivo:** relacionar um exemplo concreto (Texto I) a um conceito teórico (Texto II).\n\n**O que facilita:** a crônica é clara sobre o machismo das piadas.\n\n**O que dificulta:** o Texto II fala longamente da ausência feminina no espaço público, o que torna B muito atraente; é preciso perceber que, no desenho, Jane está no espaço público. Isso explica o desempenho baixo.\n\n**Dados do INEP:** habilidade H22 de Linguagens; dificuldade dificílima (nota equivalente 678).",
        "Peça que a turma analise desenhos e séries antigas e atuais: como as mulheres aparecem? Que papéis ocupam? Que piadas são feitas? Compare e discuta o que mudou e o que permanece.",
        "Os Jetsons foi exibido originalmente em 1962-1963. A crônica mostra como produtos culturais de décadas atrás continuam circulando e reproduzindo estereótipos de gênero, tema frequente em debates sobre mídia e educação.",
        recp("jetsons", "direitos_mulheres"),
        fontes(23)),
    "24": mc(
        "O anúncio da **Defensoria Pública** mostra três mulheres de máscara e o texto: \"**Eu uso máscara mas não me calo!**\". Diz que, em tempos de **isolamento social** pela covid-19, a Defensoria **alerta para o aumento da violência contra a mulher**, e termina: \"**Não se cale! Denuncie!**\". No alto, \"Disque 180\" e \"#JuntasSomosMaisFortes\".\n\nA pergunta: qual a finalidade do anúncio?",
        "O apelo central está nos verbos no imperativo: \"Não se cale! Denuncie!\" e no título \"mas não me calo\". O aumento da violência e o Disque 180 sustentam esse pedido. O anúncio quer **incentivar as mulheres a denunciar a violência durante o isolamento**. Resposta **E**.",
        {"A": "O Disque 180 aparece, mas é o **meio** para denunciar, não a finalidade do anúncio.",
         "B": "A Defensoria assina o anúncio, mas o texto não explica o que ela faz.",
         "C": "\"A Defensoria não para!\" é secundário. O foco é a mulher que deve denunciar.",
         "D": "O alerta sobre o aumento existe, mas serve ao pedido de denúncia. E o texto liga o aumento ao **isolamento**, não ao vírus em si."},
        "Em anúncios de campanha, procure o **verbo no imperativo** (\"Denuncie!\"): ele mostra o que se quer que o leitor faça, ou seja, a finalidade.",
        [rec("ligue180", "A"), rec("viol_dom", "correta"), rec("desc24", "analise", "Descomplica")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Anúncio de utilidade pública: incentivo à denúncia"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Máscara como símbolo: usar máscara sem se calar")],
        "**Objetivo:** identificar a finalidade de um anúncio de utilidade pública.\n\n**O que facilita:** o imperativo \"Denuncie!\" em destaque.\n\n**O que dificulta:** quase nada; todos os outros elementos (telefone, Defensoria, aumento da violência) estão no anúncio e servem de distratores.\n\n**Dados do INEP:** habilidade H21 de Linguagens; dificuldade \"para não zerar\" (nota equivalente 436), a mais fácil da prova.",
        "Peça que a turma identifique no anúncio: quem fala, para quem fala, o que pede, que dados usa e que imagens usa. Depois, discuta a ambiguidade do título (máscara contra o vírus × \"máscara\" do silêncio).",
        "O Ligue 180 funciona 24 horas, de graça, em todo o país. Durante a pandemia, órgãos públicos relataram aumento de casos de violência doméstica, já que muitas vítimas passaram a ficar mais tempo em casa com o agressor.",
        recp("ligue180", "viol_dom"),
        fontes(24)),
    "25": mc(
        "Em *Torto arado*, de Itamar Vieira Junior, a narradora perdeu **parte da língua** na infância. Muito tempo depois, tenta voltar a falar e escolhe a palavra **\"arado\"**: ela gostava de ver o pai arando a terra e do \"som redondo\" da palavra. Mas o som que sai é \"uma aberração\", como se houvesse um ovo quente no lugar da língua: \"**Era um arado torto, deformado, que penetrava a terra de tal forma a deixá-la infértil, destruída, dilacerada.**\"\n\nA pergunta: o que essa tentativa revela?",
        "A narradora compara a própria fala a um **arado torto**: assim como o arado defeituoso estraga a terra, sua língua ferida \"rasga\" a palavra. A linguagem é tratada como uma **ferramenta de lavoura**, e a tentativa frustrada de falar vira a imagem de um arado que destrói. Resposta **B**.",
        {"A": "O pai arando aparece como lembrança, mas o trecho fala da experiência da **narradora** ao tentar falar.",
         "C": "Ela estava sozinha, mas o texto não fala de medo da solidão. Fala da dificuldade de pronunciar.",
         "D": "A frustração é com a **fala**, não com a terra. A terra entra como imagem para descrever a palavra deformada.",
         "E": "Não há nada sobre o tempo parado. A narradora age: escolhe uma palavra e tenta dizê-la."},
        "Quando o texto compara uma coisa com outra (\"era um arado torto\"), pergunte: **o que** está sendo comparado a **quê**? Aqui, a palavra mal pronunciada é comparada a um arado que estraga a terra.",
        [rec("torto_arado", "correta"), rec("itamar", "analise"), rec("desc25", "D", "Descomplica")],
        [cl(LP, LIT, GEN, "Metáfora do arado torto para a fala da narradora"),
         cl(LP, LIT, PSOC, "Torto arado: trabalho rural e silenciamento")],
        "**Objetivo:** interpretar uma metáfora central de um romance contemporâneo.\n\n**O que facilita:** o título do livro (*Torto arado*) e a frase final do trecho.\n\n**O que dificulta:** \"metaforiza\" exige reconhecer a comparação; A e D se apoiam em elementos reais do trecho (o pai, a terra).\n\n**Dados do INEP:** habilidade H16 de Linguagens; dificuldade mediana (nota equivalente 590).",
        "Leia o trecho e peça que a turma desenhe a cena em dois quadros: o arado do pai na terra e a tentativa de fala da narradora. A comparação visual ajuda a entender a metáfora. Aproveite para apresentar o romance, que trata de trabalhadores rurais na Chapada Diamantina.",
        "*Torto arado* venceu o Prêmio LeYa (2018), o Jabuti e o Oceanos (2020) e foi finalista do International Booker Prize em 2024 na edição em inglês. É um dos romances brasileiros mais lidos da década.",
        recp("torto_arado", "itamar"),
        fontes(25)),
}

salvar(PROVA, F)

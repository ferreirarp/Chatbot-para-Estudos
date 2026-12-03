#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém, 1º dia (caderno 1, azul): questões 26 a 35."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D1_CD1"
LP = "Língua Portuguesa"
EF = "Educação Física"
PC = "Estudo das práticas corporais"
ART = "Artes"
PRA = "Produção e recepção de textos artísticos"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
LIT = "Estudo do texto literário"
FUNC = "Funções da linguagem e comunicação (complemento)"
ASSOC = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2025_PV_impresso_D3_CD1.pdf"
MEMO = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-1-questao-{n}"
HPM = "https://hplusmed.com.br/resolve/enem/2025/belem/questao-{n}/"
HPM_IDX = "https://hplusmed.com.br/resolve/enem/2025/belem/"
PFN_CAT = "https://profinho.com.br/blog/category/resolucao-de-questoes-enem/"
ASSAAD = "https://plataformaassaad.com.br/?p=22809"

novo("hpm_idx", "Aplicação de Belém resolvida: gabarito e lista de questões", HPM_IDX, "comentario")
novo("pfn_cat", "Questões do ENEM resolvidas: Linguagens e Humanas (índice)", PFN_CAT, "comentario")
for n in (26, 32, 33, 34):
    novo(f"memo{n}", f"Questão {n}: resolução passo a passo", MEMO.format(n=n), "comentario")
for n in (27, 30, 32, 34, 35):
    novo(f"hpm{n}", f"Questão {n} resolvida e comentada", HPM.format(n=n), "comentario")
novo("enb31", "Comentário do item \"O lazer é um fenômeno mundial\"", "https://enembulando.com.br/questoes/o-lazer-e-um-fenomeno-mundial-fruto-da", "comentario")
novo("assaad31", "Questão 44 do caderno azul do ENEM PPL 2018 (mesmo texto sobre lazer)", ASSAAD, "comentario")
novo("desporto_fem", "Desporto feminino (inclui a história nos Jogos Olímpicos)", "https://pt.wikipedia.org/wiki/Desporto_feminino", "wikipedia")
novo("esporte_fem_br", "Esporte feminino no Brasil", "https://pt.wikipedia.org/wiki/Esporte_feminino_no_Brasil", "wikipedia")
novo("clube_gravura", "Clube de Gravura de Porto Alegre", "https://pt.wikipedia.org/wiki/Clube_de_Gravura_de_Porto_Alegre", "wikipedia")
novo("scliar", "Carlos Scliar", "https://pt.wikipedia.org/wiki/Carlos_Scliar", "wikipedia")
novo("neutralidade", "Neutralidade da rede", "https://pt.wikipedia.org/wiki/Neutralidade_da_rede", "wikipedia")
novo("economia_atencao", "Economia da atenção (inclui capitalismo de vigilância)", "https://pt.wikipedia.org/wiki/Economia_da_aten%C3%A7%C3%A3o", "wikipedia")
novo("marco_civil", "Marco Civil da Internet", "https://pt.wikipedia.org/wiki/Marco_Civil_da_Internet", "wikipedia")
novo("a_escrava", "A Escrava (conto de Maria Firmina dos Reis)", "https://pt.wikipedia.org/wiki/A_Escrava", "wikipedia")
novo("ursula", "Úrsula (romance de Maria Firmina dos Reis)", "https://pt.wikipedia.org/wiki/%C3%9Arsula_(romance)", "wikipedia")
novo("grafismos", "Grafismos indígenas", "https://pt.wikipedia.org/wiki/Grafismos_ind%C3%ADgenas", "wikipedia")
novo("jenipapo", "Jenipapo", "https://pt.wikipedia.org/wiki/Jenipapo", "wikipedia")
novo("oiampis", "Oiampis (Wajãpi) e a arte kusiwa", "https://pt.wikipedia.org/wiki/Oiampi", "wikipedia")
novo("lazer", "Lazer", "https://pt.wikipedia.org/wiki/Lazer", "wikipedia")
novo("dumazedier", "Joffre Dumazedier (sociologia do lazer)", "https://pt.wikipedia.org/wiki/Joffre_Dumazedier", "wikipedia")
novo("costallat", "Benjamim Costallat", "https://pt.wikipedia.org/wiki/Benjamim_Costallat", "wikipedia")
novo("branca_neve", "Branca de Neve (conto de fadas)", "https://pt.wikipedia.org/wiki/Branca_de_Neve", "wikipedia")
novo("sentenca", "Sentença", "https://pt.wikipedia.org/wiki/Senten%C3%A7a", "wikipedia")
novo("genero_textual", "Gênero textual", "https://pt.wikipedia.org/wiki/G%C3%AAnero_textual", "wikipedia")
novo("luiz_gama", "Luiz Gama (filho de Luísa Mahin, figura que inspira o romance)", "https://pt.wikipedia.org/wiki/Luiz_Gama", "wikipedia")
novo("sambas2024", "Sambas de enredo do Carnaval do Rio de 2024 (Portela e Um defeito de cor)", "https://pt.wikipedia.org/wiki/Sambas_de_Enredo_Rio_Carnaval_2024", "wikipedia")

F = {
    "26": mc(
        "O texto, do site ge, mostra que a participação de mulheres nos Jogos Olímpicos cresceu ao longo de cem anos, até chegar a **50% em Paris 2024**. A tabela ilustra: 4,3% em 1924, 23% em 1984, 44% em 2012, 50% em 2024. O texto acrescenta que a mudança também ocorreu **fora das arenas**: aumentou a presença de mulheres no Conselho Executivo do Comitê Olímpico Internacional e, desde 2022, metade dos cargos das comissões do Comitê é ocupada por mulheres.\n\nA pergunta: o aumento tem sido possível em razão de quê?",
        "O texto liga o avanço aos **movimentos feministas** e mostra que ele aconteceu em **várias frentes**: nas competições (vagas para atletas) e na gestão do esporte (conselhos e comissões do COI). Ou seja, houve uma **busca pela igualdade de gênero em diferentes instâncias do esporte olímpico**. Resposta **A**.",
        {"B": "O aumento não foi acelerado: levou cem anos. E ele é o **resultado** a ser explicado, não a causa.",
         "C": "O texto não atribui a mudança à importância dos megaeventos; atribui aos movimentos feministas e às mudanças na gestão.",
         "D": "Os comitês nacionais não são citados; o texto fala do Comitê Olímpico **Internacional**.",
         "E": "A troca de países-sede não aparece no texto como explicação."},
        "Cuidado para não escolher **o próprio fato** como explicação dele (\"cresceu porque cresceu\"). Procure no texto **o que tornou** a mudança possível.",
        [rec("memo26", "correta", "Memorize Vestibular"), rec("desporto_fem", "enunciado"), rec("esporte_fem_br", "dica")],
        [cl(EF, PC, "o esporte", "Igualdade de gênero nos Jogos Olímpicos (atletas e gestão do COI)"),
         cl(EF, PC, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Legado dos movimentos feministas no esporte")],
        "**Objetivo:** relacionar dados sobre participação feminina no esporte às mudanças sociais que os explicam.\n\n**O que facilita:** o texto diz explicitamente que as mudanças aconteceram \"também fora das arenas\".\n\n**O que dificulta:** quase nada; B confunde efeito e causa.\n\n**Dados do INEP:** habilidade H9; nível \"facílima\".\n\n**Atenção ao banco:** as alternativas A, B e C foram extraídas com o fim de uma no começo da seguinte; o sentido foi conferido no caderno oficial.",
        "Peça que os alunos transformem a tabela em gráfico de linhas e localizem marcos históricos (entrada do futebol feminino em 1996, do boxe feminino em 2012). Discuta onde a igualdade ainda não chegou (técnicas, árbitras, dirigentes, salários).",
        "Paris 2024 foi a primeira edição com o mesmo número de vagas para atletas homens e mulheres. No Brasil, um decreto-lei de 1941 chegou a restringir a prática de alguns esportes por mulheres.",
        recp("desporto_fem", "esporte_fem_br"),
        (MEMO.format(n=26), PFN_CAT, INEP)),
    "27": mc(
        "O texto, da crítica de arte Aracy Amaral, compara dois usos da **gravura**:\n- no **México**, depois da Revolução Mexicana, gravuras ilustravam panfletos para **mobilizar** trabalhadores e eram distribuídas pela cidade e pelo campo;\n- no **Brasil**, os Clubes de Gravura também retratavam o trabalhador e suas lutas, mas, sem uma \"revolução em marcha\", as obras **circulavam só entre os sócios** dos clubes.\n\nA pergunta: em relação à produção mexicana, como se caracteriza a dos Clubes de Gravura brasileiros?",
        "Os **temas** são parecidos (trabalhador do campo e da cidade, suas lutas). Mas a **função social** é diferente: no México, a gravura circulava amplamente e servia à mobilização política; no Brasil, ficava restrita a um grupo de associados. A produção brasileira **se assemelha na temática, mas se distancia na função social**. Resposta **A**.",
        {"B": "O texto não diz que a gravura brasileira opunha campo e cidade; ela representava os dois.",
         "C": "Mobilizar trabalhadores era a função da gravura **mexicana**. A brasileira se limitava a representar.",
         "D": "O texto não fala em popularidade; ao contrário, a circulação era restrita.",
         "E": "A circulação limitada aos sócios tornava o acesso **menos** amplo, não mais."},
        "Em questões de comparação, separe **o que é igual** e **o que é diferente**. Aqui: tema igual, circulação e função diferentes.",
        [rec("hpm27", "correta", "Hplusmed"), rec("clube_gravura", "enunciado"), rec("scliar", "dica")],
        [cl(ART, PRA, "Artes Visuais", "Gravura social: Clubes de Gravura no Brasil e gravura mexicana"),
         cl(ART, PRA, "Conteúdos estruturantes das linguagens artísticas", "Função social da obra múltipla (gravura) e circulação")],
        "**Objetivo:** comparar produções artísticas quanto ao tema e à função social.\n\n**O que facilita:** o texto aponta as diferenças com expressões claras (\"limitavam-se\", \"apenas entre os associados\").\n\n**O que dificulta:** C atribui ao Brasil a função do México; é preciso atenção a quem faz o quê.\n\n**Dados do INEP:** habilidade H12; nível mediano.",
        "Mostre gravuras do Clube de Gravura de Porto Alegre e do Taller de Gráfica Popular mexicano. Peça que os alunos comparem temas e discutam: uma imagem só mobiliza se circula?",
        "A gravura é uma \"obra múltipla\": permite várias cópias e, por isso, foi usada historicamente para espalhar ideias. Hoje, cartazes digitais e lambe-lambes cumprem papel parecido.",
        recp("clube_gravura", "scliar"),
        (HPM.format(n=27), HPM_IDX, INEP)),
    "28": mc(
        "O texto, do site Outras Palavras, diz que, no começo da internet, havia um \"porre de otimismo\" com a liberdade de expressão. Agora vem a \"ressaca\": **monopólios** de empresas de tecnologia, bolhas de informação, possível fim da neutralidade da rede, venda de dados e fake news. A internet, para a maioria das pessoas, virou as **plataformas e dispositivos dessas empresas**, e a propaganda, com algoritmos eficientes, virou \"modificação de comportamento\".\n\nA pergunta: ao refletir sobre a liberdade na internet, o que o texto destaca?",
        "O alvo principal do texto é o **poder das grandes empresas**: elas concentram a internet em suas plataformas, controlam dados e usam algoritmos para mudar o comportamento das pessoas. A liberdade prometida foi substituída pelo **controle exercido pelas grandes corporações**. Resposta **E**.",
        {"A": "O texto cita a eficiência dos algoritmos, mas como **problema** (manipulação), não como o destaque positivo da reflexão.",
         "B": "A TV a cabo é uma comparação: a internet poderia virar algo pago e fechado como ela. O texto não fala do interesse pela televisão.",
         "C": "As fake news são um dos sintomas citados, mas o texto não diz que é impossível lidar com elas.",
         "D": "O texto mostra que a gratuidade levou ao modelo de publicidade e coleta de dados; não defende garanti-la."},
        "Quando o texto lista vários problemas, procure **o que eles têm em comum**. Aqui, todos apontam para as grandes empresas.",
        [rec("economia_atencao", "correta"), rec("neutralidade", "B"), rec("marco_civil", "dica"), rec("pfn_cat", "analise", "Profinho")],
        [cl(LP, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Concentração de poder das plataformas e liberdade na internet"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Crítica ao modelo de negócios baseado em dados e publicidade")],
        "**Objetivo:** identificar a tese de um texto opinativo sobre a internet.\n\n**O que facilita:** palavras como \"monopólios\" e \"cerceamento por empresas privadas\" se repetem.\n\n**O que dificulta:** cada distrator pega um detalhe do texto (algoritmos, TV, fake news, gratuidade).\n\n**Dados do INEP:** habilidade H30; nível fácil. Não foram encontradas resoluções comentadas desta questão; um índice do Profinho a descreve como \"liberdade na internet e poder das grandes corporações\". A resolução acima é própria.",
        "Peça que os alunos listem os aplicativos que mais usam e descubram a que empresa cada um pertence. Discuta o que significa poucas empresas controlarem tantos serviços e que dados elas coletam.",
        "A regulação das plataformas digitais está em debate no Brasil e no mundo. O Marco Civil da Internet (2014) garante a neutralidade da rede no país.",
        recp("economia_atencao", "neutralidade", "marco_civil"),
        (PFN_CAT, HPM_IDX, INEP)),
    "29": mc(
        "O trecho é do conto **A escrava**, de Maria Firmina dos Reis, publicado em 1887. A narradora, uma mulher branca, recebe em casa **dois escravizados fugitivos**. Ela sabe que está desobedecendo à lei, mas diz que essa lei \"garante ao forte o direito abusivo de oprimir o fraco\" e que a humanidade lhe impõe o \"santo dever\" de ajudar.\n\nA pergunta: em que o ponto de vista da narradora inova em relação à tradição do romance romântico?",
        "Boa parte do romance romântico brasileiro evitava a **escravidão** como tema central, ou a tratava de forma idealizada. Aqui, a narradora encara o assunto de frente: chama a lei de injusta, toma o partido dos escravizados e age contra o sistema. Ela **aborda um tema deliberadamente silenciado**. Resposta **B**.\n\nMaria Firmina dos Reis é considerada a autora do primeiro romance escrito por uma mulher no Brasil, Úrsula (1859), também com crítica à escravidão.",
        {"A": "O trecho não fala de nacionalismo nem de exaltação da pátria.",
         "C": "A narradora não questiona a vulnerabilidade dos fugitivos; ela a **reconhece** e por isso os ajuda.",
         "D": "Ela reconhece o risco de desobedecer, mas **desobedece**: a inovação está em criticar a lei, não em reconhecer sua força.",
         "E": "O sofrimento diante da morte aparece em relação aos escravizados, mas não é o que torna o ponto de vista inovador."},
        "Quando a pergunta fala em **inovação**, pense no que os textos da época **não** costumavam fazer.",
        [rec("a_escrava", "correta"), rec("ursula", "dica"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Maria Firmina dos Reis: escravidão como tema na prosa romântica"),
         cl(LP, LIT, "produção literária e processo social", "Literatura abolicionista e ponto de vista da narradora")],
        "**Objetivo:** reconhecer a ruptura de uma obra em relação à tradição literária de seu tempo.\n\n**O que facilita:** a crítica à lei escravista é explícita.\n\n**O que dificulta:** exige saber que o Romantismo brasileiro silenciou ou idealizou a escravidão; D atrai quem lê \"gravidade do meu ato\" literalmente.\n\n**Dados do INEP:** habilidade H15; nível \"dificílima\". Não foram encontradas resoluções comentadas desta questão; o gabarito B aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Compare o trecho com uma passagem de romance romântico conhecido (como Iracema ou A Moreninha) e pergunte: onde estão os escravizados nessas histórias? Depois apresente Maria Firmina dos Reis e discuta por que ela ficou esquecida por tanto tempo.",
        "A obra de Maria Firmina dos Reis foi redescoberta nas últimas décadas e passou a aparecer em listas de leitura de vestibulares e em novas edições.",
        recp("a_escrava", "ursula"),
        (HPM_IDX, INEP)),
    "30": mc(
        "O texto explica que, na língua tiriyó, **imenu** quer dizer \"desenho\", \"pintura\" e também tem relação com o **jenipapo**, planta usada para fazer tinta. Imenu são os desenhos geométricos aplicados na pele, no papel e em objetos. Os Kaxuyana chamam a mesma coisa de imenuru. E muitos padrões tiriyó aparecem também entre os Kaxuyana, Wayana, Aparai, Wajãpi e outros povos do norte da Amazônia.\n\nA pergunta: o que essas recorrências nas criações gráficas revelam?",
        "Se os mesmos padrões aparecem entre vários povos vizinhos, é porque eles **trocam e compartilham** formas visuais ao longo do tempo. A cultura não é fechada: circula, se transforma e é reapropriada. As recorrências revelam a **dinâmica cultural no intercâmbio de padrões visuais**. Resposta **A**.",
        {"B": "O texto não fala de competição entre os povos na produção de arte.",
         "C": "Os padrões citados são **geométricos**, não figurativos.",
         "D": "Não há menção a dominação de um grupo sobre outro.",
         "E": "O texto não liga o repertório gráfico a prestígio; mostra semelhanças entre povos."},
        "Desconfie de alternativas que trazem ideias de **disputa, poder ou prestígio** quando o texto só descreve semelhanças.",
        [rec("hpm30", "correta", "Hplusmed"), rec("grafismos", "enunciado"), rec("jenipapo", "dica"), rec("oiampis", "analise")],
        [cl(ART, PRA, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Grafismo tiriyó e kaxuyana: padrões compartilhados entre povos do norte amazônico"),
         cl(ART, PRA, "Artes Visuais", "Arte gráfica indígena com tinta de jenipapo")],
        "**Objetivo:** interpretar a circulação de padrões visuais entre povos indígenas como dinâmica cultural.\n\n**O que facilita:** o texto lista os povos que compartilham os padrões.\n\n**O que dificulta:** B, D e E usam ideias de competição e poder que podem parecer \"sociológicas\", mas não estão no texto.\n\n**Dados do INEP:** habilidade H14; nível mediano.",
        "Mostre imagens de grafismos de diferentes povos (como a arte kusiwa dos Wajãpi, reconhecida pela Unesco) e peça que os alunos identifiquem semelhanças. Discuta a diferença entre trocar referências culturais e se apropriar delas sem reconhecimento.",
        "A arte kusiwa, dos Wajãpi do Amapá, foi reconhecida pela Unesco como patrimônio imaterial. A questão foi aplicada no Pará, região dos povos citados.",
        recp("grafismos", "jenipapo", "oiampis"),
        (HPM.format(n=30), HPM_IDX, INEP)),
    "31": mc(
        "O texto, de uma proposta curricular de Minas Gerais, diz que o **lazer** é fruto da modernidade e da separação entre tempo de trabalho e tempo de não trabalho. Cita efeitos da industrialização e da globalização (mídia veloz, novas tecnologias, individualismo, competitividade) e conclui: o lazer é um **conjunto de elementos culturais** que podem ser vivenciados **no tempo livre**, de forma **prática ou contemplativa**.\n\nA pergunta: como o texto reconhece o lazer?",
        "A definição está no fim: o lazer é vivido no **tempo livre**, de forma **prática** (como esporte, dança, jogo) ou **contemplativa** (como ler, ver um filme, ouvir música). A alternativa que traduz isso é a D: atividade **esportiva ou intelectual**, **escolhida** pelas pessoas no tempo livre. Resposta **D**.",
        {"A": "O individualismo aparece como efeito da globalização, não como algo que o lazer favorece.",
         "B": "O lazer não serve para \"aumentar a produtividade\"; ele pertence ao tempo de **não trabalho**.",
         "C": "A competitividade também aparece como característica da sociedade atual, não como objetivo do lazer.",
         "E": "O texto fala dos efeitos da industrialização e da globalização, mas não define o lazer como \"tensão\" entre sociedade industrial e sociedade da informação."},
        "Termos negativos do contexto (individualismo, competitividade) não são características do conceito definido. Separe o **cenário** da **definição**.",
        [rec("lazer", "correta"), rec("dumazedier", "dica"), rec("enb31", "analise", "Enembulando"), rec("assaad31", "E", "Plataforma Assaad")],
        [cl(EF, PC, "possibilidades de vivência crítica e emancipada do lazer", "Lazer como vivência cultural prática ou contemplativa no tempo livre"),
         cl("Sociologia", "Sociologia: conceitos e temas (complemento)", "Trabalho e sociedade", "Tempo de trabalho e tempo de não trabalho")],
        "**Objetivo:** compreender o conceito de lazer apresentado num texto curricular.\n\n**O que facilita:** a definição aparece na última frase.\n\n**O que dificulta:** A, C e E reaproveitam palavras do contexto (individualismo, competitividade, sociedade industrial) e parecem bem construídas.\n\n**Dados do INEP:** habilidade H11; nível difícil.\n\n**Observação sobre o item:** o mesmo texto foi usado no ENEM PPL 2018 (questão 44, caderno azul); segundo a Plataforma Assaad, ali a alternativa correta, com redação parecida (atividades esportivas, artísticas ou culturais escolhidas pelos indivíduos), era a letra E. Na aplicação de Belém, as alternativas foram reescritas e o gabarito oficial é **D**. Não foram encontradas resoluções desta aplicação.",
        "Peça que os alunos registrem por uma semana como usam o tempo livre e classifiquem as atividades em práticas e contemplativas. Discuta quem tem e quem não tem tempo livre e por quê.",
        "O lazer é um direito social previsto no artigo 6º da Constituição. O debate sobre a escala de trabalho 6x1 trouxe de volta a discussão sobre tempo livre no Brasil.",
        recp("lazer", "dumazedier"),
        ("https://enembulando.com.br/questoes/o-lazer-e-um-fenomeno-mundial-fruto-da", ASSAAD, PFN_CAT, INEP)),
    "32": mc(
        "O trecho é de uma crônica de Benjamim Costallat, de 1924 (Mistérios do Rio). O cronista diz que sempre lhe falaram do perigo da Favela: valentes e malandros. Mas o maior perigo que encontrou foi o de **cair do morro**. Ele descreve a pobreza (casebres frágeis, falta de higiene, mulheres fracas, crianças malnutridas) e conclui que aquela gente \"que não tem nada\" dá uma **lição de alegria**: cria porcos, bebe cachaça, toca cavaquinho e canta.\n\nA pergunta: como a visão preconceituosa da época sobre a favela aparece nesse trecho?",
        "O cronista **desmonta** o estereótipo do perigo (o único risco é escorregar), mas não esconde a **miséria**. Ao mesmo tempo, mostra **alegria** e vitalidade nos moradores. A favela aparece com duas faces: mazelas e alegrias. A visão estigmatizada é **relativizada por uma compreensão ambivalente**. Resposta **D**.",
        {"A": "O texto cita os \"valentes e malandros\" só para dizer que não encontrou esse perigo. Não reforça o estigma.",
         "B": "Há alegria, mas também descrição dura da pobreza; não é uma visão só romântica e festiva.",
         "C": "O risco de queda é uma **ironia** contra o medo dos valentes, não uma redefinição séria do perigo do morro.",
         "E": "A pobreza é descrita, mas o texto termina com a alegria dos moradores; não é só denúncia."},
        "Palavras como **ambivalente** e **relativizada** costumam acertar quando o texto mostra **dois lados** de algo.",
        [rec("hpm32", "correta", "Hplusmed"), rec("memo32", "analise", "Memorize Vestibular"), rec("costallat", "enunciado")],
        [cl(LP, LIT, "produção literária e processo social", "Crônica de 1924 sobre a favela: estigma relativizado"),
         cl(LP, ARG, "aspectos da dimensão espaçotemporal em que se produz o texto", "Rio de Janeiro da Primeira República")],
        "**Objetivo:** analisar como um texto de época lida com uma visão social dominante.\n\n**O que facilita:** a ironia do \"perigo de despencar\" é perceptível.\n\n**O que dificulta:** B e E pegam metades verdadeiras do texto (alegria; miséria); só D junta as duas.\n\n**Dados do INEP:** habilidade H17; nível difícil.",
        "Compare o trecho com reportagens atuais sobre favelas e com textos produzidos por moradores (coletivos de comunicação comunitária). Discuta quem fala sobre a favela e com que olhar.",
        "Benjamim Costallat escrevia para o Jornal do Brasil. O debate sobre estigmas ligados às favelas continua atual, inclusive na forma como a mídia nomeia esses territórios (favela, comunidade).",
        recp("costallat", "hpm32"),
        (HPM.format(n=32), MEMO.format(n=32), INEP)),
    "33": mc(
        "O texto é de Carlos Drummond de Andrade (Contos plausíveis). Lavínia quer que o espelho diga que ela é **a mais bela mulher do Brasil**. O primeiro espelho fica calado; o segundo faz sons sem sentido; o terceiro fala, mas não diz coisa com coisa; o quarto diz \"Vou pensar\" e não conclui. O quinto, antes que ela pergunte, pergunta a ela: \"Mulher, haverá no Brasil **espelho mais belo do que eu**?\".\n\nA pergunta: que recurso constrói o sentido do texto e marca sua progressão?",
        "Uma mulher vaidosa perguntando ao espelho quem é a mais bela: é a cena da madrasta de **Branca de Neve**. O texto todo se organiza em diálogo com esse conto: cada espelho é uma variação que frustra a expectativa, até o último, que **inverte** a pergunta famosa. O sentido depende de o leitor reconhecer a história infantil. Resposta **D**: **intertextualidade com uma história infantil**.",
        {"A": "O texto é curto e simples, mas isso não constrói seu sentido; a graça vem do diálogo com o conto de fadas.",
         "B": "A inversão aparece no final (o espelho pergunta), mas ela só faz sentido por causa da referência a Branca de Neve. É um efeito dentro da intertextualidade.",
         "C": "A vaidade de Lavínia é o tema, não o recurso que organiza o texto.",
         "E": "Há narrador em terceira pessoa, mas isso é comum a muitos textos e não explica o sentido nem a progressão."},
        "Quando um texto curto parece estranho ou engraçado, pergunte: **ele está imitando ou retomando outra história?**",
        [rec("branca_neve", "correta"), rec("memo33", "analise", "Memorize Vestibular"), rec("hpm_idx", "B", "Hplusmed")],
        [cl(LP, FUNC, "Intertextualidade", "Conto de Drummond que retoma o espelho de Branca de Neve"),
         cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", "uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos textos ou à construção da micro estrutura do texto", "Progressão por sequência de espelhos (primeiro, segundo... quinto)")],
        "**Objetivo:** reconhecer a intertextualidade como recurso de construção de sentido.\n\n**O que facilita:** a pergunta ao espelho é muito conhecida.\n\n**O que dificulta:** B descreve corretamente o desfecho (inversão), e muitos alunos a escolhem; é preciso perceber que a inversão é um efeito da intertextualidade.\n\n**Dados do INEP:** habilidade H18; nível difícil.",
        "Leia o texto sem dizer o autor e pergunte que história ele lembra. Depois peça que os alunos escrevam um \"conto plausível\" retomando outro conto de fadas (Chapeuzinho, Cinderela) com uma reviravolta final.",
        "Paródias de contos de fadas são comuns em memes, séries e filmes; reconhecer a referência é o que faz a piada funcionar.",
        recp("branca_neve", "memo33"),
        (MEMO.format(n=33), HPM_IDX, INEP)),
    "34": mc(
        "O texto tem cabeçalho do **Tribunal de Justiça da Bahia** (Vara Criminal de Senhor do Bonfim), mas é escrito em **versos rimados**. Ele trata de uma sanfona apreendida, \"gelada no banheiro da prisão\", disputada por duas pessoas. O juiz decide que Nilvado fica com ela como \"fiel depositário\", porque o opositor não provou o contrário, manda o delegado entregá-la e termina com \"Cumpra-se\", data e assinatura do juiz.\n\nA pergunta: que gênero o texto subverte ao apresentá-lo em forma de poema?",
        "Cabeçalho do tribunal, decisão sobre uma disputa (\"o direito é seu\"), justificativa (o outro lado não provou), ordem a uma autoridade, \"cumpra-se\", data e assinatura do juiz: são as marcas de uma **sentença judicial**. A novidade é que ela foi escrita como poema de cordel. Resposta **B**.",
        {"A": "O juiz não conta uma experiência própria; ele decide uma disputa entre outras pessoas.",
         "C": "Ninguém pede doação; o texto decide quem fica com a sanfona.",
         "D": "Ninguém é preso; a ordem é para **entregar** um objeto.",
         "E": "A entrega é uma consequência da decisão. O texto é a decisão em si, com fundamento e \"cumpra-se\"."},
        "Para reconhecer um gênero, procure as **marcas fixas** dele: quem assina, que fórmulas aparecem (\"Cumpra-se\"), qual é a finalidade.",
        [rec("hpm34", "correta", "Hplusmed"), rec("memo34", "analise", "Memorize Vestibular"), rec("sentenca", "dica"), rec("genero_textual", "A")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Sentença judicial em forma de poema (intergenericidade)"),
         cl(LP, FUNC, "Intertextualidade", "Subversão de gênero: texto jurídico em versos")],
        "**Objetivo:** identificar um gênero pela função e pelas marcas, mesmo quando a forma é outra.\n\n**O que facilita:** o cabeçalho do tribunal e o \"Cumpra-se\".\n\n**O que dificulta:** E e D usam elementos reais (entrega, prisão), mas não descrevem o gênero.\n\n**Dados do INEP:** habilidade H4; nível mediano.",
        "Mostre a estrutura de uma sentença (relatório, fundamentação, dispositivo) e peça que os alunos localizem cada parte no poema. Depois proponha reescrever um aviso da escola em forma de cordel.",
        "Decisões judiciais em versos aparecem de tempos em tempos no noticiário. O movimento pela linguagem simples no Judiciário busca tornar as decisões mais compreensíveis para o cidadão.",
        recp("sentenca", "hpm34"),
        (HPM.format(n=34), MEMO.format(n=34), INEP)),
    "35": mc(
        "O trecho é do romance **Um defeito de cor**, de Ana Maria Gonçalves. A narradora, uma mulher escravizada que trabalha na cozinha, conta um sábado em que o senhor recebeu visitas importantes. A sinhá Ana Felipa supervisionava tudo; o que não ficava bom ela jogava no lixo e **estragava com água para que os escravizados não pudessem comer**, dizendo que \"preto não tinha paladar\". Dois escravizados ganharam fardas novas e foram treinados para servir à mesa.\n\nA pergunta: em que se refletem as tensões do contexto narrativo?",
        "A cena mostra a **crueldade cotidiana** da escravidão: a sinhá prefere destruir a comida a deixá-la para os escravizados, humilha-os com um comentário racista e os trata como instrumentos a serem treinados. As tensões aparecem na **maneira como as pessoas escravizadas são tratadas**. Resposta **A**.",
        {"B": "As relações não são **questionadas** pelos personagens no trecho; elas são mostradas em sua violência.",
         "C": "A diferença de comida aparece, mas como **imposição** da sinhá, não como hábito alimentar do período.",
         "D": "As regras de servir à mesa aparecem, mas são um detalhe; a tensão está no tratamento dado aos escravizados.",
         "E": "A organização da casa não é o centro; o centro é a desumanização."},
        "Em romances sobre escravidão, observe **como os personagens com poder tratam os outros**: as tensões costumam estar aí.",
        [rec("hpm35", "correta", "Hplusmed"), rec("luiz_gama", "dica"), rec("sambas2024", "analise")],
        [cl(LP, LIT, "produção literária e processo social", "Um defeito de cor: violência cotidiana da escravidão"),
         cl("História", "Diversidade cultural, conflitos e vida em sociedade", "História cultural dos povos africanos", "Escravidão doméstica no Brasil do século XIX")],
        "**Objetivo:** relacionar um trecho de romance contemporâneo à representação das relações escravistas.\n\n**O que facilita:** a crueldade da sinhá é explícita.\n\n**O que dificulta:** quase nada; os distratores pegam detalhes secundários da cena.\n\n**Dados do INEP:** habilidade H15; nível \"facílima\".",
        "Leia o trecho e peça que os alunos identifiquem cada ato de humilhação. Depois apresente o romance (narrado por uma africana escravizada) e discuta por que a literatura contemporânea tem recontado a história do ponto de vista de quem foi escravizado.",
        "Um defeito de cor foi tema do enredo da Portela no Carnaval do Rio de 2024, o que levou o livro a esgotar nas livrarias.",
        recp("hpm35", "luiz_gama", "sambas2024"),
        (HPM.format(n=35), HPM_IDX, INEP)),
}

salvar(PROVA, F)

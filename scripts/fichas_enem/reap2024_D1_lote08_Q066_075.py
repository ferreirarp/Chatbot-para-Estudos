#!/usr/bin/env python3
"""ENEM 2024, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 66 a 75.

Resolvidas por dois caminhos e depois conferidas com a resolução da Memorize Vestibular."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_reaplicacao_D1_CD1"
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
CFIL = "Filosofia: períodos e temas (complemento)"
CSOC = "Sociologia: conceitos e temas (complemento)"
CGEO = "Geografia: conceitos e população (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
SEMRES = "\n\n**Fontes:** resolução conferida com a da Memorize Vestibular: gabarito e análise das alternativas coincidem com esta ficha."

novo("brexit", "Saída do Reino Unido da União Europeia", "https://pt.wikipedia.org/wiki/Sa%C3%ADda_do_Reino_Unido_da_Uni%C3%A3o_Europeia", "wikipedia")
novo("brexit_ref", "Referendo sobre a permanência do Reino Unido na União Europeia em 2016", "https://pt.wikipedia.org/wiki/Referendo_sobre_a_perman%C3%AAncia_do_Reino_Unido_na_Uni%C3%A3o_Europeia_em_2016", "wikipedia")
novo("mare_bdf", "Museu da Maré resgata memória da favela há quase 12 anos (Brasil de Fato)", "https://www.brasildefato.com.br/2020/02/01/museu-da-mare-resgata-memoria-da-favela-ha-quase-12-anos-no-rio-de-janeiro/", "artigo")
novo("mare_wikifavelas", "Maré Museum (Wikifavelas)", "https://wikifavelas.com.br/index.php/Maré_Museum", "artigo")
novo("inducao", "Problema da indução", "https://pt.wikipedia.org/wiki/Problema_da_indu%C3%A7%C3%A3o", "wikipedia")
novo("falseabilidade", "Falseabilidade", "https://pt.wikipedia.org/wiki/Falseabilidade", "wikipedia")
novo("fundo_pasto", "Você sabe o que são as comunidades de Fundo e Fecho de Pasto? (Brasil de Fato)", "https://www.brasildefato.com.br/2022/03/23/voce-sabe-o-que-sao-as-comunidades-de-fundo-e-fecho-de-pasto/", "artigo")
novo("democracia_ateniense", "Democracia ateniense", "https://pt.wikipedia.org/wiki/Democracia_ateniense", "wikipedia")
novo("metecos", "Metecos", "https://pt.wikipedia.org/wiki/Metecos", "wikipedia")
novo("dragao_mar", "Dragão do Mar (Francisco José do Nascimento)", "https://pt.wikipedia.org/wiki/Francisco_Jos%C3%A9_do_Nascimento", "wikipedia")
novo("ninar", "História pra Ninar Gente Grande (samba-enredo da Mangueira)", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_pra_Ninar_Gente_Grande", "wikipedia")
novo("desemprego", "Desemprego", "https://pt.wikipedia.org/wiki/Desemprego", "wikipedia")
novo("primeiros_europeus", "Quem foram os primeiros europeus? (National Geographic Brasil)", "https://www.nationalgeographicbrasil.com/historia/2019/08/quem-foram-os-primeiros-europeus", "artigo")
novo("italia_fascista", "Itália Fascista", "https://pt.wikipedia.org/wiki/It%C3%A1lia_Fascista", "wikipedia")
novo("totalitarismo", "Totalitarismo", "https://pt.wikipedia.org/wiki/Estado_totalit%C3%A1rio", "wikipedia")
novo("sealand", "Principado de Sealand", "https://pt.wikipedia.org/wiki/Principado_de_Sealand", "wikipedia")
novo("micronacao", "Micronação", "https://pt.wikipedia.org/wiki/Microna%C3%A7%C3%A3o", "wikipedia")

F = {
    "66": mc(
        "Notícia da DW (2021) sobre o **Brexit**: a imigração foi tema central da campanha do referendo de 2016, em que o Reino Unido decidiu sair da União Europeia. O governo de Boris Johnson anunciou que vai **reduzir drasticamente** o número de imigrantes. Setores que **dependem de mão de obra estrangeira** reagiram: poderá **faltar pessoal** em clínicas, restaurantes, bares e lavouras, prejudicando a economia.\n\nA pergunta: o temor diante dessa política mostra que o país depende de quê?",
        "O medo dos empresários é a **falta de trabalhadores**. Isso mostra que a economia britânica depende de que trabalhadores estrangeiros possam **entrar e circular** livremente, algo que a União Europeia garantia. Resposta **A**: circulação da força de trabalho.",
        {"B": "Quem reclama são os setores empregadores, mas a dependência apontada é de trabalhadores, não de imposições de sindicatos patronais.",
         "C": "Tecnologia digital não é mencionada.",
         "D": "O texto não fala de bolsa nem de mercado financeiro.",
         "E": "Assistência pública não aparece; o problema é a mão de obra nos serviços e na agricultura."},
        "Siga **quem reclama e de quê**: setores que dizem que vai \"faltar pessoal\" revelam dependência de trabalhadores migrantes.",
        [rec("brexit", "enunciado"), rec("brexit_ref", "dica")],
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Brexit e o fim da livre circulação de trabalhadores europeus"),
         cl(GEO, CGEO, "População e demografia", "Migração internacional de trabalhadores e economia britânica")],
        "**Objetivo:** relacionar política migratória e dependência econômica da mão de obra estrangeira.\n\n**O que facilita:** o texto diz que \"poderá faltar pessoal\".\n\n**O que dificulta:** a expressão \"circulação da força de trabalho\" é abstrata.\n\n**Dados do INEP:** habilidade H8; fácil (nota 532)." + SEMRES,
        "Mostre dados sobre trabalhadores estrangeiros em setores britânicos (saúde, agricultura) e compare com o Brasil: que setores aqui empregam migrantes? Discuta a livre circulação de pessoas na UE e no Mercosul.",
        "Depois do Brexit, o Reino Unido enfrentou falta de trabalhadores em setores como transporte de cargas e agricultura e criou vistos temporários para atrair mão de obra.",
        recp("brexit", "brexit_ref"),
        ("https://pt.wikipedia.org/wiki/Sa%C3%ADda_do_Reino_Unido_da_Uni%C3%A3o_Europeia",)),
    "67": mc(
        "Texto sobre o **Museu da Maré**, na Zona Norte do Rio de Janeiro. Sua exposição permanente, *12 tempos*, conta a construção da Favela da Maré (o tempo da água, da migração, da casa, da resistência, do trabalho, do cotidiano). Expõe **objetos doados por antigos moradores**, fotografias e a reprodução, em tamanho real, de uma **casa de palafita**, como as que abrigaram centenas de famílias no início da ocupação, nos anos 1940.\n\nA pergunta: a concepção desse museu reúne elementos patrimoniais e o quê?",
        "O museu guarda a **memória dos próprios moradores** de uma favela, grupo cuja história costuma ficar fora dos museus tradicionais. Ao contar o passado a partir deles, valoriza **outras histórias**, diferentes da história oficial. Resposta **E**: valorização da diversidade histórica.",
        {"A": "Jornalismo policial é o modo estereotipado como a favela costuma aparecer na mídia; o museu faz o contrário.",
         "B": "O museu reproduz uma palafita, mas seu objetivo não é conservar um prédio antigo.",
         "C": "Não se trata de manter uma opinião pública, e sim de registrar memórias.",
         "D": "O museu é histórico e comunitário; não define uma identidade artística."},
        "Museus comunitários = memória de grupos que **não aparecem na história oficial**. Pense em diversidade e em quem conta a história.",
        [rec("mare_bdf", "enunciado"), rec("mare_wikifavelas", "correta")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Museu da Maré: memória e patrimônio de uma favela carioca"),
         cl(HIS, CHIS, "Historiografia e fontes históricas", "Objetos de moradores como fonte histórica")],
        "**Objetivo:** reconhecer a função de um museu comunitário na valorização de memórias diversas.\n\n**O que facilita:** as alternativas erradas fogem claramente do texto.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H3; classificada como \"para não zerar\" (nota 417)." + SEMRES,
        "Proponha um \"museu da turma\": cada aluno traz um objeto (ou foto) que conte a história da família ou do bairro e escreve a legenda. Discuta quem costuma ter a história contada nos museus.",
        "O Museu da Maré, aberto em 2006, é uma das principais experiências de museologia social no Brasil e inspirou outros museus comunitários em favelas.",
        recp("mare_bdf", "mare_wikifavelas"),
        ("https://www.brasildefato.com.br/2020/02/01/museu-da-mare-resgata-memoria-da-favela-ha-quase-12-anos-no-rio-de-janeiro/",)),
    "68": mc(
        "Esquema de raciocínio (do livro *Ciência: conceitos-chave em filosofia*):\n\n- Observações: o cisne n. 1 é branco; o cisne n. 2 é branco; ...; o cisne n. 534 é branco; ...\n- Conclusão: **todos os cisnes são brancos**.\n\nA pergunta: o que essa sequência de proposições indica?",
        "O raciocínio parte de **vários casos particulares observados** e chega a uma **regra geral**. Isso é o **método indutivo**. (A filosofia discute os limites desse método: por mais cisnes brancos que se observem, basta um cisne negro para derrubar a conclusão, exemplo usado por Karl Popper.) Resposta **C**.",
        {"A": "A conclusão vem de observações registradas, não de intuição pessoal.",
         "B": "Não há negação: as observações confirmam umas às outras.",
         "D": "Não se trata de convencer alguém com recursos retóricos; é um esquema lógico.",
         "E": "Não há criação artística; há generalização a partir de dados."},
        "**Indução**: do particular para o geral. **Dedução**: do geral para o particular (\"todo homem é mortal; Sócrates é homem; logo...\").",
        [rec("inducao", "correta"), rec("falseabilidade", "dica")],
        [cl(FIL, CFIL, "Filosofia da ciência", "Método indutivo e o exemplo dos cisnes brancos"),
         cl(FIL, CFIL, "Lógica e argumentação", "Generalização a partir de casos particulares")],
        "**Objetivo:** reconhecer o raciocínio indutivo.\n\n**O que facilita:** o esquema é o exemplo clássico.\n\n**O que dificulta:** é preciso conhecer o termo \"indutivo\".\n\n**Dados do INEP:** habilidade H1; dificuldade mediana (nota 626)." + SEMRES,
        "Mostre a foto de um cisne negro (espécie australiana) e discuta: a conclusão \"todos os cisnes são brancos\" era falsa o tempo todo? Apresente a crítica de Hume à indução e a proposta de Popper (falseabilidade).",
        "A expressão \"cisne negro\" virou metáfora para eventos raros e imprevisíveis (como pandemias e crises financeiras), popularizada pelo livro de Nassim Taleb.",
        recp("inducao", "falseabilidade"),
        ("https://pt.wikipedia.org/wiki/Problema_da_indu%C3%A7%C3%A3o",)),
    "69": mc(
        "Texto sobre as comunidades tradicionais de **Fundo e Fecho de Pasto**, que existem só no norte e no oeste da Bahia, na **Caatinga**. Há mais de 300 anos elas usam a **terra de forma comunitária** e criam o **gado solto** em áreas livres, o que facilita o acesso dos animais à água e à comida, sobretudo na seca.\n\nA pergunta: o modo de relação sociedade-natureza dessas comunidades favorece o quê?",
        "O uso comunitário e de baixo impacto da terra, sem cercas e sem desmatamento para monocultura, mantém a vegetação nativa de pé por séculos. Esse modo de vida ajuda na **conservação da Caatinga**. Resposta **C**: conservação do bioma.",
        {"A": "O texto não fala de turismo.",
         "B": "Terra de uso comum é o contrário do comércio imobiliário, que transforma a terra em mercadoria.",
         "D": "As comunidades mantêm práticas tradicionais; não se trata de modernização agrícola.",
         "E": "O texto destaca a **manutenção** de tradições há mais de 300 anos, não sua transformação."},
        "Comunidades tradicionais (indígenas, quilombolas, extrativistas, fundo de pasto) costumam aparecer no ENEM ligadas à **conservação ambiental** e a modos de vida sustentáveis.",
        [rec("fundo_pasto", "enunciado")],
        [cl(GEO, DOM, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Comunidades de Fundo e Fecho de Pasto e o uso comum da terra na Caatinga"),
         cl(GEO, DOM, "Os grandes domínios da vegetação no Brasil e no mundo", "Conservação da Caatinga por comunidades tradicionais")],
        "**Objetivo:** relacionar práticas tradicionais à conservação do bioma.\n\n**O que facilita:** as alternativas erradas contrariam o texto.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H29; facílima (nota 524)." + SEMRES,
        "Mostre um mapa da Caatinga e do avanço do agronegócio no oeste baiano. Discuta os conflitos entre o uso comunitário da terra e a expansão das grandes propriedades.",
        "As comunidades de Fundo e Fecho de Pasto enfrentam conflitos fundiários com o avanço do agronegócio no oeste da Bahia, e o governo estadual começou a firmar contratos que garantem o uso coletivo das terras.",
        recp("fundo_pasto"),
        ("https://www.brasildefato.com.br/2022/03/23/voce-sabe-o-que-sao-as-comunidades-de-fundo-e-fecho-de-pasto/",)),
    "70": mc(
        "Trecho de livro de ciência política para o ensino médio: as primeiras noções de **cidadania** vêm das civilizações antigas, sobretudo a **greco-romana**, e foram aprimoradas depois, principalmente no Iluminismo.\n\nA pergunta: na origem, a cidadania estava associada a que grupo social?",
        "Na Grécia (em Atenas, por exemplo) e em Roma, cidadão era quem participava da vida política. Esse direito era restrito aos **homens livres** nascidos na cidade; ficavam de fora mulheres, escravizados e estrangeiros. Resposta **B**.",
        {"A": "O clero católico só surge com o cristianismo, séculos depois da cidadania antiga.",
         "C": "Escravizados eram justamente excluídos da cidadania.",
         "D": "Os aristocratas eram cidadãos, mas a cidadania não se limitava a eles: valia para os homens livres em geral (em Atenas, também os pobres).",
         "E": "Sufragistas são do século XIX e XX; na Antiguidade as mulheres não eram cidadãs com direitos políticos."},
        "Cidadania antiga = **restrita**. Lembre quem ficava de fora: mulheres, escravizados e estrangeiros.",
        [rec("democracia_ateniense", "correta"), rec("metecos", "C")],
        [cl(HIS, ORG, "Cidadania e democracia na Antiguidade", "Cidadania restrita aos homens livres na Grécia e em Roma"),
         cl(SOC, CSOC, "Poder, Estado e cidadania", "Origem e ampliação do conceito de cidadania")],
        "**Objetivo:** identificar o grupo social associado à cidadania antiga.\n\n**O que facilita:** o tema é clássico.\n\n**O que dificulta:** D pode confundir quem associa a política antiga só às elites.\n\n**Dados do INEP:** habilidade H24; dificuldade mediana (nota 588)." + SEMRES,
        "Faça uma linha do tempo da cidadania: Atenas, Roma, Iluminismo, voto feminino, Constituição de 1988. Em cada ponto, quem estava incluído e quem estava excluído?",
        "A ampliação da cidadania (voto feminino no Brasil em 1932, voto dos analfabetos em 1985) mostra que o conceito mudou muito desde a Antiguidade.",
        recp("democracia_ateniense", "metecos"),
        ("https://pt.wikipedia.org/wiki/Democracia_ateniense",)),
    "71": mc(
        "**Texto I:** trecho do samba-enredo da Mangueira de 2019, \"História pra ninar gente grande\": \"Não veio do céu / nem das mãos de Isabel / a liberdade é um dragão no mar de Aracati\".\n\n**Texto II:** texto da Biblioteca Nacional sobre **Chico da Matilde**, o **Dragão do Mar**. Em 1881, ele liderou os **jangadeiros** de Fortaleza que se **recusaram a embarcar escravizados** vendidos para o Sul. O Ceará aboliu a escravidão em **1884**, quatro anos antes da Lei Áurea.\n\nA pergunta: segundo os dois textos, qual foi o fator essencial para o sucesso do abolicionismo?",
        "O samba nega que a liberdade tenha sido um presente (\"não veio do céu nem das mãos de Isabel\") e aponta o Dragão do Mar. O Texto II mostra que ele agiu **junto com outros trabalhadores**, numa ação coletiva de recusa. Ambos destacam a **luta popular** como motor da abolição. Resposta **B**: mobilização social.",
        {"A": "O samba diminui justamente o papel da lei assinada pela princesa; a novidade jurídica não é o fator destacado.",
         "C": "Ser jangadeiro era a profissão de Chico, mas o que importou foi a recusa coletiva, não a habilidade de navegar.",
         "D": "Qualificação profissional não é o tema.",
         "E": "O Estado imperial não aparece como protagonista; o protagonismo é popular."},
        "\"Não veio das mãos de Isabel\" = crítica à ideia de que a abolição foi um **presente** da monarquia. O ENEM valoriza o protagonismo dos movimentos sociais e dos próprios escravizados.",
        [rec("dragao_mar", "enunciado"), rec("ninar", "correta")],
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Abolicionismo popular: os jangadeiros do Ceará e o Dragão do Mar"),
         cl(HIS, CHIS, "Brasil Império", "Abolição no Ceará (1884) e crítica à versão da Lei Áurea como dádiva")],
        "**Objetivo:** reconhecer a mobilização popular como fator da abolição.\n\n**O que facilita:** o samba é explícito ao negar o papel da princesa.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H13; facílima (nota 522)." + SEMRES,
        "Ouça o samba da Mangueira de 2019 e liste os personagens que ele homenageia. Peça que cada grupo pesquise um deles (Dragão do Mar, Luísa Mahin, Dandara) e apresente.",
        "A Mangueira foi campeã do Carnaval do Rio em 2019 com esse samba; em Fortaleza, o Centro Dragão do Mar de Arte e Cultura leva o nome do jangadeiro.",
        recp("dragao_mar", "ninar"),
        ("https://pt.wikipedia.org/wiki/Francisco_Jos%C3%A9_do_Nascimento", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_pra_Ninar_Gente_Grande")),
    "72": mc(
        "Trecho de Virgínia Fontes (*Capitalismo em tempo de uberização*). Promete-se que as máquinas vão **libertar as pessoas do trabalho**. Mas, no capitalismo, a introdução de máquinas serve para aumentar o lucro, e a **perda de trabalho** é disfarçada de \"liberação\". Como as pessoas **continuam precisando vender sua força de trabalho** para sobreviver, ficam sem trabalho e sem renda. E desaparecem alternativas como reduzir a jornada sem reduzir o salário.\n\nA pergunta: que efeito a relação entre trabalho e tecnologia tem sobre a realidade social?",
        "O texto diz que as máquinas **eliminam postos de trabalho** de forma permanente, sem que as pessoas deixem de precisar de emprego. Desemprego causado por mudanças na estrutura da produção (como a tecnologia), e não por uma crise passageira, é o **desemprego estrutural**. Resposta **D**.",
        {"A": "O texto fala de perda de trabalho, não de ampliação.",
         "B": "Mudanças em leis trabalhistas não são o tema.",
         "C": "O texto não fala de salários iguais.",
         "E": "Desemprego sazonal é o que varia com as estações (como na colheita); o texto trata de algo permanente."},
        "Desemprego **estrutural** (máquinas e novas formas de produzir eliminam vagas) × **conjuntural** (crise econômica passageira) × **sazonal** (época do ano).",
        [rec("desemprego", "correta")],
        [cl(SOC, CSOC, "Trabalho e sociedade", "Automação, uberização e desemprego estrutural"),
         cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Tecnologia e eliminação de postos de trabalho")],
        "**Objetivo:** identificar o efeito social da automação descrito numa análise crítica do capitalismo.\n\n**O que facilita:** \"perda de trabalho\" está no texto.\n\n**O que dificulta:** o texto é denso, com vocabulário marxista (extração de valor, expropriados).\n\n**Dados do INEP:** habilidade H16; facílima (nota 517)." + SEMRES,
        "Peça que os alunos listem profissões que desapareceram ou diminuíram (cobrador de ônibus, telefonista, caixa de banco) e as que surgiram. Discuta: a tecnologia sempre cria tantos empregos quanto elimina?",
        "A inteligência artificial renovou o debate sobre automação e emprego, agora atingindo também profissões de escritório.",
        recp("desemprego"),
        ("https://pt.wikipedia.org/wiki/Desemprego",)),
    "73": mc(
        "Reportagem da *National Geographic* (2019): \"Quem foram os primeiros europeus?\". Pesquisas com sítios arqueológicos, dentes, ossos e estudos de DNA mostram que os europeus de hoje resultam de uma **mistura** de antigos legados da **África, do Oriente Médio e da estepe russa**. A Europa \"é um continente de imigrantes, e sempre foi assim\". Um pesquisador diz que os exames de DNA derrubam o **paradigma nacionalista** de que \"sempre vivemos aqui e nunca nos misturamos\": \"somos todos russos, somos todos africanos\".\n\nA pergunta: que discurso as descobertas desconstroem?",
        "Se os europeus sempre foram resultado de **misturas** de povos vindos de fora, cai a ideia de um povo europeu \"original\", sem mistura, superior aos outros. Esse é o discurso da **pureza racial**, usado pelo nacionalismo extremo e pelo racismo. Resposta **A**.",
        {"B": "A diversidade étnica é o que as descobertas **confirmam**, não o que desconstroem.",
         "C": "Os estudos linguísticos ajudam a mostrar a mistura; não desmentem a variedade das línguas.",
         "D": "Multiplicidade genética também é confirmada pelos estudos de DNA.",
         "E": "O texto mostra que houve migrações; não desconstrói a ideia de deslocamento de populações."},
        "Pergunte: a descoberta **confirma** ou **desmente** a ideia da alternativa? Aqui, quatro alternativas são confirmadas; só uma é desmentida.",
        [rec("primeiros_europeus", "enunciado")],
        [cl(SOC, CSOC, "Relações étnico-raciais", "DNA antigo e a desconstrução do mito da pureza racial europeia"),
         cl(GEO, CGEO, "População e demografia", "Migrações pré-históricas na formação dos europeus")],
        "**Objetivo:** reconhecer o discurso que as evidências científicas contestam.\n\n**O que facilita:** a fala do pesquisador sobre o \"paradigma nacionalista\".\n\n**O que dificulta:** B e D estão de acordo com o texto, e o aluno precisa notar que a pergunta pede o que é **desconstruído**.\n\n**Dados do INEP:** habilidade H27; fácil (nota 552)." + SEMRES,
        "Discuta como ideias de pureza racial foram usadas pelo nazismo e por movimentos anti-imigração atuais. Compare com a formação da população brasileira, também marcada por misturas.",
        "O debate sobre imigração voltou ao centro da política europeia, com partidos que defendem fronteiras fechadas em nome de uma identidade nacional \"original\".",
        recp("primeiros_europeus"),
        ("https://www.nationalgeographicbrasil.com/historia/2019/08/quem-foram-os-primeiros-europeus",)),
    "74": mc(
        "Trecho de G. J. Silva (2007) sobre usos do passado: Roma foi imaginada e reconstruída em diferentes lugares e épocas, legitimando ou desautorizando grupos e políticas. De todos os seus legados, talvez o que mais tenha marcado o Ocidente seja a **ideia de império** e de sua **perenidade**.\n\nA pergunta: que movimento, simbolizado por qual slogan, fez uma apropriação importante desse legado?",
        "O **fascismo italiano** de Mussolini se apresentou como herdeiro da Roma imperial: usou o feixe lictório (símbolo romano), a saudação de braço estendido, falava em um novo império. Seu slogan resumia o Estado todo-poderoso: \"**Tudo no Estado; nada fora do Estado; nada contra o Estado**\". Resposta **D**.",
        {"A": "\"O privado é público\" lembra o lema feminista \"o pessoal é político\", sem relação com o império romano.",
         "B": "\"Tupi or not Tupi\" é do *Manifesto Antropófago* de Oswald de Andrade (modernismo brasileiro).",
         "C": "\"Uma terra sem povo para um povo sem terra\" está associada ao sionismo e à ocupação da Palestina.",
         "E": "A frase sobre poder que corrompe e submissão que degrada é uma crítica ao poder, associada ao pensamento anarquista, o oposto da exaltação imperial."},
        "Associe **símbolos** a movimentos: Roma imperial + Estado acima de tudo = **fascismo italiano**.",
        [rec("italia_fascista", "correta"), rec("totalitarismo", "dica")],
        [cl(HIS, ORG, "Os sistemas totalitários na Europa do século XX", "Fascismo italiano e a apropriação do legado imperial romano"),
         cl(HIS, CHIS, "Historiografia e fontes históricas", "Usos políticos do passado: a Antiguidade como legitimação")],
        "**Objetivo:** identificar a apropriação política do legado romano pelo fascismo.\n\n**O que facilita:** o slogan de D é muito conhecido.\n\n**O que dificulta:** o aluno precisa ligar \"ideia de império\" a Mussolini; as outras frases pertencem a contextos diferentes que podem confundir.\n\n**Dados do INEP:** habilidade H2; dificuldade mediana (nota 636)." + SEMRES,
        "Mostre imagens de propaganda fascista com símbolos romanos (o fascio, desfiles na Via dei Fori Imperiali) e discuta: por que regimes autoritários buscam legitimidade num passado glorioso?",
        "Símbolos e referências à Antiguidade continuam sendo usados por grupos de extrema direita na Europa e nas Américas, o que mantém atual o debate sobre os usos políticos do passado.",
        recp("italia_fascista", "totalitarismo"),
        ("https://pt.wikipedia.org/wiki/It%C3%A1lia_Fascista",)),
    "75": mc(
        "Dois textos sobre **plataformas marítimas que se declararam países**:\n\n- **Texto I:** nos anos 1960, o engenheiro Giorgio Rosa construiu a **Ilha das Rosas** logo além do mar territorial italiano e a proclamou nação independente. Atraiu jovens e pedidos de \"cidadania\", mas o governo italiano a destruiu com explosivos.\n- **Texto II:** em 1967, Roy Bates tomou posse de uma antiga fortaleza no Mar do Norte e criou o **Principado de Sealand**, com hino e bandeira, e passou a vender títulos de nobreza. O governo inglês tentou intimidá-lo.\n\nA pergunta: o que faltou para que essas plataformas exercessem plenamente a soberania?",
        "As duas tinham alguns traços de país (bandeira, hino, \"cidadãos\", comércio), mas **nenhum outro Estado as reconheceu**: a Itália destruiu uma; o Reino Unido hostilizou a outra. Sem **reconhecimento externo**, uma \"nação\" não consegue exercer soberania plena no sistema internacional. Resposta **E**.",
        {"A": "Moeda própria não é condição para soberania, e o problema descrito é a reação dos outros países.",
         "B": "As plataformas tinham gente: frequentadores que pediam \"cidadania\" na Ilha das Rosas e a família Bates em Sealand. O que os textos mostram barrando a soberania é a reação dos governos vizinhos, não a falta de habitantes.",
         "C": "O problema não foi o tipo de lei interna; Rosa queria justamente ficar livre de regras.",
         "D": "A Ilha das Rosas tinha bar, restaurante e loja, e Sealand vendia títulos; mercado não faltava."},
        "Para um Estado existir de fato no mundo, não basta se declarar independente: os **outros Estados precisam reconhecê-lo**.",
        [rec("sealand", "enunciado"), rec("micronacao", "correta")],
        [cl(GEO, CGEO, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Soberania, território e reconhecimento internacional em micronações"),
         cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Mar territorial e águas internacionais")],
        "**Objetivo:** reconhecer o reconhecimento internacional como condição da soberania.\n\n**O que facilita:** os dois textos mostram a reação hostil dos governos vizinhos.\n\n**O que dificulta:** B pode atrair por ser verdade que as plataformas não tinham população nativa.\n\n**Dados do INEP:** habilidade H7; dificuldade mediana (nota 590)." + SEMRES,
        "Liste com a turma os elementos de um Estado (território, povo, governo, soberania, reconhecimento) e analise casos reais com reconhecimento parcial (Palestina, Kosovo, Taiwan).",
        "A história da Ilha das Rosas virou filme italiano em 2020, e Sealand ainda existe como curiosidade turística e comercial, sem reconhecimento de nenhum país.",
        recp("sealand", "micronacao"),
        ("https://pt.wikipedia.org/wiki/Principado_de_Sealand",)),
}

MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-1-questao-{n}"
for k in F:
    novo(f"mem{k}", f"Resolução passo a passo da questão {k} (ENEM 2024 PPL)", MEM.format(n=k), "comentario")
    F[k]["recursos"].append(rec(f"mem{k}", "analise", "Memorize Vestibular"))
    F[k]["fontes_consultadas"] = [MEM.format(n=k)] + F[k].get("fontes_consultadas", [])

salvar(PROVA, F)

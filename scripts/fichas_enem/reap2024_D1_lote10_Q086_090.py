#!/usr/bin/env python3
"""ENEM 2024, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 86 a 90.

Resolvidas por dois caminhos e depois conferidas com a resolução da Memorize Vestibular."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_reaplicacao_D1_CD1"
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
PROD = "Características e transformações das estruturas produtivas"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
CFIL = "Filosofia: períodos e temas (complemento)"
CSOC = "Sociologia: conceitos e temas (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
SEMRES = "\n\n**Fontes:** resolução conferida com a da Memorize Vestibular: gabarito e análise das alternativas coincidem com esta ficha."

novo("eterno_retorno", "Eterno retorno", "https://pt.wikipedia.org/wiki/Eterno_retorno", "wikipedia")
novo("gaia_ciencia", "A Gaia Ciência (amor fati)", "https://pt.wikipedia.org/wiki/A_Gaia_Ci%C3%AAncia", "wikipedia")
novo("reis_quilombos", "Quilombos e revoltas escravas no Brasil, de João José Reis (Revista USP)", "https://revistas.usp.br/revusp/en/article/view/28362", "artigo")
novo("sisifo", "O Mito de Sísifo", "https://pt.wikipedia.org/wiki/O_Mito_de_S%C3%ADsifo", "wikipedia")
novo("rad", "Relatório Anual do Desmatamento no Brasil (MapBiomas Alerta)", "https://alerta.mapbiomas.org/en/relatorio/", "dados")
novo("trancistas_rj", "Mapa de trancadeiras do Rio de Janeiro busca novas profissionais (Alma Preta)", "https://almapreta.com.br/sessao/cotidiano/mapa-de-trancadeiras-do-rio-de-janeiro-busca-novas-profissionais/", "artigo")
novo("trancistas_dia", "Símbolo de resistência: Rio de Janeiro celebra Dia da Pessoa Trancista (Alma Preta)", "https://almapreta.com.br/sessao/cotidiano/simbolo-de-resistencia-rio-de-janeiro-celebra-dia-da-pessoa-trancista/", "artigo")

F = {
    "86": mc(
        "Trecho de Nietzsche citado por Luc Ferry: \"Eis o ensinamento de minha doutrina: **Viva de forma a ter de desejar reviver** — é o dever —, pois, em todo caso, você reviverá! [...] Que saiba para o que dirige sua preferência, e não recue diante de nenhum meio! É a eternidade que está em jogo!\"\n\nA pergunta: que conduta está alinhada à proposta de Nietzsche?",
        "O trecho expressa a ideia do **eterno retorno**: imagine que cada momento da sua vida vai se repetir para sempre. Viver bem é viver de modo a **querer** que cada instante volte, ou seja, **dizer sim ao presente**, com suas dores e alegrias, sem buscar consolo num além ou num futuro ideal. Nietzsche chama essa afirmação total da vida de visão **trágica** (ligada ao *amor fati*, \"amor ao destino\"). Resposta **B**: trágica, pela afirmação do presente.",
        {"A": "Utopia projeta um mundo ideal no futuro; Nietzsche pede intensidade **agora**, não a fuga para um ideal.",
         "C": "É a armadilha mais forte, porque Nietzsche fala em aceitar a vida. Mas resignação é aceitação **passiva**, conformada; a proposta é **ativa**: desejar reviver e \"não recuar diante de nenhum meio\".",
         "D": "Nietzsche critica a religião e a busca de sentido num mundo transcendente; a eternidade aqui é a repetição desta vida, não um céu.",
         "E": "Saudosismo é apego ao passado; o texto fala de como viver cada momento."},
        "Em filosofia, **\"trágico\"** não é \"triste\": em Nietzsche, é a afirmação da vida inteira, com a dor incluída. Diferencie **afirmar** (ativo) de **se resignar** (passivo).",
        [rec("eterno_retorno", "correta"), rec("gaia_ciencia", "C")],
        [cl(FIL, CFIL, "Filosofia contemporânea", "Eterno retorno e afirmação trágica da vida em Nietzsche"),
         cl(FIL, CFIL, "Ética e moral", "Amor fati: viver de modo a querer reviver")],
        "**Objetivo:** reconhecer a ética nietzschiana do eterno retorno como afirmação do presente.\n\n**O que facilita:** \"viva de forma a ter de desejar reviver\" aponta para o agora.\n\n**O que dificulta:** muito. O sentido filosófico de \"trágico\" é pouco conhecido e contraria o uso comum; C (resignação) parece descrever \"aceitar a vida\". O texto não usa as palavras \"eterno retorno\" nem \"trágico\".\n\n**Dados do INEP:** habilidade H23; classificada como \"impossível\" (nota 840), a mais difícil da prova inteira." + SEMRES,
        "Proponha o \"experimento do demônio\" de *A Gaia Ciência*: se um demônio dissesse que você viveria esta vida de novo, infinitas vezes, você ficaria feliz ou desesperado? Discuta a diferença entre aceitar e afirmar.",
        "O \"experimento\" do eterno retorno aparece em filmes e séries sobre repetição do tempo (como *Feitiço do tempo*), um bom gancho para a discussão.",
        recp("eterno_retorno", "gaia_ciencia"),
        ("https://pt.wikipedia.org/wiki/Eterno_retorno", "https://pt.wikipedia.org/wiki/A_Gaia_Ci%C3%AAncia")),
    "87": mc(
        "Trecho do historiador João José Reis (*Revista USP*, 1996). O quilombo serviu para desbravar florestas além da área ocupada pelos brancos e para descobrir novas riquezas. No Rio de Janeiro, os documentos indicam que os **quilombolas de Iguaçu** mantinham **intenso comércio de madeira com a Corte** e também **trabalhavam em fazendas** de proprietários que contratavam negros fugidos.\n\nA pergunta: que estratégia de resistência e sobrevivência os quilombolas usaram?",
        "O texto mostra quilombolas **vendendo madeira** para a capital e **trabalhando por contrato** em fazendas. Ou seja, eles se **ligaram à economia de mercado** da época para sobreviver, sem voltar à escravidão. Resposta **E**: articulação à economia mercantil.",
        {"A": "O texto não fala de indígenas.",
         "B": "Os quilombolas desbravavam florestas **além** das áreas dos brancos; não tomavam as terras dos senhores.",
         "C": "Bandeirantes não são mencionados.",
         "D": "Compra de alforria não é citada; eles já tinham fugido."},
        "A historiografia recente mostra os quilombos **integrados** à sociedade colonial (comércio, trabalho), e não apenas isolados no mato.",
        [rec("reis_quilombos", "enunciado")],
        [cl(HIS, DIV, "História cultural dos povos africanos", "Quilombos e comércio com a sociedade colonial (Iguaçu, RJ)"),
         cl(HIS, CHIS, "Brasil Império", "Estratégias de resistência e sobrevivência de quilombolas")],
        "**Objetivo:** identificar a estratégia de sobrevivência dos quilombolas descrita no texto.\n\n**O que facilita:** \"comércio de madeira\" e \"trabalhadores nas fazendas\" estão explícitos.\n\n**O que dificulta:** contraria a imagem do quilombo totalmente isolado.\n\n**Dados do INEP:** habilidade H3; fácil (nota 529)." + SEMRES,
        "Compare duas imagens de quilombo: a do refúgio isolado (como Palmares é muitas vezes ensinado) e a do quilombo que comercializa com a cidade. Peça que os alunos pesquisem comunidades quilombolas atuais da região.",
        "O Censo 2022 contou pela primeira vez a população quilombola no Brasil; a titulação dos territórios quilombolas segue lenta.",
        recp("reis_quilombos"),
        ("https://revistas.usp.br/revusp/en/article/view/28362",)),
    "88": mc(
        "Trecho de dicionário de filosofia sobre *O mito de Sísifo*, de Albert Camus. A obra explora a noção de **absurdo**, que Camus vê como a condição humana e como uma sensibilidade do nosso tempo. **Sísifo**, condenado pelos deuses a rolar uma pedra montanha acima para vê-la rolar de volta, **para sempre**, vira o exemplo da condição humana: lutar desesperadamente para alcançar algo, sem conseguir.\n\nA pergunta: em que se baseia o absurdo da condição humana?",
        "Para Camus, o absurdo nasce do **choque** entre duas coisas: o ser humano **busca sentido** e razão, e o mundo responde com **silêncio**, sem sentido racional. Sísifo empurra a pedra (esforço por um objetivo) num mundo que a faz rolar de volta (falta de sentido). O absurdo é essa **confrontação com a irracionalidade do real**. Resposta **A**.",
        {"B": "Camus não nega que o mundo material exista; a pedra é bem concreta.",
         "C": "Camus não rejeita a responsabilidade; sua resposta ao absurdo é a revolta lúcida, assumindo a própria vida.",
         "D": "Camus de fato recusa a saída pela transcendência (religião), mas o absurdo não **se baseia** nisso: nasce do confronto entre o desejo humano de sentido e o mundo.",
         "E": "O texto não trata de relação entre sujeitos; fala da relação do ser humano com o mundo."},
        "**Absurdo** (Camus) = desejo humano de sentido × mundo sem sentido. Nenhum dos dois sozinho é absurdo; o absurdo é o **confronto**.",
        [rec("sisifo", "correta")],
        [cl(FIL, CFIL, "Filosofia contemporânea", "O absurdo em Camus e a alegoria de Sísifo"),
         cl(FIL, CFIL, "Ética e moral", "Condição humana e busca de sentido")],
        "**Objetivo:** identificar o fundamento do conceito de absurdo em Camus.\n\n**O que facilita:** a alegoria de Sísifo é clara.\n\n**O que dificulta:** D é próxima do pensamento de Camus (ele recusa a transcendência), mas não é a base do absurdo.\n\n**Dados do INEP:** habilidade H1; dificuldade mediana (nota 626)." + SEMRES,
        "Peça que os alunos descrevam uma tarefa repetitiva do cotidiano e discutam a frase final de Camus: \"é preciso imaginar Sísifo feliz\". O que isso quer dizer?",
        "O sentimento de falta de sentido no trabalho e na rotina é tema frequente em debates sobre saúde mental e esgotamento profissional.",
        recp("sisifo"),
        ("https://pt.wikipedia.org/wiki/O_Mito_de_S%C3%ADsifo",)),
    "89": mc(
        "Mapa do **MapBiomas** com as **terras indígenas** do Brasil classificadas pela área **desmatada em 2021** (de 0 a mais de 500 hectares). Destaque: \"**232 terras indígenas tiveram pelo menos um evento de desmatamento em 2021**\". As manchas mais escuras (mais desmatamento) concentram-se na Amazônia, sobretudo no Pará, em Mato Grosso, Rondônia e Roraima.\n\nA pergunta: o mapa aponta a necessidade de que tipo de iniciativa governamental?",
        "Terras indígenas são áreas protegidas por lei, onde o desmatamento é, em regra, ilegal. Se 232 delas tiveram desmatamento num só ano, isso mostra **invasões e falta de controle**. O mapa indica a necessidade de **fiscalização ambiental**. Resposta **C**.",
        {"A": "Exploração mineral em terras indígenas é uma das causas de desmatamento; incentivá-la agravaria o problema.",
         "B": "Subsídios industriais não têm relação com o desmatamento mostrado.",
         "D": "Cultivos modernos em expansão (soja, pecuária) estão entre os vetores do desmatamento.",
         "E": "Integração regional não responde ao problema de terras protegidas sendo desmatadas."},
        "Mapa de **desmatamento em área protegida** = falha de **controle**. A solução é fiscalizar, não estimular atividades econômicas.",
        [rec("rad", "correta")],
        [cl(GEO, DOM, "As questões ambientais contemporâneas", "Desmatamento em terras indígenas (MapBiomas, 2021)"),
         cl(GEO, "Representação espacial", "Projeções cartográficas", "Leitura de mapa temático com legenda por intervalos")],
        "**Objetivo:** interpretar mapa temático e propor ação pública coerente.\n\n**O que facilita:** as outras alternativas agravariam o problema.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H6; facílima (nota 472)." + SEMRES,
        "Explore o MapBiomas Alerta com a turma e procure desmatamento em terras indígenas e unidades de conservação do estado. Discuta o papel do Ibama, da Funai e da Polícia Federal.",
        "Segundo o Relatório Anual do Desmatamento do MapBiomas, o desmatamento no Brasil caiu nos anos mais recentes, mas a proteção das terras indígenas contra garimpo e grilagem continua no centro do debate (a crise yanomami de 2023 é um exemplo).",
        recp("rad"),
        ("https://alerta.mapbiomas.org/en/relatorio/",)),
    "90": mc(
        "Trecho de Luane Bento dos Santos (*Mapeamento de trancistas afro do estado do Rio de Janeiro*, Geledés). **Trançar cabelos** virou trabalho para muitas mulheres e homens negros. É uma arte que **não começou na diáspora**: penteados complexos eram **marcas civilizatórias** de várias sociedades africanas, e enfeitar as tranças com conchas, búzios e miçangas, símbolos de prosperidade, é uma prática **muito antiga**.\n\nA pergunta: o que o texto destaca sobre a atividade de trançar cabelos no Brasil?",
        "O texto liga as tranças de hoje a uma **tradição africana antiga**, trazida pelos povos africanos e mantida por seus descendentes. Trançar é continuar e valorizar essa herança. Resposta **D**: afirmação da herança ancestral.",
        {"A": "O texto enfatiza a **antiguidade** da prática, não uma inovação.",
         "B": "A prática não foi apropriada da cultura local; veio da África com a diáspora.",
         "C": "Não há rejeição do presente: a atividade é um trabalho atual.",
         "E": "Não se trata de confirmar o senso comum; o texto valoriza um saber tradicional."},
        "\"Diáspora africana\" + \"prática muito antiga\" = **ancestralidade**. Palavras como herança, memória e tradição costumam estar na resposta.",
        [rec("trancistas_rj", "enunciado"), rec("trancistas_dia", "correta")],
        [cl(HIS, DIV, "História cultural dos povos africanos", "Tranças afro como herança ancestral e trabalho na diáspora"),
         cl(SOC, CSOC, "Relações étnico-raciais", "Estética negra, identidade e valorização cultural")],
        "**Objetivo:** reconhecer a continuidade de práticas culturais africanas no Brasil.\n\n**O que facilita:** o texto é direto.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H5; facílima (nota 492)." + SEMRES,
        "Convide uma trancista para falar à turma, ou mostre imagens de penteados de diferentes povos africanos e seus significados. Discuta o preconceito contra cabelos crespos e trançados em escolas e empregos.",
        "Trancistas se organizam em mapeamentos e associações para valorizar a profissão, e casos de discriminação contra cabelos afro em escolas e empresas seguem chegando à Justiça.",
        recp("trancistas_rj", "trancistas_dia"),
        ("https://almapreta.com.br/sessao/cotidiano/mapa-de-trancadeiras-do-rio-de-janeiro-busca-novas-profissionais/",)),
}

MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-1-questao-{n}"
for k in F:
    novo(f"mem{k}", f"Resolução passo a passo da questão {k} (ENEM 2024 PPL)", MEM.format(n=k), "comentario")
    F[k]["recursos"].append(rec(f"mem{k}", "analise", "Memorize Vestibular"))
    F[k]["fontes_consultadas"] = [MEM.format(n=k)] + F[k].get("fontes_consultadas", [])

salvar(PROVA, F)

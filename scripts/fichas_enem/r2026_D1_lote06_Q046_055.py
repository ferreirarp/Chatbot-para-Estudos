#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 46 a 55."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D1_CD1"
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
PROD = "Características e transformações das estruturas produtivas"
HCOMP = "História: períodos e historiografia (complemento)"
FCOMP = "Filosofia: períodos e temas (complemento)"
SCOMP = "Sociologia: conceitos e temas (complemento)"
OT = "https://www.otempo.com.br/enem/2026/questao-{n}-dia-1"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2026/primeiro-dia/{s}/"
ASS = "https://plataformaassaad.com.br/?p={p}"
TMH = "https://www.todamateria.com.br/gabarito-comentado-enem-2026-prova-de-ciencias-humanas/"

novo("tm_ch", "Gabarito comentado ENEM 2026: Ciências Humanas (Toda Matéria)", TMH, "comentario")
SLUG = {
    46: "uma-caracteristica-predominante-nos-territorios-ultramarinos-submetidos-a-dominacao-europeia-que-favoreceu-o-processo-de-formacao-de-acervos-das-instituicoes-mencionadas-no-texto-consiste-em",
    47: "o-texto-menciona-l-22-26-que-os-viajantes-europeus-selecionavam-amostras-para-compor-o-acervo-dos-museus-o-que-evidencia-a-formacao-de",
    48: "ao-comparar-cientistas-a-filosofos-l-16-18-a-autora-traz-um-entendimento-que-equivale-a-postura-assumida-pelos",
    49: "com-base-no-texto-os-museus-contemporaneos-surgiram-atrelados-a-memoria-escrita-e-figurada-da-renascenca-e-ao-espirito-comemorativo-do-seculo-xix-l-1-4-o-que-possibilita-compreende-los-como-espac",
    50: "de-acordo-com-o-texto-os-primeiros-museus-de-ciencia-contribuiram-para-consolidar-um-olhar-sobre-a-diversidade-natural-e-humana-com-base-em-perspectivas",
    51: "os-textos-pertencentes-a-pensadores-contratualistas-apresentam-ideias-de-soberania-que-se-fundamentam-na",
    53: "a-preocupacao-descrita-no-texto-e-marcada-pela-contradicao-entre",
    54: "o-uso-da-ridicularizacao-nas-situacoes-apresentadas-nos-textos-tem-uma-implicacao-etica-na-medida-em-que-serve-para",
    55: "no-contexto-de-luta-pelos-direitos-dos-povos-indigenas-a-articulacao-entre-as-informacoes-apresentadas-reforca-uma-argumentacao-sobre-a",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in (48, 50, 52, 54, 55):
    novo(f"ot{n}", f"Questão {n}: enunciado e resolução (O Tempo)", OT.format(n=n), "comentario")
for n in (46, 47, 49, 50, 51):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (Plataforma Assaad)", ASS.format(p=85503 + n), "comentario")
novo("musas9", "Revista Musas nº 9 (Instituto Brasileiro de Museus)", "https://www.gov.br/museus/pt-br/centrais-de-conteudo/publicacoes/cadernos-e-revistas/revista-musas-no-9", "artigo")

MUSEUS = ("O texto-base (\"A era dos museus no Brasil\", de Lilia Schwarcz) conta que os museus de hoje se ligam à memória escrita e figurada do Renascimento e à \"explosão do espírito comemorativo\" do século XIX, época em que se criaram arquivos nacionais na Europa. Os **museus etnográficos**, criados no século XIX, guardavam objetos de povos não europeus, ordenados por uma **lógica evolutiva**. Cientistas, chamados de \"**filósofos viajantes**\", iam a terras distantes buscar coleções de **flora, fauna e cultura humana**. O Brasil recebeu muitos naturalistas estrangeiros que coletavam espécimes, com a ideia de \"salvar\" culturas que se extinguiriam, guardando os \"vestígios\" nos museus das metrópoles.")

F = {
    "46": mc(
        MUSEUS + "\n\nA pergunta: que característica dos territórios dominados pelos europeus favoreceu a formação dos acervos desses museus?",
        "Os viajantes procuravam \"variedades da **flora, da fauna** e da contribuição humana\". A maior parte dos territórios coloniais estava nas **zonas tropicais**, onde há enorme variedade de espécies. Essa riqueza natural fazia dessas terras uma fonte privilegiada de espécimes. Resposta **C**: **zona climática com elevada biodiversidade**.",
        {"A": "Ferrovias extensas não eram uma característica predominante das colônias, e o texto não fala em transporte terrestre.",
         "B": "Muitas colônias tinham economia agroexportadora, mas isso não explica a coleta de plantas, animais e objetos para museus.",
         "D": "Excedente de alimentos não tem relação com a formação de coleções científicas.",
         "E": "Rios navegáveis ajudavam as viagens, mas não são o que os acervos guardavam. O texto destaca a variedade da natureza."},
        "Junte o que o texto diz que os viajantes **buscavam** (flora e fauna) com o que você sabe sobre **onde** ficavam as colônias (nos trópicos). A resposta liga as duas coisas.",
        [rec("ass46", "correta", "Plataforma Assaad"), rec("desc46", "B", "Descomplica")],
        [cl(GEO, NAT, "Os grandes domínios da vegetação no Brasil e no mundo", "Biodiversidade tropical e coleta de espécimes pelos naturalistas"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Formação de acervos de museus a partir das colônias")],
        "**Objetivo:** relacionar uma característica natural dos territórios coloniais ao processo histórico descrito no texto.\n\n**O que facilita:** o texto cita \"flora\" e \"fauna\" como objetos de coleta.\n\n**O que dificulta:** B é verdadeira para muitas colônias, mas não responde ao que se pergunta (o que favoreceu os acervos).",
        "Mostre um mapa-múndi com as zonas climáticas e outro com as áreas coloniais no século XIX. Peça que a turma sobreponha os dois. Depois, apresente exemplos de expedições ao Brasil (como a de Spix e Martius) e o que levaram para a Europa.",
        "O debate sobre a devolução de peças levadas das antigas colônias ganhou força: em 2024, o manto tupinambá que estava num museu da Dinamarca voltou ao Brasil.",
        recp("ass46", "desc46"),
        (ASS.format(p=85549), DESC.format(s=SLUG[46]))),
    "47": mc(
        MUSEUS + "\n\nA pergunta: a seleção de amostras pelos viajantes europeus (linhas 22 a 26) evidencia a formação de quê?",
        "Naturalistas de vários países (italianos, espanhóis, americanos, franceses, alemães) vinham ao Brasil, coletavam espécimes e os levavam para os **museus das metrópoles**. Isso cria um fluxo de coleções da periferia colonial para os centros europeus: **redes internacionais de circulação de coleções naturais**. Resposta **C**.",
        {"A": "Os viajantes não protegiam saberes locais; levavam materiais para fora, com a ideia de que essas culturas iam desaparecer.",
         "B": "Não se trata de restaurar obras de arte, e sim de coletar espécimes e objetos.",
         "D": "O texto não fala de regras de tombamento (proteção legal de bens).",
         "E": "Não há menção a leis para silenciar opiniões divergentes."},
        "Repare nas **nacionalidades** listadas no texto e no **destino** das coleções (museus metropolitanos). Muitos países + transporte para a Europa = rede internacional.",
        [rec("ass47", "correta", "Plataforma Assaad"), rec("desc47", "A", "Descomplica")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Naturalistas viajantes e circulação internacional de coleções"),
         cl(HIS, HCOMP, "Brasil Império", "Expedições científicas estrangeiras no Brasil do século XIX")],
        "**Objetivo:** interpretar um processo histórico (coleta de espécimes) a partir do texto.\n\n**O que facilita:** a lista de nacionalidades e a menção aos \"museus metropolitanos\".\n\n**O que dificulta:** A pode atrair quem associa museus à preservação de saberes, sem perceber que a coleta retirava os materiais do lugar de origem.",
        "Proponha que a turma pesquise um naturalista que esteve no Brasil no século XIX (Saint-Hilaire, Langsdorff, Spix e Martius) e trace num mapa o caminho da viagem e o destino das coleções.",
        "Museus europeus e brasileiros discutem hoje a origem de seus acervos e a repatriação de objetos indígenas. O incêndio do Museu Nacional, em 2018, também destruiu parte importante dessas coleções.",
        recp("ass47", "desc47"),
        (ASS.format(p=85550), DESC.format(s=SLUG[47]))),
    "48": mc(
        MUSEUS + "\n\nA pergunta: ao chamar os cientistas de \"filósofos viajantes\" (linhas 16 a 18), a autora traz um entendimento equivalente à postura de quem?",
        "Esses cientistas viajavam para **observar, comparar e classificar a natureza**: plantas, animais e povos. Na história da filosofia, os primeiros a investigar a **natureza (*physis*)** de modo racional foram os **pensadores pré-socráticos**, que buscavam o princípio de todas as coisas (água, ar, fogo, átomos). Resposta **C**.",
        {"A": "Os poetas épicos, como Homero, narravam mitos; os cientistas do texto observavam e classificavam.",
         "B": "Os pensadores medievais discutiam os \"universais\" (conceitos gerais) num debate lógico e teológico, não em viagens de coleta.",
         "D": "O método cartesiano é racional e dedutivo; o texto destaca a investigação da natureza em campo.",
         "E": "A literatura renascentista recuperou tradições antigas, mas não é uma postura de investigação da natureza."},
        "\"Filosofia natural\" era o nome antigo para o estudo da natureza. Quando aparecer \"filósofo\" ligado a plantas, animais e mundo físico, lembre dos **pré-socráticos**.",
        [rec("ot48", "correta", "O Tempo"), rec("desc48", "analise", "Descomplica")],
        [cl(FIL, FCOMP, "Filosofia antiga", "Pré-socráticos e a investigação da physis"),
         cl(FIL, FCOMP, "Filosofia da ciência", "Naturalistas como filósofos da natureza")],
        "**Objetivo:** relacionar a figura do naturalista do século XIX à tradição filosófica de investigação da natureza.\n\n**O que facilita:** o texto descreve os cientistas buscando flora e fauna.\n\n**O que dificulta:** D pode atrair quem associa \"ciência\" a \"método\"; é preciso perceber que o foco é o objeto investigado (a natureza).",
        "Monte um quadro com os pré-socráticos e seus princípios (Tales: água; Anaxímenes: ar; Heráclito: fogo; Demócrito: átomos). Compare com o trabalho de um naturalista: o que há em comum na atitude de observar a natureza?",
        "Expedições científicas continuam descobrindo espécies novas na Amazônia todos os anos, o que mostra que o trabalho de \"filósofo viajante\" segue atual, agora com regras de proteção da biodiversidade.",
        recp("ot48", "desc48"),
        (OT.format(n=48), DESC.format(s=SLUG[48]))),
    "49": mc(
        MUSEUS + "\n\nA pergunta: se os museus contemporâneos nasceram ligados à memória escrita e figurada do Renascimento e ao espírito comemorativo do século XIX (linhas 1 a 4), como podem ser compreendidos?",
        "O texto liga o surgimento dos museus a uma \"civilização da inscrição\": guardar registros, criar **arquivos nacionais** (como na França) e depósitos centrais de documentos. Os museus ampliam essa ideia: além de papéis, guardam **objetos** como registros da memória. Eles **ressignificam o conceito de arquivos histórico-documentais**. Resposta **D**.",
        {"A": "O texto não diz que os museus discriminam alguma linguagem.",
         "B": "Não há menção a ciência médica ou eugenia no trecho indicado.",
         "C": "Os museus do texto organizavam a diversidade numa lógica evolutiva e eurocêntrica; não priorizavam o debate sobre pluralidade.",
         "E": "Não há referência a conhecimentos hispano-americanos."},
        "Siga as palavras do texto: \"memória escrita e figurada\", \"civilização da inscrição\", \"arquivos nacionais\". Elas apontam para a ideia de **arquivo**.",
        [rec("ass49", "correta", "Plataforma Assaad"), rec("desc49", "analise", "Descomplica"), rec("musas9", "dica", "Ibram")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Museus, memória e arquivos"),
         cl(HIS, HCOMP, "Historiografia e fontes históricas", "Arquivos e museus como lugares de memória")],
        "**Objetivo:** relacionar o surgimento dos museus à constituição de arquivos e à memória.\n\n**O que facilita:** o texto cita os Arquivos Nacionais e os depósitos de arquivos logo depois.\n\n**O que dificulta:** as alternativas usam termos compostos e abstratos; é preciso voltar às linhas indicadas.",
        "Leve a turma (ou faça uma visita virtual) a um museu ou arquivo público da cidade. Peça que identifiquem o que é documento escrito e o que é objeto, e discutam: por que guardamos essas coisas?",
        "O Instituto Brasileiro de Museus (Ibram) coordena a política de museus no país. A reconstrução do Museu Nacional, depois do incêndio de 2018, mostra o valor (e a fragilidade) desses acervos.",
        recp("ass49", "musas9"),
        (ASS.format(p=85552), DESC.format(s=SLUG[49]))),
    "50": mc(
        MUSEUS + "\n\nA pergunta: com base em que perspectivas os primeiros museus de ciência consolidaram um olhar sobre a diversidade natural e humana?",
        "O texto diz que os museus etnológicos viraram \"depósitos ordenados de uma cultura material fetichizada e submetida a uma **lógica evolutiva**\". Comparar e classificar povos numa escala que punha a Europa no topo e via outras culturas como \"vestígios\" que iam desaparecer é um olhar **evolucionista** e **etnocêntrico**. Resposta **E**.",
        {"A": "Os museus eram instituições científicas, não religiosas.",
         "B": "As viagens eram científicas, financiadas por instituições, não turísticas.",
         "C": "Os museus estavam ligados ao imperialismo europeu; não tinham perspectiva emancipadora para os povos colonizados.",
         "D": "\"Relativista\" seria valorizar cada cultura nos seus próprios termos, o contrário da lógica evolutiva descrita."},
        "**Etnocentrismo** = julgar outras culturas pelos valores da sua. **Evolucionismo social** = achar que todas as sociedades passam pelas mesmas etapas, com a europeia no topo. O texto dá a pista: \"lógica evolutiva\".",
        [rec("ass50", "correta", "Plataforma Assaad"), rec("ot50", "analise", "O Tempo"), rec("desc50", "D", "Descomplica")],
        [cl(SOC, SCOMP, "Cultura, identidade e alteridade", "Evolucionismo e etnocentrismo nos museus etnográficos"),
         cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Ciência do século XIX e imperialismo")],
        "**Objetivo:** identificar as perspectivas teóricas (evolucionismo, etnocentrismo) presentes nos museus do século XIX.\n\n**O que facilita:** a expressão \"lógica evolutiva\" no texto.\n\n**O que dificulta:** D mistura um termo plausível (\"enciclopedistas\") com outro errado (\"relativistas\").",
        "Mostre a diferença entre um museu que exibe objetos indígenas como \"curiosidades\" e um museu feito com participação indígena (como o Museu Magüta, dos Ticuna). Discuta como o olhar mudou.",
        "Antropólogos e povos indígenas criticam o evolucionismo social desde o século XX. Hoje, museus convidam curadores indígenas para rever a forma de expor suas culturas.",
        recp("ass50", "ot50"),
        (ASS.format(p=85553), OT.format(n=50), DESC.format(s=SLUG[50]))),
    "51": mc(
        "Dois contratualistas. No **Texto 1**, Hobbes (*Leviatã*) diz que a soberania pode ser adquirida de duas formas: pela força (o pai sobre os filhos, o vencedor sobre os vencidos), chamada **Estado por aquisição**; ou quando os homens **concordam** em se submeter a um homem ou assembleia, esperando proteção, o **Estado por instituição**. No **Texto 2**, Rousseau (*O contrato social*) critica os políticos que **dividem a soberania** em partes (Legislativo, Executivo, impostos, guerra), formando um soberano \"fantástico\", como um corpo montado com pedaços de vários corpos.\n\nA pergunta: em que se fundamentam as ideias de soberania dos dois textos?",
        "Os dois discutem **de onde vem e o que torna válido o poder soberano**. Hobbes explica como a soberania é adquirida (por força ou por acordo); Rousseau defende que ela é indivisível, porque expressa a vontade geral do povo. O fundamento comum é a **atribuição da legitimidade do poder**. Resposta **B**.",
        {"A": "Para os contratualistas, a soberania nasce de um pacto, não de roubar a autonomia de alguém. Mesmo em Hobbes, a submissão é aceita em troca de proteção.",
         "C": "Nenhum dos textos liga o poder à riqueza.",
         "D": "O exemplo do pai em Hobbes não é determinismo biológico; é uma forma de aquisição pela força.",
         "E": "Os contratualistas rompem com a ideia de que o rei governa por vontade divina."},
        "**Contratualismo** = o poder político nasce de um **acordo** entre as pessoas, e não de Deus ou da natureza. A pergunta central desses autores é: **o que torna o poder legítimo?**",
        [rec("ass51", "correta", "Plataforma Assaad"), rec("desc51", "E", "Descomplica"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(FIL, FCOMP, "Filosofia política", "Contratualismo: soberania e legitimidade em Hobbes e Rousseau"),
         cl(FIL, FCOMP, "Filosofia moderna", "Leviatã e O contrato social")],
        "**Objetivo:** identificar o problema comum a dois autores contratualistas.\n\n**O que facilita:** o enunciado já avisa que são contratualistas.\n\n**O que dificulta:** os textos tratam de aspectos diferentes (Hobbes: modos de aquisição; Rousseau: indivisibilidade); é preciso abstrair o ponto comum.",
        "Monte um quadro Hobbes × Locke × Rousseau: estado de natureza, motivo do contrato, quem é o soberano. Depois, peça que a turma localize os dois textos da questão no quadro.",
        "Discussões sobre a legitimidade de governos (eleições contestadas, golpes, referendos) aparecem com frequência no noticiário e retomam a pergunta dos contratualistas.",
        recp("ass51", "tm_ch"),
        (ASS.format(p=85554), DESC.format(s=SLUG[51]))),
    "52": mc(
        "O texto, de uma revista de direito constitucional, conta que só em 1825 (Inglaterra) e 1864 (França) as **coalizões de trabalhadores** deixaram de ser crime, embora a greve ainda fosse delito. Com a Revolução Industrial surgem os **sindicatos** e o debate sobre a greve. E conclui: \"A luta do movimento operário desempenhou um papel fundamental na **exigência de uma maior abrangência e efetividade dos direitos**\".\n\nA pergunta: que iniciativa o texto atribui ao movimento operário?",
        "Os trabalhadores se organizaram, mesmo quando isso era crime, e pressionaram para que direitos existissem de verdade e valessem para mais gente. É o que se chama de **conquistas sociais** (direito de greve, limite de jornada, salário). Resposta **E**.",
        {"A": "A previdência é um exemplo de direito social, mas o texto não fala dela.",
         "B": "O movimento operário lutava por **condições** de trabalho, não por mais atividades remuneradas.",
         "C": "Flexibilizar leis trabalhistas é o oposto do que o movimento operário buscava.",
         "D": "As corporações de ofício são da Idade Média, muito antes do movimento operário."},
        "Leia a **última frase** do texto: ela costuma trazer a conclusão. \"Exigência de maior abrangência e efetividade dos direitos\" = conquista de direitos sociais.",
        [rec("ot52", "correta", "O Tempo"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(HIS, PROD, "Revolução Industrial", "Movimento operário, sindicatos e direito de greve"),
         cl(SOC, SCOMP, "Trabalho e sociedade", "Conquista de direitos sociais pela organização dos trabalhadores")],
        "**Objetivo:** identificar o papel histórico do movimento operário na ampliação de direitos.\n\n**O que facilita:** a frase final do texto.\n\n**O que dificulta:** A traz um direito social específico que pode parecer certo, mas não aparece no texto.",
        "Peça que a turma liste direitos que estão na carteira de trabalho (férias, 13º, jornada de 8 horas) e pesquise quando e como cada um foi conquistado. Relacione com greves históricas, como a de 1917 em São Paulo.",
        "O direito de greve está garantido na Constituição de 1988 (art. 9º). Novas formas de trabalho, como o trabalho por aplicativos, reacendem o debate sobre organização dos trabalhadores e direitos.",
        recp("ot52", "tm_ch"),
        (OT.format(n=52), TMH)),
    "53": mc(
        "O texto, da revista *Pesquisa FAPESP*, fala do problema das **placas solares que chegam ao fim da vida útil** (25 a 30 anos). Na Europa, como na Alemanha, que adotou a energia solar nos anos 1990, muitos módulos já viraram sucata. Eles têm vidro e alumínio (quase 90%), metais valiosos (prata, cobre) e também substâncias **poluentes** (chumbo, polímeros). No Brasil, onde a energia solar cresceu nos anos 2010, a questão vai aumentar.\n\nA pergunta: a preocupação do texto é marcada por qual contradição?",
        "A energia solar é apresentada como **sustentável**, porque não emite gases de efeito estufa na geração. Mas, no fim da vida útil, os painéis viram **lixo com materiais poluentes**. A contradição é entre o **discurso de sustentabilidade e a geração de impactos ambientais**. Resposta **D**.",
        {"A": "O texto não fala de estagnação do mercado; ao contrário, a energia solar cresce.",
         "B": "A economia circular seria uma solução (reaproveitar materiais), e o texto não fala em falta de recursos naturais.",
         "C": "Coleta seletiva e campanhas ecológicas não são contraditórias entre si nem aparecem no texto.",
         "E": "Inovação e investimento industrial não aparecem como polos opostos."},
        "Para achar uma **contradição**, procure dois lados que \"brigam\": aqui, uma tecnologia \"limpa\" que gera um resíduo \"sujo\".",
        [rec("desc53", "correta", "Descomplica"), rec("tm_ch", "analise", "Toda Matéria")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Descarte de painéis solares e resíduos eletrônicos"),
         cl(GEO, "Geografia: conceitos e população (complemento)", "Fontes de energia e matriz energética", "Energia solar fotovoltaica: vantagens e impactos")],
        "**Objetivo:** identificar uma contradição socioambiental ligada às energias renováveis.\n\n**O que facilita:** o texto apresenta a energia solar e, em seguida, os poluentes dos painéis.\n\n**O que dificulta:** B usa um conceito correto (economia circular), mas o relaciona a uma ideia que o texto não traz.",
        "Peça que a turma pesquise quanto tempo dura um painel solar, uma bateria de celular e uma lâmpada de LED, e o que acontece com eles depois. Discuta a ideia de \"ciclo de vida\" de um produto.",
        "O Brasil está entre os países que mais instalaram energia solar nos últimos anos. A Política Nacional de Resíduos Sólidos prevê a logística reversa, que obriga fabricantes a cuidar do descarte de alguns produtos.",
        recp("desc53", "tm_ch"),
        (DESC.format(s=SLUG[53]), TMH)),
    "54": mc(
        "Dois textos. No **Texto 1**, Hannah Arendt cita Brecht, autor de uma sátira à ascensão de Hitler: \"os grandes criminosos políticos têm de ser expostos [...] especialmente pelo **ridículo**\". Para Brecht, eles não são \"grandes homens\", e sim autores de grandes crimes. No **Texto 2**, o autor comenta o filme ***O grande ditador*** (1940), em que **Chaplin satiriza Hitler** no campo do espetáculo, o mesmo campo que o nazismo usava para propaganda.\n\nA pergunta: que implicação ética tem a ridicularização nessas situações?",
        "Rir do ditador **desmonta a imagem de grandeza** que ele constrói para si. O ridículo mostra que o poder não o torna admirável e expõe seus crimes ao julgamento do público. A sátira serve para **potencializar a reprovação social da conduta de autoridades**. Resposta **D**.",
        {"A": "A questão não trata da liberdade criativa da indústria do entretenimento.",
         "B": "Benjamin é citado, mas a sátira de Chaplin não é exemplo de degradação cultural; é uma resposta política.",
         "C": "Não há relação com inclusão econômica.",
         "E": "O alvo da sátira é o ditador nazista, não a ideologia capitalista."},
        "**Sátira** é o humor usado para criticar. Quando o alvo é alguém poderoso, o riso funciona como uma forma de **julgamento público**.",
        [rec("ot54", "correta", "O Tempo"), rec("desc54", "analise", "Descomplica")],
        [cl(FIL, FCOMP, "Ética e moral", "Sátira e reprovação pública de autoridades"),
         cl(FIL, FCOMP, "Filosofia contemporânea", "Arendt, Brecht e Benjamin sobre política e arte")],
        "**Objetivo:** reconhecer a dimensão ética e política da sátira.\n\n**O que facilita:** a frase de Brecht explica a função do ridículo.\n\n**O que dificulta:** B e E usam vocabulário da teoria crítica (Benjamin, capitalismo), que pode parecer sofisticado, mas não responde à pergunta.",
        "Exiba o discurso final de *O grande ditador* e a cena do globo. Discuta: por que um ditador teria medo de ser ridicularizado? Depois, relacione com charges políticas atuais e com a liberdade de expressão.",
        "Em vários países, humoristas e cartunistas que satirizam governantes sofrem censura ou processos. O tema se liga à defesa da liberdade de expressão como base da democracia.",
        recp("ot54", "desc54"),
        (OT.format(n=54), DESC.format(s=SLUG[54]))),
    "55": mc(
        "O texto é de um dossiê sobre a **Terra Indígena Raposa Serra do Sol** (Roraima): \"Após dezenove anos da demarcação, nossa terra foi homologada e sua constitucionalidade, confirmada. **A terra, para nós, é o bem maior, nossa mãe** que nos acolhe, alimenta, fortalece\". A foto mostra indígenas erguendo uma cruz de madeira com a inscrição \"**30 anos de lutas**\" e as datas de demarcação (1998), homologação e registro (2005) e a extensão do território.\n\nA pergunta: que argumentação a articulação entre texto e imagem reforça?",
        "O texto trata a terra como **mãe**, algo ligado à vida e à história do povo, e a imagem registra **décadas de luta** pelo reconhecimento. Juntas, as informações mostram que o direito à terra vem da **ocupação tradicional e da relação ancestral** com ela. Resposta **D**: **ancestralidade do território**.",
        {"A": "A terra não é valorizada pela produtividade do solo, e sim como \"mãe\".",
         "B": "Não se fala de eficiência do trabalho.",
         "C": "Não há menção à qualidade do que se produz.",
         "E": "Extrativismo não aparece no texto nem na imagem."},
        "Em questões sobre terras indígenas, lembre: a Constituição reconhece os direitos sobre as terras que os indígenas **tradicionalmente ocupam**. O argumento é histórico e cultural, não econômico.",
        [rec("ot55", "correta", "O Tempo"), rec("desc55", "analise", "Descomplica")],
        [cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Demarcação da Terra Indígena Raposa Serra do Sol"),
         cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Terra como território ancestral")],
        "**Objetivo:** relacionar texto e imagem num argumento sobre direitos territoriais indígenas.\n\n**O que facilita:** a expressão \"nossa mãe\" e o cartaz \"30 anos de lutas\".\n\n**O que dificulta:** as alternativas econômicas (A, B, C, E) podem atrair quem pensa a terra só como meio de produção.",
        "Leia com a turma o artigo 231 da Constituição. Depois, mostre um mapa das terras indígenas no Brasil e discuta a diferença entre \"terra\" como mercadoria e como território.",
        "O STF confirmou a demarcação contínua da Raposa Serra do Sol em 2009. O debate sobre o \"marco temporal\" para demarcações de terras indígenas segue no Congresso e no STF.",
        recp("ot55", "desc55"),
        (OT.format(n=55), DESC.format(s=SLUG[55]))),
}

salvar(PROVA, F)

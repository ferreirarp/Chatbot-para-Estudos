#!/usr/bin/env python3
"""ENEM 2024, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 46 a 55."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_reaplicacao_D1_CD1"
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
CFIL = "Filosofia: períodos e temas (complemento)"
CSOC = "Sociologia: conceitos e temas (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-1-questao-{n}"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024-ppl-dia-1/"

for n in range(46, 56):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2024 PPL)", MEM.format(n=n), "comentario")
for n in (47, 48, 54):
    novo(f"assaad{n}", f"Questão {n} Enem 2024 PPL: resolução comentada (caderno azul)", ASS.format(n=n), "comentario")
novo("plano_metas", "Plano de Metas", "https://pt.wikipedia.org/wiki/Plano_de_Metas", "wikipedia")
novo("governo_jk", "Governo Juscelino Kubitschek", "https://pt.wikipedia.org/wiki/Governo_Juscelino_Kubitschek", "wikipedia")
novo("duby_cidades", "As cidades medievais de Georges Duby (Revista Diálogos Mediterrânicos)", "https://dialogosmediterranicos.com.br/index.php/RevistaDM/article/download/341/387", "artigo")
novo("rev_industrial", "Revolução Industrial", "https://pt.wikipedia.org/wiki/Revolu%C3%A7%C3%A3o_Industrial", "wikipedia")
novo("industrializacao_be", "Industrialização: fases, tipos e impactos (Brasil Escola)", "https://brasilescola.uol.com.br/geografia/industrializacao-seus-efeitos.htm", "artigo")
novo("valladolid", "Controvérsia de Valladolid", "https://pt.wikipedia.org/wiki/Controv%C3%A9rsia_de_Valladolid", "wikipedia")
novo("industria_cultural_be", "Conceito de indústria cultural em Adorno e Horkheimer (Brasil Escola)", "https://brasilescola.uol.com.br/cultura/industria-cultural.htm", "artigo")
novo("industria_cultural_scielo", "A atualidade da discussão sobre a indústria cultural em Theodor W. Adorno (Trans/Form/Ação, SciELO)", "https://www.scielo.br/j/trans/a/GsymXVvZTDrdFjMqgJz9ngv/?lang=pt", "artigo")
novo("moradia_mppr", "Direito à moradia (Ministério Público do Paraná)", "https://site.mppr.mp.br/meioambiente/Pagina/Direito-Moradia", "artigo")
novo("gps_be", "GPS - Sistema de Posicionamento Global (Brasil Escola)", "https://brasilescola.uol.com.br/geografia/gpssistema-posicionamento-global.htm", "artigo")
novo("ubuntu", "Ubuntu (filosofia)", "https://pt.wikipedia.org/wiki/Ubuntu_(filosofia)", "wikipedia")
novo("ubuntu_geledes", "Ubuntu: a filosofia africana que nutre o conceito de humanidade (Geledés)", "https://www.geledes.org.br/ubuntu-filosofia-africana-conceito-de-humanidade-em-sua-essencia/", "artigo")
novo("mattos_folha", "O negacionismo como erudição, de Hebe Mattos (Folha de S.Paulo)", "https://www1.folha.uol.com.br/opiniao/2021/10/o-negacionismo-como-erudicao.shtml", "artigo")
novo("adorno_auschwitz", "Adorno, Auschwitz e a esperança na educação (Revista USP)", "https://revistas.usp.br/cefp/article/download/165957/158851", "artigo")

F = {
    "46": mc(
        "Trecho do *Correio Braziliense* de 26 de abril de 1960 (dias depois da inauguração de Brasília). Diz que o sertanejo verá nascer **outro Brasil**, não mais o da **palhoça, das febres, da verminose e do analfabetismo**, e sim um país integrado, cuja unidade já estaria viva na nova capital no Planalto Central. Afirma que JK \"despertou\" o território: a região antes \"quase imobilizada\" agora está \"palpitante de vida\".\n\nA pergunta: a mudança de perspectiva sobre a integração nacional relaciona o quê?",
        "O texto contrapõe duas **paisagens**: o sertão parado e pobre (palhoça, doenças) e a região que \"palpita de vida\" com a nova capital. Essa transformação é atribuída ao projeto de JK de **desenvolver e integrar o interior**, o **desenvolvimentismo** (Plano de Metas, \"50 anos em 5\", interiorização com Brasília). Resposta **B**: elementos paisagísticos e desenvolvimentismo.",
        {"A": "É um texto de jornal, não correspondência oficial; e o entusiasmo está ligado ao desenvolvimento, não a um patriotismo genérico.",
         "C": "Não aparecem artefatos regionais nem discussão sobre autonomia dos estados (federalismo).",
         "D": "\"Febres\" e \"verminose\" são imagens do atraso a ser superado, não relatórios médicos. E o foco é a integração do território, não a indústria.",
         "E": "Não há mensagens do Congresso, e o governo JK não era socialista: apoiava-se no capital privado e estrangeiro."},
        "Brasília (1960) = símbolo do **desenvolvimentismo** de JK: interiorização, estradas, integração nacional. Ligue o texto ao projeto do governo da época.",
        [rec("plano_metas", "correta"), rec("governo_jk", "E"), rec("mem46", "analise", "Memorize Vestibular")],
        [cl(HIS, CHIS, "República populista (1945-1964)", "Brasília e o desenvolvimentismo de JK"),
         cl(GEO, ORG, "Formação territorial brasileira", "Interiorização da capital e integração do território")],
        "**Objetivo:** relacionar um discurso da época ao projeto desenvolvimentista de JK.\n\n**O que facilita:** o texto cita Brasília e JK.\n\n**O que dificulta:** a palavra \"paisagísticos\" pode não ser associada às imagens de palhoça e região \"imobilizada\"; D atrai pelas doenças citadas.\n\n**Dados do INEP:** habilidade H26; dificuldade mediana (nota 642).",
        "Mostre fotos do Planalto Central antes e depois da construção de Brasília e mapas das rodovias abertas no período (Belém-Brasília). Discuta: quem foi integrado e quem ficou de fora? Quem eram os candangos?",
        "Brasília completou 60 anos em 2020; o debate sobre desigualdades regionais e sobre a ocupação do Centro-Oeste pelo agronegócio continua ligado ao projeto de interiorização.",
        recp("plano_metas", "governo_jk"),
        (MEM.format(n=46), "https://pt.wikipedia.org/wiki/Plano_de_Metas")),
    "47": mc(
        "Trecho de Georges Duby, historiador francês (*O tempo das catedrais*). Ele diz que a arte urbana das **catedrais** \"extraiu dos campos vizinhos o principal alimento de seu crescimento\": foram desmatadores, plantadores, construtores de valas e diques, numa grande **expansão produtiva**, que permitiram erguê-las. As próprias catedrais mostram isso: bois de trabalho esculpidos nas torres de Laon, ramos de videira nos capitéis, os trabalhos do campo nas fachadas de Amiens e Paris. Conclui: o monumento \"é o fruto do campo\".\n\nA pergunta: o patrimônio artístico urbano medieval está relacionado a quê?",
        "Duby é direto: o crescimento das cidades e das catedrais (séculos XI a XIII) foi alimentado pelo **excedente agrícola**. A expansão das terras cultivadas e o trabalho de camponeses geraram a riqueza que financiou as obras, e as esculturas homenageiam esse trabalho. Resposta **C**: cultura agropecuária.",
        {"A": "Senhores feudais não aparecem; o texto homenageia os trabalhadores do campo.",
         "B": "É a armadilha \"catedral = Igreja\". Mas o texto não fala de monges: fala de camponeses, vinhateiros e desmatadores.",
         "D": "As feiras foram importantes no renascimento comercial, mas não aparecem no texto; o \"alimento\" vem dos campos vizinhos.",
         "E": "Não há menção a manufaturas; o texto aponta o campo, não a produção urbana."},
        "Leia o texto antes de usar o que você já sabe sobre o tema. Aqui, a frase \"ele é o fruto do campo\" decide a questão.",
        [rec("duby_cidades", "enunciado"), rec("assaad47", "B", "Plataforma Assaad"), rec("mem47", "analise", "Memorize Vestibular")],
        [cl(HIS, CHIS, "Idade Média", "Expansão agrícola e construção das catedrais góticas (séculos XI-XIII)"),
         cl(HIS, PROD, "Diferentes formas de organização da produção", "Excedente agrícola e renascimento urbano medieval")],
        "**Objetivo:** relacionar a arte urbana medieval à base econômica agrária.\n\n**O que facilita:** o texto repete a ideia do campo várias vezes.\n\n**O que dificulta:** B e D usam conhecimentos corretos sobre a Idade Média que não estão no texto.\n\n**Dados do INEP:** habilidade H5; difícil (nota 668).",
        "Mostre imagens de capitéis e fachadas góticas com cenas de trabalho agrícola (calendários dos meses). Peça que os alunos identifiquem as atividades e relacionem com a expansão agrícola medieval (arado, rotação de culturas).",
        "O incêndio da Catedral de Notre-Dame de Paris (2019) e sua reabertura em dezembro de 2024 reacenderam o interesse pelas técnicas e pela história das catedrais góticas.",
        recp("duby_cidades", "assaad47"),
        (MEM.format(n=47), ASS.format(n=47), "https://dialogosmediterranicos.com.br/index.php/RevistaDM/article/download/341/387")),
    "48": mc(
        "Trecho de Élisée Reclus, geógrafo francês (*O homem e a terra*). O carvão mineral era tão vantajoso para a indústria que as fábricas se agruparam em torno das **bacias de carvão** (hulha). No início do século XX, as **cidades industriais se espremiam** perto das minas, com a população **amontoada em multidões densas**, sobre solo enegrecido e sob céu cheio de fuligem.\n\nA pergunta: que mudança na produção do espaço aconteceu nesse contexto?",
        "Fábricas atraem trabalhadores; trabalhadores se concentram em cidades que crescem rapidamente ao redor das minas. O texto descreve **cidades densas e superlotadas**: é a **intensificação da urbanização** provocada pela industrialização. Resposta **E**.",
        {"A": "A era do carvão foi justamente a da **expansão** das ferrovias, que transportavam carvão e mercadorias.",
         "B": "O texto descreve degradação ambiental (solo enegrecido, céu de fuligem), não proteção; reservas ambientais não fazem parte desse contexto.",
         "C": "O texto diz o contrário: \"multidões densas\".",
         "D": "Navegação não é mencionada."},
        "Indústria + concentração de trabalhadores = **urbanização**. Quando o texto fala em \"multidões densas\" em cidades industriais, é disso que se trata.",
        [rec("rev_industrial", "enunciado"), rec("industrializacao_be", "correta"), rec("assaad48", "analise", "Plataforma Assaad"), rec("mem48", "analise", "Memorize Vestibular")],
        [cl(GEO, PROD, "Revolução Industrial", "Bacias carboníferas e concentração urbana na Europa industrial"),
         cl(GEO, ORG, "Vida urbana", "Urbanização acelerada e degradação das cidades industriais")],
        "**Objetivo:** relacionar industrialização e urbanização.\n\n**O que facilita:** o texto descreve a densidade das cidades.\n\n**O que dificulta:** pouco; B atrai pela poluição descrita.\n\n**Dados do INEP:** habilidade H29; fácil (nota 556).",
        "Mostre um mapa das antigas regiões carboníferas europeias (Ruhr, norte da Inglaterra) e fotos de cidades operárias do século XIX. Compare com cidades brasileiras que cresceram em torno de indústrias ou minas.",
        "Muitas antigas regiões de carvão da Europa passam hoje por reconversão econômica com o fechamento de minas e a transição energética.",
        recp("rev_industrial", "industrializacao_be"),
        (MEM.format(n=48), ASS.format(n=48), "https://pt.wikipedia.org/wiki/Revolu%C3%A7%C3%A3o_Industrial")),
    "49": mc(
        "Trecho sobre o debate entre **Sepúlveda** e **Las Casas** no século XVI. Sepúlveda usa uma crônica das Índias para provar que os indígenas viviam na **barbárie**, como seres \"infra-humanos\", e justificar a guerra contra eles. Las Casas escreve outro tratado para provar o contrário: o indígena é um homem como os outros, **superior até em muitos aspectos**.\n\nA pergunta: o que as duas narrativas, apesar de opostas, expressam?",
        "As duas posições divergem no veredito (inferior × superior), mas usam a **mesma régua**: os valores europeus e cristãos. Sepúlveda condena o indígena por não ser \"civilizado\" à europeia; Las Casas o defende mostrando que ele se aproxima (ou supera) esses mesmos padrões. Nenhum dos dois compreende o indígena **nos termos da cultura dele**. Isso é **etnocentrismo**. Resposta **C**.",
        {"A": "Nenhum dos dois aceita a diversidade como valor em si; ambos julgam o indígena a partir da Europa.",
         "B": "É a armadilha para quem lê só Las Casas. Reconhecer a alteridade seria entender o outro em sua diferença; Las Casas ainda o mede pela régua europeia.",
         "D": "Não há consenso; as posições são opostas.",
         "E": "O debate é interno ao cristianismo europeu; não há convergência com as crenças indígenas."},
        "Quando a pergunta pede o que **duas posições opostas** têm em comum, procure o **pressuposto** que as duas compartilham, não o que as separa.",
        [rec("valladolid", "enunciado"), rec("mem49", "analise", "Memorize Vestibular")],
        [cl(HIS, DIV, "A Conquista da América", "Debate de Valladolid: Sepúlveda, Las Casas e o etnocentrismo"),
         cl(SOC, CSOC, "Cultura, identidade e alteridade", "Etnocentrismo e alteridade no olhar europeu sobre os indígenas")],
        "**Objetivo:** reconhecer o etnocentrismo comum a posições aparentemente opostas.\n\n**O que facilita:** os dois autores são frequentes em livros didáticos.\n\n**O que dificulta:** é preciso ir além da oposição e ver o pressuposto comum; B atrai quem simpatiza com Las Casas.\n\n**Dados do INEP:** habilidade H15; dificuldade mediana (nota 645).",
        "Faça uma simulação do debate de Valladolid (1550-1551) e, ao final, um terceiro grupo representa os indígenas: o que eles diriam sobre ser julgados pelos dois lados? Discuta etnocentrismo e relativismo cultural.",
        "O debate sobre como os povos indígenas são representados em livros, museus e na mídia, e sobre quem tem o direito de falar por eles, segue atual no Brasil.",
        recp("valladolid"),
        (MEM.format(n=49), "https://pt.wikipedia.org/wiki/Controv%C3%A9rsia_de_Valladolid")),
    "50": mc(
        "Texto sobre o festival de **Woodstock** (1969). Foram vendidos cerca de 180 mil ingressos, mas a multidão foi tão grande que os organizadores liberaram a entrada. O público fez a própria música, dividiu comida e conviveu com lama e falta de estrutura, como se fosse \"o ano zero de uma nova civilização\". Mas o evento tinha sido pensado para **dar lucro**, e o **filme** do festival recuperou o dinheiro perdido. A indústria cultural acabou absorvendo a criatividade juvenil do pop rock.\n\nA pergunta: a que se relaciona o caráter contraditório do festival?",
        "A contradição: um evento que simbolizava a **contracultura** e a crítica ao sistema era, ao mesmo tempo, um **negócio**, e terminou transformado em mercadoria (o filme). A indústria cultural transforma até a arte contestadora em produto. Resposta **D**: mercantilização das artes questionadoras.",
        {"A": "Não há censura ou repressão ao pensamento no texto.",
         "B": "Academicismo (regras formais da música erudita) é o oposto do rock da época, e o texto não trata de melodias.",
         "C": "O texto valoriza a ruptura e a criatividade do público; não fala de padrões estéticos rígidos.",
         "E": "O filme é uma **consequência** da lógica de lucro, não o centro da contradição. A alternativa troca o efeito pela causa."},
        "**Indústria cultural** (Adorno e Horkheimer): a arte vira mercadoria, e até a rebeldia pode ser vendida.",
        [rec("industria_cultural_be", "correta"), rec("industria_cultural_scielo", "analise"), rec("mem50", "analise", "Memorize Vestibular")],
        [cl(SOC, CSOC, "Indústria cultural e meios de comunicação", "Woodstock e a absorção da contracultura pela indústria cultural"),
         cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Contracultura dos anos 1960")],
        "**Objetivo:** aplicar o conceito de indústria cultural a um evento histórico.\n\n**O que facilita:** o texto cita a \"indústria cultural\" explicitamente.\n\n**O que dificulta:** E (espetacularização) também é tema da crítica à mídia e pode parecer certo.\n\n**Dados do INEP:** habilidade H21; dificuldade mediana (nota 637).",
        "Peça que os alunos pesquisem um estilo musical que nasceu como contestação (punk, rap, funk) e investiguem como ele foi incorporado pelo mercado. Discuta: a arte perde o caráter crítico quando vende?",
        "Grandes festivais de música são hoje eventos de alto custo, patrocinados por marcas, o que alimenta a discussão sobre a comercialização da cultura jovem.",
        recp("industria_cultural_be", "industria_cultural_scielo"),
        (MEM.format(n=50), "https://brasilescola.uol.com.br/cultura/industria-cultural.htm")),
    "51": mc(
        "Charge de Arionauro. Numa praça, várias pessoas dormem em **barracas improvisadas** de lona, cercadas de lixo; cada uma **sonha com uma casa**. Ao fundo, um outdoor mostra uma família sorridente e a frase: \"**Todo brasileiro tem direito à moradia**\".\n\nA pergunta: o direito social representado exige que medida?",
        "A charge contrapõe o que a lei promete (o outdoor) à realidade (pessoas em situação de rua sonhando com uma casa). O direito em jogo é a **moradia**, um direito social previsto na Constituição. A medida que responde a ele é **ampliar o acesso à habitação** (programas habitacionais, financiamento, regularização). Resposta **C**.",
        {"A": "Trabalhar mais horas não é direito social e não garante moradia.",
         "B": "Trabalho informal não tem proteção social e não resolve a falta de casa.",
         "D": "Alojamentos públicos são soluções provisórias e emergenciais; não garantem o direito à moradia de forma permanente.",
         "E": "Condomínios elitizados atendem quem já tem renda, o contrário de universalizar o direito."},
        "Em charge, compare **o que se diz** (aqui, o outdoor) com **o que se mostra** (as barracas). A crítica está na distância entre os dois.",
        [rec("moradia_mppr", "correta"), rec("mem51", "analise", "Memorize Vestibular")],
        [cl(GEO, ORG, "Vida urbana", "Pessoas em situação de rua e o direito à moradia"),
         cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Direito social à moradia na Constituição")],
        "**Objetivo:** identificar o direito social representado e a política pública adequada.\n\n**O que facilita:** o outdoor nomeia o direito.\n\n**O que dificulta:** quase nada; D pode atrair por parecer uma ação concreta.\n\n**Dados do INEP:** habilidade H25; facílima (nota 523).",
        "Peça que os alunos leiam o artigo 6º da Constituição e listem os direitos sociais. Depois, pesquisem dados de pessoas em situação de rua e de programas habitacionais na própria cidade.",
        "O número de pessoas em situação de rua cresceu no Brasil nos últimos anos, segundo dados do Cadastro Único, e programas habitacionais federais foram retomados a partir de 2023.",
        recp("moradia_mppr"),
        (MEM.format(n=51), "https://site.mppr.mp.br/meioambiente/Pagina/Direito-Moradia")),
    "52": mc(
        "Trecho de artigo da *Revista Brasileira de Geografia* (2019) sobre geodésia. Há três décadas, saber a **posição geográfica** de um ponto exigia especialistas, equipamentos sofisticados e dias ou meses de medição. Hoje, qualquer pessoa com um **smartphone** obtém essa posição em segundos.\n\nA pergunta: que consequência essa mudança trouxe para a oferta de serviços?",
        "A localização instantânea (GPS e sistemas parecidos) no celular de todo mundo tornou possíveis serviços que dependem de saber **onde estão** passageiros, motoristas e entregadores em tempo real. O exemplo mais claro são os **aplicativos de mobilidade** (transporte, mapas, entregas). Resposta **D**.",
        {"A": "A indústria da beleza não depende de localização por satélite.",
         "B": "O texto fala de **democratização** do acesso, o contrário de concentração.",
         "C": "O GPS popular espalhou a tecnologia; não centralizou a segurança.",
         "E": "Entretenimento digital depende de internet, não do posicionamento geográfico."},
        "Pergunte: **que serviço só existe se o celular souber onde você está?** Essa é a consequência direta da localização instantânea.",
        [rec("gps_be", "correta"), rec("mem52", "analise", "Memorize Vestibular")],
        [cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "GPS no smartphone e aplicativos de mobilidade"),
         cl(GEO, "Representação espacial", "Projeções cartográficas", "Geodésia e obtenção de coordenadas geográficas")],
        "**Objetivo:** relacionar uma inovação tecnológica a mudanças nos serviços.\n\n**O que facilita:** os aplicativos de transporte fazem parte do cotidiano.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H17; classificada como \"para não zerar\" (nota 404), a mais fácil desta parte da prova.",
        "Peça que os alunos listem os aplicativos do celular que usam localização e o que cada um faz com ela. Discuta também o outro lado: privacidade e uso dos dados de localização.",
        "O trabalho por aplicativos de transporte e entrega envolve milhões de brasileiros, e a regulamentação desse trabalho está em debate no Congresso.",
        recp("gps_be"),
        (MEM.format(n=52), "https://brasilescola.uol.com.br/geografia/gpssistema-posicionamento-global.htm")),
    "53": mc(
        "Texto sobre **Ubuntu**, filosofia do sul da África. É um sistema de crenças e uma **ética coletiva**: uma forma de conhecer e de ser **em comunidade**, mais vivida no cotidiano do que abstrata. Resume-se num provérbio: \"**uma pessoa é uma pessoa por meio de seu relacionamento com outros**\".\n\nA pergunta: por que essa perspectiva contrasta com a ética da tradição eurocêntrica?",
        "Boa parte da ética europeia moderna parte do **indivíduo**: um sujeito racional, autônomo, que decide sozinho o que é certo. O Ubuntu parte do contrário: a pessoa **só se torna pessoa na relação** com os outros. O valor central são os **vínculos entre sujeitos** (intersubjetividade). Resposta **E**.",
        {"A": "O Ubuntu não fala de padrões fixos de identidade; a identidade se constrói na relação.",
         "B": "A liberdade individual é um eixo da tradição europeia moderna, não o centro do Ubuntu.",
         "C": "É o oposto: individualidade é justamente o que o Ubuntu relativiza.",
         "D": "A razão autônoma é marca da tradição eurocêntrica (com a qual o Ubuntu contrasta), não do Ubuntu."},
        "Em questões de contraste, identifique **os dois polos**. Aqui: indivíduo (Europa) × comunidade e relação (Ubuntu).",
        [rec("ubuntu", "enunciado"), rec("ubuntu_geledes", "correta"), rec("mem53", "analise", "Memorize Vestibular")],
        [cl(FIL, CFIL, "Ética e moral", "Ubuntu: ética comunitária africana e intersubjetividade"),
         cl(HIS, DIV, "História cultural dos povos africanos", "Filosofia africana do sul do continente")],
        "**Objetivo:** comparar a ética comunitária africana com a ética individualista da tradição europeia.\n\n**O que facilita:** o provérbio final resume a ideia.\n\n**O que dificulta:** a palavra \"intersubjetividade\" pode ser desconhecida; A e B citam temas próximos.\n\n**Dados do INEP:** habilidade H23; dificuldade mediana (nota 626).",
        "Discuta o provérbio com a turma: dê exemplos de como nos tornamos quem somos graças aos outros. Ligue ao ensino de história e cultura africana (Lei 10.639/2003) e ao uso do Ubuntu por Nelson Mandela e Desmond Tutu na África do Sul pós-apartheid.",
        "O conceito de Ubuntu ganhou visibilidade mundial com a Comissão da Verdade e Reconciliação da África do Sul e hoje aparece em debates sobre educação, justiça restaurativa e até em nomes de softwares.",
        recp("ubuntu", "ubuntu_geledes"),
        (MEM.format(n=53), "https://pt.wikipedia.org/wiki/Ubuntu_(filosofia)", "https://www.geledes.org.br/ubuntu-filosofia-africana-conceito-de-humanidade-em-sua-essencia/")),
    "54": mc(
        "Dois artigos de opinião da *Folha*.\n\n- **Texto I (Demétrio Magnoli):** a imagem \"fazendeiro branco, escravo negro\" seria uma ilusão; a escravidão moderna teria sido um sistema **econômico**, não de dominação racial, já que em toda a história \"gente de todas as cores escravizou gente de todas as cores\".\n- **Texto II (Hebe Mattos):** há consenso de que o **racismo estrutural** nas Américas é consequência da **escravidão atlântica**. No Brasil, o racismo entrou na própria língua (tráfico \"negreiro\", pessoas \"de cor\"), e os não brancos livres continuavam **racializados** mesmo quando enriqueciam ou até tinham escravos.\n\nA pergunta: em que se baseia a crítica do Texto II ao Texto I?",
        "Magnoli generaliza: escravidão sempre existiu, com todas as cores. Mattos responde com um **processo histórico específico**: a escravidão atlântica escravizou **africanos** e criou uma marca racial que permaneceu (na língua, no tratamento social). Ou seja, ela mostra que a relação entre escravidão e raça tem **história**: foi construída num tempo e lugar concretos. Resposta **A**: historicidade étnica.",
        {"B": "O debate é historiográfico, sobre fatos e processos, não sobre verdades filosóficas.",
         "C": "Mattos destaca a **especificidade** da escravidão atlântica, não semelhanças culturais.",
         "D": "Ela não argumenta com culpa moral; argumenta com o processo histórico.",
         "E": "Território e patrimônio não são o centro do argumento."},
        "Quando a pergunta pede **em que se baseia** um argumento, identifique o **tipo de prova** usada (histórica, ética, filosófica...), não só a opinião.",
        [rec("mattos_folha", "enunciado"), rec("assaad54", "analise", "Plataforma Assaad"), rec("mem54", "analise", "Memorize Vestibular")],
        [cl(HIS, CHIS, "Historiografia e fontes históricas", "Debate historiográfico: escravidão atlântica e racialização"),
         cl(SOC, CSOC, "Relações étnico-raciais", "Racismo estrutural como herança da escravidão")],
        "**Objetivo:** identificar a natureza do argumento num debate historiográfico.\n\n**O que facilita:** o Texto II fala de processo histórico com exemplos claros.\n\n**O que dificulta:** as alternativas são abstratas; é preciso passar do conteúdo do debate para a categoria do argumento.\n\n**Dados do INEP:** habilidade H14; facílima (nota 514).",
        "Leia os dois textos e peça que a turma faça um quadro: tese de cada autor, provas usadas, conclusão. Depois discuta as palavras citadas por Mattos (\"negreiro\", \"de cor\") e outras expressões racistas ainda presentes na língua.",
        "O debate sobre racismo estrutural e sobre reparação histórica aparece em políticas como as cotas raciais, renovadas pela Lei 14.723/2023.",
        recp("mattos_folha", "assaad54"),
        (MEM.format(n=54), "https://www1.folha.uol.com.br/opiniao/2021/10/o-negacionismo-como-erudicao.shtml")),
    "55": mc(
        "Trecho de Theodor Adorno (*Educação e emancipação*). Ele define **barbárie** como o fato de que, vivendo na civilização de **mais alto desenvolvimento tecnológico**, as pessoas estejam \"atrasadas de modo disforme\" em relação a ela, tomadas por agressividade primitiva, ódio e **impulso de destruição**, o que ameaça fazer a civilização explodir.\n\nO enunciado liga o trecho à crise da Segunda Guerra Mundial e pergunta: que condição torna possível a barbarização?",
        "O paradoxo de Adorno: **técnica avançada** + **comportamento bárbaro**. Para ele e Horkheimer, a razão moderna virou **razão instrumental**: sabe calcular os meios mais eficientes (fábricas, trens, câmaras de gás), mas não pergunta se os fins são humanos. Quando a razão só serve para fazer funcionar, ela se **obscurece** e abre espaço para a barbárie (Auschwitz é o exemplo que ele usa). Resposta **D**.",
        {"A": "É o distrator mais forte, porque usa vocabulário próximo ao da Escola de Frankfurt; mas o trecho não fala de perda da experiência subjetiva, e sim do contraste entre técnica e destruição.",
         "B": "Etiqueta burguesa não tem relação com o argumento.",
         "C": "A família não aparece no trecho.",
         "E": "É o contrário: o texto parte do **alto** desenvolvimento tecnológico, não do enfraquecimento do progresso."},
        "Escola de Frankfurt: **razão instrumental** = razão que calcula meios sem refletir sobre fins. Técnica avançada não garante civilização.",
        [rec("adorno_auschwitz", "correta"), rec("mem55", "analise", "Memorize Vestibular")],
        [cl(FIL, CFIL, "Filosofia contemporânea", "Adorno: barbárie e razão instrumental após Auschwitz"),
         cl(FIL, CFIL, "Ética e moral", "Educação contra a barbárie")],
        "**Objetivo:** identificar o conceito de razão instrumental como condição da barbárie em Adorno.\n\n**O que facilita:** o contraste técnica × destruição é explícito.\n\n**O que dificulta:** exige conhecer a expressão \"razão instrumental\", que não está no texto; A usa vocabulário filosófico parecido.\n\n**Dados do INEP:** habilidade H11; difícil (nota 656).",
        "Leia com a turma um trecho de \"Educação após Auschwitz\", de Adorno, e discuta: a escola pode evitar a barbárie? Como? Peça exemplos atuais de tecnologia avançada usada para violência.",
        "O uso de tecnologias avançadas (drones, inteligência artificial) em guerras recentes mantém atual a pergunta de Adorno sobre técnica e barbárie.",
        recp("adorno_auschwitz"),
        (MEM.format(n=55), "https://revistas.usp.br/cefp/article/download/165957/158851")),
}

salvar(PROVA, F)

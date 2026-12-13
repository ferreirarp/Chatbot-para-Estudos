#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 21 a 30 (Ciências Humanas).

Resoluções publicadas registradas em r2016reg_D1_comum.py. Q21, Q22, Q24, Q27, Q29 e Q30, que antes ficaram sem resolução específica, ganharam link na 2ª rodada de buscas (registrado no comum).
Q25 foi descartada do cálculo da nota pelo INEP (não anulada): a ficha segue o gabarito oficial e registra o fato.
"""
from base import cl, mc, salvar
from r2016reg_D1_comum import FIL, GEO, HIS, SOC, PROVA, fontes, inep, nota, recs, recsp

FC = "Filosofia: períodos e temas (complemento)"
HC = "História: períodos e historiografia (complemento)"
SC = "Sociologia: conceitos e temas (complemento)"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"

F = {
    "21": mc(
        "Políbio, historiador grego do século II a.C.: quem seria tão indolente a ponto de não querer saber como e sob que constituição os **romanos conseguiram, em menos de 53 anos, submeter quase todo o mundo habitado ao seu governo** — fato nunca antes ocorrido?\n\nA pergunta: a que experiência Políbio se refere?",
        "Políbio fala da expansão de Roma pelo Mediterrâneo (guerras contra Cartago, conquista da Grécia e da Macedônia) no século II a.C. Submeter outros povos ao próprio governo é **imperialismo**. Resposta **C**: **concretização do desígnio imperialista**.",
        {"A": "O texto fala de conquistas externas, não de camponeses livres (que, aliás, perderam terras com a expansão).",
         "B": "Falanges hoplitas são formações gregas; Roma venceu justamente as falanges macedônicas com suas legiões.",
         "D": "O cristianismo só seria religião oficial de Roma no século IV d.C.",
         "E": "O fim do domínio etrusco ocorreu no século VI a.C., muito antes da época de Políbio."},
        "Releia: \"submeter quase todo o mundo habitado ao seu governo\". Que palavra resume isso?",
        recs(21),
        [cl(HIS, HC, "Grécia e Roma antigas", "Expansão romana e o relato de Políbio"),
         cl(HIS, ORG, "Cidadania e democracia na Antiguidade", "República romana e conquista do Mediterrâneo")],
        "**Objetivo:** situar um texto antigo no seu contexto histórico.\n\n**O que facilita:** o texto descreve a conquista de forma explícita.\n\n**O que dificulta:** quem confunde datas pode marcar D ou E."
        + nota(21, "pelo texto: \"submeter o mundo habitado ao seu governo\" descreve conquista e domínio, isto é, imperialismo",
               "pela cronologia: no século II a.C. Roma vencia Cartago e a Macedônia; D (século IV d.C.) e E (século VI a.C.) estão fora da época, e A e B não tratam de conquista")
        + inep(21),
        "Mostre mapas da expansão romana entre 264 e 146 a.C. e peça que a turma marque os territórios conquistados no período citado por Políbio.",
        "A palavra \"império\" segue usada para grandes potências; discuta com a turma se é adequada para países de hoje.",
        recsp(21),
        fontes(21)),
    "22": mc(
        "Quadrinhos de *Persépolis*, de Marjane Satrapi: \"Essa sou eu, com 10 anos de idade, em 1980\"; a classe de meninas, todas de véu; \"Em 1979 aconteceu uma revolução que depois foi chamada de 'Revolução Islâmica'\" (multidão com punhos erguidos); \"Então veio 1980: o primeiro ano em que o véu se tornou obrigatório nas escolas\".\n\nA pergunta: a memória da autora relaciona o quê?",
        "A sequência liga um fato político (a **Revolução Islâmica** de 1979) a uma mudança no dia a dia (o **véu obrigatório** nas escolas). Resposta **E**: **transformação política e modificação de costumes**.",
        {"A": "Não há greve nem sindicato nos quadrinhos.",
         "B": "A família aparece só no último quadro (a mãe entregando o véu); o foco é a mudança imposta pela revolução.",
         "C": "Há religião, mas não se fala de centralização econômica.",
         "D": "O ambiente é escolar, mas o tema não é desigualdade de renda."},
        "O que aconteceu em 1979? E o que mudou na escola em 1980?",
        recs(22),
        [cl(HIS, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Revolução Islâmica no Irã (1979)"),
         cl(SOC, SC, "Gênero e sexualidade", "Imposição do véu e controle sobre as mulheres")],
        "**Objetivo:** relacionar um processo político a mudanças no cotidiano.\n\n**O que facilita:** as datas e as legendas explicam tudo. Foi das questões mais fáceis da prova, segundo os dados do INEP.\n\n**O que dificulta:** quase nada."
        + nota(22, "pelas legendas: 1979 revolução, 1980 véu obrigatório, ou seja, política seguida de mudança de costume",
               "eliminação: nenhum quadrinho mostra trabalho, renda ou economia (A, C e D), e a família não é o tema (B); sobra E")
        + inep(22),
        "Leia com a turma outras páginas de *Persépolis* e discuta como a história pessoal ajuda a entender um processo histórico.",
        "Os protestos de 2022 no Irã, após a morte de Mahsa Amini, detida por uso \"inadequado\" do véu, mostram que o tema segue atual.",
        recsp(22),
        fontes(22)),
    "23": mc(
        "Texto I, Heráclito (fragmento B91): não se pode banhar duas vezes no mesmo rio; pela intensidade e rapidez da mudança, tudo se dispersa e de novo se reúne. Texto II, Parmênides (fragmento B8): o ser é ingênito e indestrutível, compacto, imóvel, uno, contínuo; como poderia o que é perecer ou gerar-se?\n\nA pergunta: a oposição entre os dois fragmentos se insere no campo de quê?",
        "Heráclito diz que a realidade é **mudança** (devir); Parmênides diz que **o ser** não muda. Os dois discutem **o que é a realidade, o ser**: isso é **ontologia** (estudo do ser). Resposta **C**: **discussões de base ontológica**.",
        {"A": "O pensamento sistemático, com grandes sistemas, viria depois (Platão, Aristóteles).",
         "B": "Os pré-socráticos rompem com o mito; buscam explicações racionais.",
         "D": "Os sofistas (retórica) são posteriores e tratam de persuasão, não do ser.",
         "E": "Parmênides diz justamente que os sentidos enganam; a discussão não é sobre o mundo sensível."},
        "Os dois filósofos discordam sobre o quê: como convencer pessoas, ou o que a realidade é?",
        recs(23),
        [cl(FIL, FC, "Filosofia antiga", "Heráclito x Parmênides: devir e ser"),
         cl(FIL, FC, "Teoria do conhecimento", "Ontologia: o estudo do ser")],
        "**Objetivo:** reconhecer a ontologia como tema dos pré-socráticos.\n\n**O que facilita:** saber o que significa \"ontologia\".\n\n**O que dificulta:** o termo técnico; foi uma das questões mais difíceis da prova, segundo os dados do INEP. E atrai quem associa Heráclito ao rio que se vê."
        + nota(23) + inep(23),
        "Faça um debate: metade da turma defende Heráclito (tudo muda), metade defende Parmênides (o ser não muda). Use exemplos do cotidiano.",
        "A frase \"ninguém se banha duas vezes no mesmo rio\" é muito citada em autoajuda e publicidade, em geral sem o debate filosófico de origem.",
        recsp(23),
        fontes(23)),
    "24": mc(
        "Iris Young: a **democracia deliberativa** diz que as partes do conflito devem deliberar e, por argumentação razoável, chegar a um **acordo** satisfatório para todos. A **democracia ativista** desconfia disso, porque as desigualdades estruturais fazem a deliberação favorecer os mais poderosos; recomenda que quem busca justiça faça **oposição crítica**, em vez de buscar acordo com quem se beneficia das estruturas de poder.\n\nA pergunta: o que cada concepção trata como imprescindível, respectivamente?",
        "Deliberativa: chegar a um **acordo** (consenso). Ativista: **oposição crítica**, isto é, a mobilização de quem está em desvantagem (as minorias) contra as estruturas de poder. Resposta **C**: **a obtenção do consenso e a mobilização das minorias**.",
        {"A": "A deliberativa busca acordo de todos, não decisão da maioria; e a ativista não fala em uniformizar direitos.",
         "B": "Eleições não são o foco, e a ativista não é anarquista: ela atua por oposição crítica dentro da democracia.",
         "D": "A deliberativa busca participação ampla, não fragmentada.",
         "E": "A ordem está trocada: resistência é da ativista, não da deliberativa."},
        "Grife no texto a palavra-chave de cada lado: \"acordo\" e \"oposição crítica\". Qual alternativa traz as duas na ordem certa?",
        recs(24),
        [cl(SOC, SC, "Poder, Estado e cidadania", "Democracia deliberativa x democracia ativista"),
         cl(FIL, FC, "Filosofia política", "Consenso, conflito e justiça na teoria democrática")],
        "**Objetivo:** comparar duas concepções de democracia.\n\n**O que facilita:** o texto define cada uma claramente.\n\n**O que dificulta:** a palavra \"respectivamente\" exige atenção à ordem."
        + nota(24, "palavras-chave: deliberativa = \"chegar a um acordo\" (consenso); ativista = \"oposição crítica\" de quem quer mais justiça (mobilização dos desfavorecidos)",
               "eliminação: A, B, D e E atribuem à deliberativa algo que não é acordo (maioria, eleições, fragmentação, resistência); só C começa por consenso")
        + inep(24),
        "Proponha uma situação da escola (uso do pátio, regras do celular) e peça que dois grupos a resolvam: um por deliberação, outro por oposição crítica. Compare os resultados.",
        "Movimentos estudantis e coletivos que ocupam espaços públicos costumam ser analisados à luz dessa tensão entre negociar e protestar.",
        recsp(24),
        fontes(24)),
    "25": mc(
        "Hans Jonas, *O princípio responsabilidade*: a promessa da tecnologia moderna virou ameaça. Concebida para a felicidade humana, a submissão da natureza, que agora se estende à própria natureza do homem, trouxe o maior desafio já posto ao ser humano por sua própria ação. A alta tecnologia é, para a ética, \"uma terra de ninguém\".\n\nA pergunta: as implicações éticas do texto pedem um novo padrão de comportamento cujo objetivo é garantir o quê?",
        "Jonas propõe uma ética da **responsabilidade** que olha para o futuro: como a técnica pode destruir as condições de vida, devemos agir de modo que a vida humana continue possível depois de nós. O objetivo é garantir a **sobrevivência das gerações futuras**. Resposta **B**.",
        {"A": "Jonas critica justamente o foco só na escolha individual imediata; pede responsabilidade coletiva.",
         "C": "O texto não fala de políticas liberais; a crítica é à técnica sem limites.",
         "D": "Diversidade étnica não é o tema do texto.",
         "E": "Inclusão social é importante, mas o texto trata da ameaça da técnica à natureza e ao próprio ser humano."},
        "Se a técnica ameaça a natureza e o próprio ser humano, quem mais pode ser prejudicado: quem vive hoje ou quem ainda vai nascer?",
        recs(25),
        [cl(FIL, FC, "Ética e moral", "Hans Jonas: princípio responsabilidade e gerações futuras"),
         cl(SOC, SC, "Ciência, tecnologia e sociedade", "Riscos da técnica moderna")],
        "**Objetivo:** reconhecer a ética da responsabilidade de Hans Jonas.\n\n**O que facilita:** a ideia de ameaça à própria existência humana.\n\n**O que dificulta:** o vocabulário (\"práxis\", \"sobremedida\").\n\n**Atenção:** esta questão **não foi anulada** (o gabarito oficial é B), mas foi **descartada do cálculo da nota** pelo INEP; o motivo está registrado abaixo, nos dados do INEP. Os dados do INEP não trazem nível de dificuldade nem nota equivalente para ela."
        + nota(25) + inep(25),
        "Relacione o texto ao conceito de desenvolvimento sustentável (Relatório Brundtland, 1987): atender às necessidades do presente sem comprometer as gerações futuras.",
        "Debates sobre inteligência artificial e edição genética retomam a pergunta de Jonas: quem responde pelos riscos de uma técnica para as próximas gerações?",
        recsp(25),
        fontes(25)),
    "26": mc(
        "Texto I: imagem de **São Benedito**, santo negro, segurando o Menino Jesus. Texto II: os santos foram aliados da Igreja para atrair devotos, pois eram obedientes a Deus e ao clero. Contando a vida dos santos, a Igreja ensinava o que devia ser imitado por escravizados, que traziam crenças muito diferentes da fé católica.\n\nA pergunta: depois ressignificados em irmandades e no contato com outra matriz religiosa, o ícone e a prática do texto estavam ligados, desde o século XVII, a um esforço da Igreja para fazer o quê?",
        "O texto diz que a Igreja usava a vida dos santos (inclusive santos negros, como São Benedito) para ensinar a fé católica aos escravizados. O objetivo era **cristianizar a população afro-brasileira**. Resposta **B**.",
        {"A": "As irmandades de pretos eram toleradas e até incentivadas pela Igreja; não se buscava reduzi-las.",
         "C": "O texto não fala de tirar bens dos cativos.",
         "D": "A Igreja colonial em geral não aceitava negros no clero; recrutar libertos não era o objetivo.",
         "E": "Os santos não respondiam a uma demanda popular; eram usados pela Igreja para converter."},
        "O Texto II diz que a Igreja \"transmitia aos fiéis os ensinamentos que julgava corretos\". Para quem e com que objetivo?",
        recs(26),
        [cl(HIS, DIV, "História cultural dos povos africanos", "Santos negros e irmandades de pretos no Brasil colonial"),
         cl(HIS, HC, "Brasil Colônia", "Catequese dos escravizados e sincretismo religioso")],
        "**Objetivo:** reconhecer a catequese como estratégia de dominação cultural.\n\n**O que facilita:** o Texto II diz isso quase explicitamente. Foi das mais fáceis da prova, segundo os dados do INEP.\n\n**O que dificulta:** o enunciado longo, com \"ressignificados\" e \"matriz religiosa\"."
        + nota(26) + inep(26),
        "Pesquise com a turma as irmandades de Nossa Senhora do Rosário dos Homens Pretos e as festas de São Benedito ainda celebradas no país.",
        "Festas de São Benedito e congadas são reconhecidas em vários estados como patrimônio cultural, mostrando a ressignificação de que fala o enunciado.",
        recsp(26),
        fontes(26)),
    "27": mc(
        "Grimberg: em 1935, o governo brasileiro começou a negar vistos a judeus; no Estado Novo, uma **circular secreta** proibiu vistos a \"pessoas de origem semita\", e a imigração judaica caiu 75% naquele ano. Mesmo assim, muitos judeus entraram ilegalmente durante a guerra, e as deportações em massa não aconteceram.\n\nA pergunta: uma razão para essa política de imigração foi o quê?",
        "Nos anos 1930 o antissemitismo crescia no mundo com o nazismo, e parte da burocracia do Estado Novo (como o próprio governo, que flertou com regimes fascistas antes de 1942) tinha **simpatia pelo projeto totalitário alemão**, que tinha o antissemitismo como base. Resposta **E**.",
        {"A": "O sionismo era o movimento por um Estado judeu na Palestina; não havia \"controle sionista\" sobre a economia brasileira.",
         "B": "A circular atingia até turistas e negociantes, o que mostra motivação étnica, não proteção de empregos.",
         "C": "A restrição era por \"origem semita\" (critério racial), não por religião.",
         "D": "A política não tinha relação com opiniões de líderes árabes."},
        "A circular falava em \"origem semita\" — um critério racial. Que regime europeu da época tinha esse critério como base?",
        recs(27),
        [cl(HIS, HC, "Era Vargas", "Circulares secretas contra a imigração judaica no Estado Novo"),
         cl(HIS, ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Antissemitismo e política imigratória")],
        "**Objetivo:** relacionar política imigratória a ideologias autoritárias da época.\n\n**O que facilita:** o termo \"origem semita\".\n\n**O que dificulta:** B parece razoável para quem desconhece o caráter racial da circular."
        + nota(27, "pelo texto: o critério era \"origem semita\" e incluía turistas, logo a motivação era étnica, ligada ao antissemitismo dos regimes totalitários dos anos 1930",
               "eliminação: B não explica a proibição de turistas; C e D não têm base no texto; A usa um termo (sionismo) sem relação com a economia do Brasil; sobra E")
        + inep(27),
        "Conte a história do diplomata Luiz Martins de Souza Dantas, que concedeu vistos a judeus contra as ordens do governo, e discuta ética e obediência.",
        "O debate sobre a acolhida de refugiados continua: o Brasil tem hoje uma Lei de Migração (2017) que trata a migração como direito.",
        recsp(27),
        fontes(27)),
    "28": mc(
        "Diógenes Laércio: **Pirro** afirmava que nada é nobre ou vergonhoso, justo ou injusto; que nada existe do ponto de vista da verdade; que os homens agem segundo a lei e o costume. Viveu de acordo com isso, sem evitar nada, suportando carroças, precipícios e cães, sem deixar nada ao arbítrio dos sentidos.\n\nA pergunta: como o ceticismo se caracteriza, segundo o texto?",
        "Para Pirro, **não há como saber** o que é verdadeiro, justo ou bom; por isso ele suspende o juízo e vive com **indiferença** diante de tudo. Resposta **C**: **defender a indiferença e a impossibilidade de obter alguma certeza**.",
        {"A": "Pirro não despreza as convenções: diz que os homens agem segundo lei e costume, e ele próprio não toma partido.",
         "B": "Buscar o prazer como fim da vida feliz é o epicurismo.",
         "D": "Determinismo e esperança transcendente lembram o estoicismo e a religião, não o ceticismo.",
         "E": "Agir de forma virtuosa para ser \"bom e belo\" é o ideal clássico grego (Sócrates, Platão)."},
        "Se \"nada existe do ponto de vista da verdade\", é possível ter certeza de alguma coisa?",
        recs(28),
        [cl(FIL, FC, "Filosofia antiga", "Ceticismo de Pirro: suspensão do juízo e indiferença"),
         cl(FIL, FC, "Teoria do conhecimento", "Dúvida e impossibilidade da certeza")],
        "**Objetivo:** distinguir o ceticismo das outras escolas helenísticas.\n\n**O que facilita:** a frase \"nada existe do ponto de vista da verdade\".\n\n**O que dificulta:** B, D e E descrevem outras escolas e exigem conhecê-las."
        + nota(28) + inep(28),
        "Monte um quadro com as escolas helenísticas (ceticismo, epicurismo, estoicismo, cinismo) e peça que a turma associe frases a cada uma.",
        "A expressão \"ser cético\" hoje costuma significar desconfiar de algo; compare com o ceticismo radical de Pirro.",
        recsp(28),
        fontes(28)),
    "29": mc(
        "Quinto Jr.: a **função social da cidade** entende o espaço urbano como fruto de regulação social: a cidade deve contemplar **todos os moradores**, não só os que estão no mercado formal. A tradição dos códigos de edificação no Brasil supôs que a cidade não tem divisão entre incluídos e excluídos.\n\nA pergunta: que política contribui para a função social da cidade, nesses moldes?",
        "Se a cidade deve servir a todos, inclusive aos excluídos do mercado formal, a política adequada é levar **serviços públicos de qualidade** (saneamento, saúde, transporte, escola) aos **bairros periféricos**, onde mora essa população. Resposta **A**.",
        {"B": "Centros comerciais em rodovias atendem ao mercado, não à inclusão dos moradores pobres.",
         "C": "Proibir moradias em encostas pode ser medida de segurança, mas sem alternativa apenas expulsa os pobres.",
         "D": "Levar cultura a locais turísticos favorece visitantes e áreas já valorizadas.",
         "E": "Desregulamentar o setor imobiliário entrega as favelas ao mercado, o contrário da função social."},
        "Quem está \"fora do mercado formal\" da cidade? Onde essas pessoas moram? O que falta lá?",
        recs(29),
        [cl(GEO, ORG, "Vida urbana", "Função social da cidade e direito à cidade"),
         cl(SOC, SC, "Desigualdade e estratificação social", "Segregação socioespacial e periferias")],
        "**Objetivo:** aplicar o conceito de função social da cidade.\n\n**O que facilita:** a ideia de \"contemplar todos os moradores\". Foi a questão mais fácil da prova, segundo os dados do INEP.\n\n**O que dificulta:** C pode parecer proteção social."
        + nota(29, "pelo conceito: incluir os que estão fora do mercado formal exige levar serviços públicos aonde eles moram, as periferias",
               "eliminação: B e D favorecem áreas comerciais e turísticas; C e E podem excluir ou entregar ao mercado a população pobre; sobra A")
        + inep(29),
        "Peça que a turma mapeie, no próprio bairro, os serviços públicos que existem e os que faltam, e compare com um bairro central.",
        "O Estatuto da Cidade (Lei 10.257/2001) regulamenta a função social da cidade e da propriedade prevista na Constituição de 1988.",
        recsp(29),
        fontes(29)),
    "30": mc(
        "Texto sobre o Cerrado: o bioma foi considerado um dos 25 **hotspots** de biodiversidade do mundo. Hotspots são \"pontos quentes\" que precisam de mais esforços de conservação, para evitar a extinção de espécies altamente ameaçadas por **ações antrópicas** (humanas).\n\nA pergunta: no Cerrado, a necessidade dessa ação tem como causa o quê?",
        "Desde os anos 1970 o Cerrado é a principal área de **expansão da fronteira agrícola** do Brasil: soja, milho, algodão e pastagens substituíram grande parte da vegetação nativa. Essa é a maior ameaça à sua biodiversidade. Resposta **E**.",
        {"A": "O turismo existe (Chapada dos Veadeiros), mas tem impacto pequeno perto do agronegócio.",
         "B": "Parques ecológicos protegem o bioma; não são causa de ameaça.",
         "C": "Há mineração no Cerrado, mas ela ocupa área muito menor que a agropecuária.",
         "D": "O extrativismo vegetal (pequi, baru) é de baixo impacto e não explica a perda de vegetação."},
        "Que atividade econômica ocupou o Centro-Oeste brasileiro nas últimas décadas?",
        recs(30),
        [cl(GEO, AMB, "Os grandes domínios da vegetação no Brasil e no mundo", "Cerrado como hotspot de biodiversidade"),
         cl(GEO, "Características e transformações das estruturas produtivas", "Produção e transformação dos espaços agrários", "Expansão da fronteira agrícola sobre o Cerrado")],
        "**Objetivo:** identificar a principal causa de desmatamento do Cerrado.\n\n**O que facilita:** saber que o Centro-Oeste é a região do agronegócio.\n\n**O que dificulta:** C pode atrair quem associa degradação a mineração."
        + nota(30, "pelo processo histórico: a ocupação do Cerrado pela soja e pela pecuária desde os anos 1970 removeu boa parte da vegetação nativa",
               "eliminação: B protege o bioma; A, C e D são atividades de impacto localizado, que não explicam a ameaça em escala de bioma; sobra E")
        + inep(30),
        "Mostre imagens de satélite (MapBiomas) do Cerrado em 1985 e hoje e peça que a turma estime a área convertida em lavoura e pasto.",
        "Dados do MapBiomas e do Inpe indicam que o Cerrado passou a ter, em alguns anos recentes, área desmatada maior que a da Amazônia.",
        recsp(30),
        fontes(30)),
}

salvar(PROVA, F)

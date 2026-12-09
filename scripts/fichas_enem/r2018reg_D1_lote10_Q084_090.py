#!/usr/bin/env python3
"""ENEM 2018, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 84 a 90.

As resoluções publicadas (Descomplica, Plataforma Assaad, Projeto Agatha) foram achadas numa rodada posterior
de buscas e entram em recursos e fontes; a análise mantém a conferência por dois caminhos (regra 8, sem_fonte).
"""
from base import cl, mc, rec, recp, salvar
from r2018reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar, sem_fonte

registrar()
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
HPER = "História: períodos e historiografia (complemento)"
FPER = "Filosofia: períodos e temas (complemento)"
SCON = "Sociologia: conceitos e temas (complemento)"

F = {
    "84": mc(
        "Trecho de *O tempo e o vento*, de Erico Verissimo: Rodrigo, fiscal da oposição numa mesa eleitoral, põe o revólver na cintura. Na porta, os **capangas do Trindade** entregam cédulas com os nomes dos candidatos oficiais a todos os eleitores; quase todos as depositam \"docilmente\" na urna. \"Os que se recusavam a isso tinham seus **nomes acintosamente anotados**.\"\n\nA pergunta: que aspecto da vida política da Primeira República o romance tematiza?",
        "Na Primeira República o voto era aberto, e os coronéis controlavam os eleitores com capangas, cédulas prontas e ameaças (o \"voto de cabresto\"). Quem não obedecia ficava marcado. É a **repressão explícita ao exercício de direito** (o direito de votar livremente). Resposta **C**.",
        {"A": "O trecho não fala de analfabetos (que, aliás, não podiam votar pela Constituição de 1891).",
         "B": "A fiscalização existe, mas o que domina a cena é a coação; não há monitoramento legal efetivo.",
         "D": "Não há propaganda: há entrega de cédula sob vigilância de capangas.",
         "E": "Não se fala de operários nem de polícia; quem coage são capangas de um chefe político."},
        "O que acontece com quem não aceita a cédula dos capangas? Isso é voto livre?",
        recs(84),
        [cl(HIS, HPER, "Brasil República (1889-1930)", "Coronelismo e voto de cabresto em O tempo e o vento"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Fraude e coerção eleitoral na Primeira República")],
        "**Objetivo:** reconhecer práticas eleitorais da Primeira República numa obra literária.\n\n**O que facilita:** capangas, revólver e nomes anotados.\n\n**O que dificulta:** quase nada; foi uma questão fácil, segundo os dados do INEP."
        + inep(84)
        + sem_fonte("pela leitura do trecho: capangas impõem a cédula e anotam o nome de quem recusa, o que é coerção aberta sobre o direito de voto",
                    "pelo contexto histórico: o voto aberto da Primeira República permitia o controle dos coronéis (voto de cabresto), que só seria combatido com o voto secreto do Código Eleitoral de 1932", "C", k=84),
        "Explique a expressão \"eleição a bico de pena\" (atas preenchidas à vontade pelos chefes locais) e compare o voto aberto da época com o voto secreto e a urna eletrônica atuais.",
        "A compra de votos e a coação de eleitores ainda são crimes eleitorais investigados pela Justiça Eleitoral em todas as eleições.",
        recsp(84),
        fontes(84)),
    "85": mc(
        "Trecho do historiador Al-Tabari: o califa **Al-Mansur** (754-775) disse: \"Este é o local onde construirei. **Tudo pode chegar aqui pelo Eufrates, o Tigre e uma rede de canais.** Só um lugar como este sustentará o exército e a população geral\". Traçou a cidade, destinou as verbas e assentou o primeiro tijolo \"em nome de Deus\". A cidade era **Bagdá**.\n\nA pergunta: o que orientou a decisão de construir Bagdá nesse local?",
        "O califa escolheu o lugar pelos rios e canais: rotas para trazer mercadorias e alimentos, e terras férteis da Mesopotâmia para sustentar \"o exército e a população\". Assim a capital abássida podia manter o império. Foi a **disponibilidade de rotas e terras férteis como base da dominação política**. Resposta **A**.",
        {"B": "O motivo citado não é a proximidade de populações nem a superioridade militar, mas o abastecimento.",
         "C": "A invocação a Deus é uma fórmula religiosa; a razão da escolha é geográfica.",
         "D": "O texto não fala de fuga nem de conflitos sucessórios.",
         "E": "Os mongóis só tomaram Bagdá em 1258, cinco séculos depois; não eram ameaça em 762."},
        "Releia a justificativa do califa: \"Tudo pode chegar aqui pelo...\". Por que isso importava para governar?",
        recs(85),
        [cl(HIS, HPER, "Idade Média", "Fundação de Bagdá pelo califado abássida"),
         cl(GEO, PROD, "Diferentes formas de organização da produção", "Rios, rotas e terras férteis na escolha de capitais")],
        "**Objetivo:** relacionar a escolha do sítio de uma cidade a fatores geográficos e políticos.\n\n**O que facilita:** o próprio califa explica a escolha.\n\n**O que dificulta:** pouco; foi uma questão fácil, segundo os dados do INEP."
        + inep(85)
        + sem_fonte("pela leitura direta: o califa justifica o local pelos rios e canais que trazem tudo e pela capacidade de sustentar exército e população",
                    "por cronologia e eliminação: a ameaça mongol (E) é do século XIII, e B, C e D não aparecem na justificativa", "A", k=85),
        "Peça que a turma compare a escolha de Bagdá com a de outras capitais (Roma, Paris, Brasília) quanto ao papel dos rios e das rotas.",
        "Bagdá, capital do Iraque, foi centro cultural do mundo islâmico medieval (a Casa da Sabedoria); hoje o Tigre e o Eufrates sofrem com secas e barragens a montante.",
        recsp(85),
        fontes(85)),
    "86": mc(
        "Texto de pesquisadores (Ipea, 2017): a agricultura ecológica e a produção orgânica crescem no mundo e no Brasil, impulsionadas pela demanda por alimentos saudáveis, \"embora [o setor] permaneça **relativamente marginalizado na agenda de prioridades da política agrícola** praticada no país\".\n\nA pergunta: que intervenção do poder público pode reduzir essa marginalização produtiva?",
        "A produção orgânica e agroecológica no Brasil é feita em grande parte pela agricultura familiar, que recebe menos crédito e apoio que o agronegócio exportador. Dar crédito, assistência técnica e compras públicas a esses produtores reduz a marginalização: **subsidiar os cultivos de base familiar**. Resposta **A**.",
        {"B": "Adubos químicos são o oposto da produção orgânica.",
         "C": "Restringir máquinas não ajuda a produção orgânica a crescer; tiraria produtividade.",
         "D": "Controlar a irrigação não tem relação com a marginalização da produção orgânica.",
         "E": "Regulamentar sementes selecionadas tende a favorecer a agricultura convencional, não a agroecológica."},
        "Quem produz a maior parte dos orgânicos no Brasil: grandes fazendas exportadoras ou pequenos agricultores?",
        recs(86),
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Agroecologia, produção orgânica e agricultura familiar"),
         cl(GEO, NAT, "Origem e evolução do conceito de sustentabilidade", "Políticas públicas para a agricultura sustentável")],
        "**Objetivo:** propor uma intervenção pública coerente com um problema descrito.\n\n**O que facilita:** B, C, D e E contradizem a lógica da produção orgânica ou não têm relação com ela.\n\n**O que dificulta:** o texto não cita a agricultura familiar; é conhecimento prévio."
        + inep(86)
        + sem_fonte("pela relação entre produção orgânica e agricultura familiar: quem produz orgânicos é sobretudo o pequeno produtor, e subsídios (crédito, compras públicas) reduzem sua marginalização na política agrícola",
                    "por eliminação: B incentiva insumos químicos, contrários aos orgânicos; C, D e E não atacam a falta de prioridade na política agrícola e em parte favorecem o modelo convencional", "A", k=86),
        "Peça que a turma pesquise o PAA (Programa de Aquisição de Alimentos) e a regra do PNAE que destina parte da merenda escolar à agricultura familiar.",
        "A lei do PNAE exige que ao menos 30% dos recursos da merenda escolar comprem alimentos da agricultura familiar, com prioridade para orgânicos e agroecológicos.",
        recsp(86),
        fontes(86)),
    "87": mc(
        "Anúncio dos anos 1940 do tônico \"A Saúde da Mulher\": \"Ella seria adoravel... si não fosse doentia\". \"Só uma saude perfeita póde dar á mulher belleza e encanto capazes de a tornar **adoravel aos olhos masculinos**!\" O remédio \"regulariza o funccionamento do **delicado organismo feminino**\". A imagem mostra uma mulher abatida, recostada numa poltrona.\n\nA pergunta: que estereótipos de uma suposta natureza feminina o anúncio reforça?",
        "O anúncio apresenta o corpo feminino como \"delicado\" e doentio (fragilidade física) e diz que a mulher precisa ser \"adorável aos olhos masculinos\" (necessidade de aceitação, de agradar aos homens). Reforça a **fragilidade física e a necessidade de aceitação**. Resposta **B**.",
        {"A": "O anúncio não fala de pudor nem de maternidade.",
         "C": "Não há isolamento social nem busca de autoconhecimento.",
         "D": "Não se fala de dinheiro nem de ostentação.",
         "E": "A mulher não aparece como fútil ou em busca de prazer; aparece como doente."},
        "Sublinhe as expressões \"delicado organismo feminino\" e \"adoravel aos olhos masculinos\". Que duas ideias elas passam?",
        recs(87),
        [cl(SOC, SCON, "Gênero e sexualidade", "Estereótipos femininos na publicidade dos anos 1940"),
         cl(HIS, "Formas de organização social, movimentos sociais, pensamento político e ação do Estado", "A luta pela conquista de direitos pelos cidadãos", "Propaganda e papéis de gênero")],
        "**Objetivo:** identificar estereótipos de gênero numa fonte publicitária.\n\n**O que facilita:** as expressões do anúncio são explícitas.\n\n**O que dificulta:** quase nada; foi uma questão fácil, segundo os dados do INEP."
        + inep(87)
        + sem_fonte("pelas expressões do anúncio: \"delicado organismo feminino\" e \"doentia\" indicam fragilidade física, e \"adoravel aos olhos masculinos\" indica a necessidade de ser aceita pelos homens",
                    "por eliminação: pudor, maternidade, isolamento, ostentação e hedonismo não aparecem no texto nem na imagem", "B", k=87),
        "Peça que a turma encontre um anúncio atual que reforce ou quebre estereótipos de gênero e compare com o de 1940.",
        "O Conar julga anúncios considerados machistas, e campanhas atuais procuram evitar estereótipos de gênero.",
        recsp(87),
        fontes(87)),
    "88": mc(
        "Gráfico do IBGE: participação do **extrativismo vegetal** e da **silvicultura** (cultivo de florestas plantadas, como eucalipto e pínus) no valor da produção primária florestal do Brasil, 1996-2014. A silvicultura sobe de cerca de 41% para cerca de 78%; o extrativismo cai de cerca de 59% para cerca de 22%. As curvas se cruzam por volta de 1998-2000, e a separação aumenta a partir de 2003.\n\nA pergunta: considerando a diferença entre extrativismo e silvicultura, que tendência influenciou essa variação?",
        "Extrativismo é retirar produtos de florestas nativas; silvicultura é plantar árvores para corte. O peso crescente da silvicultura mostra que a indústria (papel, celulose, carvão, móveis, construção) passou a usar cada vez mais madeira plantada. A tendência é a **utilização de madeira de reflorestamento**. Resposta **C**.",
        {"A": "O gráfico mostra a troca de fonte de madeira; não mede a conservação do bioma nativo.",
         "B": "As duas atividades são do setor primário, e o gráfico mostra participação percentual, não estagnação.",
         "D": "Não há dado sobre móveis; e a madeira plantada também abastece esse setor.",
         "E": "A indústria alimentícia não aparece no gráfico."},
        "Uma curva é de florestas nativas (extrativismo), a outra de florestas plantadas (silvicultura). Qual ganhou espaço?",
        recs(88) + [rec("eucalipto_br", "correta")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Silvicultura x extrativismo vegetal no Brasil"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Madeira de reflorestamento")],
        "**Objetivo:** ler um gráfico de séries temporais e explicá-lo pela diferença entre dois conceitos.\n\n**O que facilita:** as curvas se afastam claramente.\n\n**O que dificulta:** A atrai quem pensa que mais reflorestamento significa mais conservação; o gráfico, porém, mostra só a origem da produção. Foi uma questão difícil, segundo os dados do INEP."
        + inep(88)
        + sem_fonte("pelos conceitos: silvicultura é produção de madeira plantada, e o aumento de sua participação de cerca de 41% para 78% indica maior uso de madeira de reflorestamento",
                    "por eliminação: o gráfico mostra participação percentual no valor florestal, sem dados sobre conservação, móveis, alimentos ou estagnação do setor primário", "C", k=88),
        "Peça que a turma refaça o gráfico em papel e marque o ano em que as curvas se cruzam; depois pesquise onde ficam as grandes áreas de eucalipto no Brasil.",
        "O Brasil é um dos maiores produtores mundiais de celulose de eucalipto; os \"desertos verdes\" de monocultura são alvo de críticas ambientais.",
        recsp(88) + recp("eucalipto_br"),
        fontes(88)),
    "89": mc(
        "Texto de Manuela Carneiro da Cunha: no início dos anos 1990, os biólogos Redford e Robinson criaram um modelo de \"produção sustentável\" que previa quantos animais de cada espécie poderiam ser caçados, com base nas taxas de reprodução. Os **seringueiros do Alto Juruá** tinham outro modelo: o nível da caça dependia da existência de **áreas de refúgio** onde ninguém caçava. Dez anos depois, Novaro, Bodmer e o próprio Redford propuseram o modelo \"**fonte-ralo**\", igual ao dos seringueiros, que superou o anterior.\n\nA pergunta: a reconstrução do modelo científico foi determinada pelo confronto com o quê?",
        "Os seringueiros sabiam, pela prática de caçar na floresta, que os refúgios repõem os animais. Esse saber tradicional, vindo da experiência e não de pesquisa acadêmica, mostrou-se mais correto que o modelo dos cientistas. O confronto foi com um **conhecimento empírico apropriado pelo senso comum**. Resposta **D**.",
        {"A": "O saber dos seringueiros não vem de lógica dedutiva; vem da observação prática.",
         "B": "O texto valoriza o conhecimento dos seringueiros; não fala de preconceitos morais.",
         "C": "Não há menção a religiosidade popular.",
         "E": "Não houve experimentação dirigida; quem fez experimentos foram os cientistas, e o modelo deles foi o superado."},
        "De onde vinha o conhecimento dos seringueiros: de laboratório, de cálculo ou da experiência na floresta?",
        recs(89),
        [cl(SOC, SCON, "Ciência, tecnologia e sociedade", "Conhecimento tradicional de seringueiros e ciência"),
         cl(FIL, FPER, "Filosofia da ciência", "Saber empírico e revisão de modelos científicos")],
        "**Objetivo:** reconhecer a contribuição dos saberes tradicionais para a ciência.\n\n**O que facilita:** o texto narra que o modelo dos seringueiros venceu.\n\n**O que dificulta:** as alternativas usam termos de epistemologia (dedutiva, experimentação dirigida). Foi uma questão difícil, segundo os dados do INEP."
        + inep(89)
        + sem_fonte("pela narrativa do texto: o modelo científico foi refeito para coincidir com o que os seringueiros já sabiam pela prática da caça, isto é, um saber empírico do cotidiano",
                    "por eliminação: o saber dos seringueiros não é dedutivo (A), moralista (B), religioso (C) nem fruto de experimentação controlada (E)", "D", k=89),
        "Peça que a turma entreviste um morador antigo do bairro sobre algum saber prático (plantio, pesca, clima) e discuta se a ciência confirma.",
        "A Convenção sobre Diversidade Biológica e a lei brasileira de acesso ao patrimônio genético (Lei 13.123/2015) reconhecem os conhecimentos tradicionais.",
        recsp(89),
        fontes(89)),
    "90": mc(
        "Trecho de Norberto Bobbio: para Hans Kelsen, o elemento essencial da democracia real é o método de seleção dos líderes, a **eleição**. Um juiz da Suprema Corte dos EUA disse em 1902: \"**A cabine eleitoral é o templo** das instituições americanas, **onde cada um de nós é um sacerdote**, ao qual é confiada a guarda da arca da aliança e cada um oficia do seu próprio altar\".\n\nA pergunta: as metáforas referem-se a uma concepção de democracia fundamentada em quê?",
        "As metáforas religiosas tratam o voto como algo sagrado, e **cada eleitor** como sacerdote do próprio altar: cada indivíduo, sozinho na cabine, tem papel central e igual na escolha. É a **centralidade do indivíduo na sociedade**. Resposta **E**.",
        {"A": "A linguagem religiosa é metáfora; a democracia descrita não se baseia em Deus.",
         "B": "Na cabine todos são \"sacerdotes\" iguais; não há hierarquia de classe.",
         "C": "O texto não trata de administração pública.",
         "D": "O foco é o eleitor, não o Poder Executivo."},
        "Na metáfora, quem é o sacerdote? Uma pessoa importante ou cada um de nós?",
        recs(90),
        [cl(SOC, SCON, "Poder, Estado e cidadania", "Democracia representativa e o voto individual (Kelsen, Bobbio)"),
         cl(FIL, FPER, "Filosofia política", "Indivíduo e democracia liberal")],
        "**Objetivo:** interpretar metáforas num texto de teoria política.\n\n**O que facilita:** a frase \"cada um de nós é um sacerdote\".\n\n**O que dificulta:** A atrai pela linguagem religiosa."
        + inep(90)
        + sem_fonte("pelas metáforas: a cabine como templo e cada eleitor como sacerdote do próprio altar colocam o indivíduo e seu voto no centro da democracia",
                    "pela teoria citada: Kelsen e Bobbio tratam a democracia real como método de escolha pelo voto individual, o que exclui fundamentos teológicos (A), de classe (B), administrativos (C) ou centrados no Executivo (D)", "E", k=90),
        "Faça uma votação secreta na turma e outra aberta, e discuta como o sigilo protege a escolha de cada indivíduo.",
        "O voto secreto, a urna eletrônica e o debate sobre desinformação em eleições mantêm atual a ideia de proteger a escolha individual.",
        recsp(90),
        fontes(90)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém, 1º dia (caderno 1, azul): questões 46 a 55 (Ciências Humanas)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D1_CD1"
FIL, HIS, GEO, SOC = "Filosofia", "História", "Geografia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2025_PV_impresso_D3_CD1.pdf"
MEMO = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-1-questao-{n}"
HPM = "https://hplusmed.com.br/resolve/enem/2025/belem/questao-{n}/"
HPM_IDX = "https://hplusmed.com.br/resolve/enem/2025/belem/"
PFN_CAT = "https://profinho.com.br/blog/category/resolucao-de-questoes-enem/"

novo("hpm_idx", "Aplicação de Belém resolvida: gabarito e lista de questões", HPM_IDX, "comentario")
novo("pfn_cat", "Questões do ENEM resolvidas: Linguagens e Humanas (índice)", PFN_CAT, "comentario")
for n in (46, 47, 49, 50, 53):
    novo(f"memo{n}", f"Questão {n}: resolução passo a passo", MEMO.format(n=n), "comentario")
for n in (47, 49, 50, 55):
    novo(f"hpm{n}", f"Questão {n} resolvida e comentada", HPM.format(n=n), "comentario")
novo("anzaldua", "Gloria E. Anzaldúa", "https://pt.wikipedia.org/wiki/Gloria_E._Anzald%C3%BAa", "wikipedia")
novo("feminismo_mestico", "Feminismo mestiço", "https://pt.wikipedia.org/wiki/Feminismo_mesti%C3%A7o", "wikipedia")
novo("chicano", "Chicano (cultura mexicano-americana)", "https://pt.wikipedia.org/wiki/Chicano", "wikipedia")
novo("poder", "Poder (sociologia), inclui a distinção de Arendt entre poder e violência", "https://pt.wikipedia.org/wiki/Poder_(sociologia)", "wikipedia")
novo("totalitarismo", "Totalitarismo", "https://pt.wikipedia.org/wiki/Estado_totalit%C3%A1rio", "wikipedia")
novo("desmat_amz", "Desmatamento da Floresta Amazônica", "https://pt.wikipedia.org/wiki/Desmatamento_da_Floresta_Amaz%C3%B4nica", "wikipedia")
novo("rio_atm", "Rio atmosférico (rios voadores)", "https://pt.wikipedia.org/wiki/Rio_atmosf%C3%A9rico", "wikipedia")
novo("pecuaria_amb", "Impacto ambiental da pecuária", "https://pt.wikipedia.org/wiki/Impacto_ambiental_da_pecu%C3%A1ria", "wikipedia")
novo("rev_ind", "Revolução Industrial", "https://pt.wikipedia.org/wiki/Revolu%C3%A7%C3%A3o_Industrial", "wikipedia")
novo("cap_ind", "Capitalismo industrial (disciplina do tempo de trabalho)", "https://pt.wikipedia.org/wiki/Capitalismo_industrial", "wikipedia")
novo("mov_operario", "Movimento operário", "https://pt.wikipedia.org/wiki/Movimento_oper%C3%A1rio", "wikipedia")
novo("abrolhos", "Parque Nacional Marinho dos Abrolhos", "https://pt.wikipedia.org/wiki/Parque_Nacional_Marinho_dos_Abrolhos", "wikipedia")
novo("regiao_abrolhos", "Região dos Abrolhos (recifes de coral)", "https://pt.wikipedia.org/wiki/Regi%C3%A3o_dos_Abrolhos", "wikipedia")
novo("floresta_aurora", "Sociedade Floresta Aurora (clube negro de 1872)", "https://pt.wikipedia.org/wiki/Sociedade_Floresta_Aurora", "wikipedia")
novo("afro_gaucha", "Cultura afro-gaúcha (sociedades negras)", "https://pt.wikipedia.org/wiki/Sociedades_negras_ga%C3%BAchas", "wikipedia")
novo("frente_negra", "Frente Negra Brasileira", "https://pt.wikipedia.org/wiki/Frente_Negra_Brasileira", "wikipedia")
novo("agrofloresta", "Agrofloresta", "https://pt.wikipedia.org/wiki/Agrofloresta", "wikipedia")
novo("agric_trad", "Agricultura tradicional (inclui policultura)", "https://pt.wikipedia.org/wiki/Agricultura_tradicional", "wikipedia")
novo("principe", "O Príncipe", "https://pt.wikipedia.org/wiki/O_Pr%C3%ADncipe", "wikipedia")
novo("virtu", "Virtù", "https://pt.wikipedia.org/wiki/Virtu", "wikipedia")
novo("maquiavel", "Nicolau Maquiavel", "https://pt.wikipedia.org/wiki/Nicolau_Maquiavel", "wikipedia")
novo("museu_nacional", "Museu Nacional (Rio de Janeiro)", "https://pt.wikipedia.org/wiki/Museu_Nacional_do_Brasil", "wikipedia")
novo("florence", "Hércules Florence (expedição Langsdorff)", "https://pt.wikipedia.org/wiki/Hercules_Florence", "wikipedia")
novo("capital_simb", "Capital (sociologia), inclui capital simbólico", "https://pt.wikipedia.org/wiki/Capital_simb%C3%B3lico", "wikipedia")
novo("simulacros", "Simulacros e Simulação (Baudrillard)", "https://pt.wikipedia.org/wiki/Simulacros_e_Simula%C3%A7%C3%A3o", "wikipedia")

F = {
    "46": mc(
        "O texto é de Gloria Anzaldúa, intelectual chicana (de origem mexicana, nascida nos Estados Unidos). Ela lembra que foi mandada para o canto da sala por \"responder\" à professora quando só queria ensinar como se pronunciava seu nome. E afirma: identidade étnica e identidade linguística são \"unha e carne\" (\"eu sou minha língua\"); enquanto o espanhol chicano e o Tex-Mex não forem aceitos como legítimos, ela não consegue aceitar a própria legitimidade.\n\nA pergunta: que dificuldades o argumento ressalta?",
        "O problema descrito não é técnico (aprender idiomas); é de **poder**: certas formas de falar são tratadas como inferiores e punidas, e quem as fala é desvalorizado junto com elas. A forma como cada um pode se comunicar é atravessada por relações de poder, hierarquias e preconceito. É a **configuração política da experiência comunicativa**. Resposta **D**.",
        {"A": "O texto não fala de muros ou fronteiras físicas; fala de barreiras simbólicas, ligadas à língua.",
         "B": "A questão não é a qualidade do ensino de idiomas, e sim o desprezo por uma variedade linguística.",
         "C": "Segurança jurídica e ações de governo não aparecem no texto.",
         "E": "O texto não fala de relativizar hierarquias sociais; mostra justamente uma hierarquia entre línguas que pesa sobre a autora."},
        "Quando alguém é punido ou envergonhado pelo **jeito de falar**, pense em **relação de poder** envolvendo a língua.",
        [rec("memo46", "correta", "Memorize Vestibular"), rec("anzaldua", "enunciado"), rec("chicano", "dica"), rec("feminismo_mestico", "analise")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Língua e identidade: preconceito linguístico contra o espanhol chicano"),
         cl(SOC, SOCC, "Relações étnico-raciais", "Hierarquia entre línguas e grupos étnicos")],
        "**Objetivo:** reconhecer a dimensão política da língua e da identidade.\n\n**O que facilita:** o relato da sala de aula é concreto.\n\n**O que dificulta:** a alternativa correta usa vocabulário abstrato (\"configuração política da experiência comunicativa\"); alunos tendem a preferir B, mais concreta, mas que não corresponde ao texto.\n\n**Dados do INEP:** habilidade H5; nível mediano.",
        "Pergunte se algum aluno já foi corrigido ou zoado pelo sotaque ou por uma palavra regional. Ligue ao conceito de **preconceito linguístico** e discuta quem decide o que é \"falar certo\".",
        "O debate sobre preconceito linguístico é frequente no Brasil, com sotaques regionais e variedades populares ainda alvo de piadas e discriminação em entrevistas de emprego e na mídia.",
        recp("anzaldua", "chicano"),
        (MEMO.format(n=46), HPM_IDX, INEP)),
    "47": mc(
        "No trecho de **A condição humana**, Hannah Arendt explica que, para os gregos, **forçar alguém pela violência** e **mandar em vez de convencer** eram modos \"pré-políticos\": práticas da casa, onde o chefe da família mandava com poder absoluto, e não da vida pública na pólis.\n\nA pergunta: ao mostrar esse vínculo entre autoridade e violência, Arendt critica tendências baseadas em quê?",
        "Para Arendt, a **política** de verdade acontece quando as pessoas agem juntas, conversam e se persuadem; o **poder** nasce desse acordo. Mandar sozinho, impondo a vontade pela força, é o modelo do chefe doméstico, não o da cidade. Ela critica, portanto, formas de governo baseadas no **arbítrio individual do governante**, que trata os cidadãos como o déspota tratava a casa. Resposta **B**.",
        {"A": "As leis, numa pólis, eram resultado da vida política. O texto não critica a força das leis.",
         "C": "Vigilância dos cidadãos não aparece no trecho.",
         "D": "Argumentar é o oposto do que o texto critica: o modo político é **persuadir**. Argumento não é imposição.",
         "E": "Repressão é consequência possível de um governo despótico, mas o foco do texto é quem manda sozinho, sem persuasão."},
        "Para Arendt, **poder ≠ violência**: o poder nasce de pessoas agindo juntas; a violência aparece quando um só manda sem convencer.",
        [rec("memo47", "correta", "Memorize Vestibular"), rec("hpm47", "analise", "Hplusmed"), rec("poder", "dica"), rec("totalitarismo", "E")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Hannah Arendt: poder, violência e o pré-político"),
         cl(FIL, FILC, "Filosofia política", "Persuasão na pólis × mando despótico no lar")],
        "**Objetivo:** compreender a distinção arendtiana entre política (persuasão) e mando despótico (violência).\n\n**O que facilita:** o texto opõe claramente \"ordenar\" e \"persuadir\".\n\n**O que dificulta:** é uma das questões mais difíceis da prova; exige transpor a oposição casa × pólis para a crítica ao governante que governa sozinho. D confunde quem associa \"argumento\" a imposição.\n\n**Dados do INEP:** habilidade H23; nível \"impossível\", o mais alto da escala.",
        "Monte uma tabela com duas colunas: \"lar grego\" (chefe manda, obediência, desigualdade) e \"pólis\" (cidadãos iguais, debate, persuasão). Peça que os alunos classifiquem situações atuais (assembleia de turma, decreto, grêmio, ordem do diretor).",
        "Arendt escreveu também sobre o totalitarismo e a banalidade do mal. Suas ideias sobre poder e violência continuam citadas em debates sobre autoritarismo e democracia.",
        recp("poder", "hpm47"),
        (MEMO.format(n=47), HPM.format(n=47), INEP)),
    "48": mc(
        "O texto informa que quase **42% do rebanho bovino** brasileiro (89 milhões de cabeças) está na **Amazônia Legal**, e que, segundo o MapBiomas, entre 1985 e 2019 o Brasil transformou 67,8 milhões de hectares de **florestas em pastagens**.\n\nA pergunta: que consequência ambiental esse processo traz para a região?",
        "Árvores grandes puxam água do solo pelas raízes e a liberam para o ar pelas folhas (**transpiração**), além da evaporação. Na Amazônia, essa **evapotranspiração** é enorme e ajuda a formar chuvas, inclusive os \"rios voadores\". Quando a floresta vira pasto, a vegetação baixa transpira muito menos. Resultado: **diminuição da evapotranspiração vegetal**. Resposta **E**.",
        {"A": "Sem floresta, menos água infiltra no solo e mais escorre pela superfície; o lençol freático tende a **baixar**, não a subir.",
         "B": "Sem a sombra e a umidade da floresta, a temperatura local tende a **aumentar**.",
         "C": "O solo amazônico depende da matéria orgânica da floresta; sem ela, perde nutrientes e se degrada.",
         "D": "Chuvas frontais vêm do encontro de massas de ar; não são intensificadas pelo desmatamento."},
        "Floresta → pasto: pense no que **cai** (umidade, transpiração, chuva, fertilidade) e no que **sobe** (temperatura, erosão).",
        [rec("desmat_amz", "correta"), rec("rio_atm", "dica"), rec("pecuaria_amb", "enunciado"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Desmatamento para pastagens e redução da evapotranspiração na Amazônia"),
         cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Expansão da pecuária na Amazônia Legal")],
        "**Objetivo:** relacionar a conversão de floresta em pasto a efeitos no ciclo da água.\n\n**O que facilita:** é um tema muito trabalhado em aulas sobre a Amazônia.\n\n**O que dificulta:** o termo \"evapotranspiração\" pode intimidar; A e C atraem quem não pensa no sentido da mudança (aumento × diminuição).\n\n**Dados do INEP:** habilidade H30; nível fácil. Não foram encontradas resoluções comentadas desta questão; o gabarito E aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Experimento simples: cubra um galho de árvore com saco plástico transparente e outro em capim, e compare a água acumulada depois de algumas horas. Ligue aos rios voadores e às chuvas no Centro-Sul.",
        "A pecuária é apontada como o principal vetor do desmatamento na Amazônia. A questão foi aplicada em Belém, sede da COP30, conferência em que o desmatamento esteve entre os temas centrais.",
        recp("desmat_amz", "rio_atm", "pecuaria_amb"),
        (HPM_IDX, INEP)),
    "49": mc(
        "O texto, da historiadora Michelle Perrot, cita fabricantes franceses de 1845. Eles dizem que a nova máquina produz melhor e mais barato que o homem, e que por isso o operário deve entender que \"a razão ordena-lhe **obedecer às prescrições do senhor**\" e **renunciar a salários exagerados**.\n\nA pergunta: em que residia, para os fabricantes, a perspectiva de crescimento da produção?",
        "Para os patrões, a máquina já garante qualidade e preço baixo; o que falta é o operário se **submeter**: obedecer às ordens, seguir o ritmo e aceitar salários menores. O crescimento da produção dependeria da **disciplina do empregado na fábrica**. Resposta **C**.",
        {"A": "O mercado consumidor não é citado no trecho.",
         "B": "É o contrário: a máquina produz **mais barato**, e os patrões querem salários menores.",
         "D": "Em 1845 quase não havia leis trabalhistas, e o texto pede menos custos com o trabalhador, não mais encargos.",
         "E": "O texto pede que o operário **abra mão** de salários; não promete melhorar suas condições."},
        "Fique atento aos verbos de ordem no texto (\"obedecer\", \"renunciar\"): eles revelam o que os patrões esperavam do trabalhador.",
        [rec("hpm49", "correta", "Hplusmed"), rec("memo49", "analise", "Memorize Vestibular"), rec("cap_ind", "dica"), rec("mov_operario", "E")],
        [cl(HIS, PROD, "Revolução Industrial", "Disciplina fabril e discurso patronal na França de 1845"),
         cl(SOC, SOCC, "Trabalho e sociedade", "Máquina, controle do trabalho e salário")],
        "**Objetivo:** interpretar uma fonte histórica sobre as relações de trabalho na industrialização.\n\n**O que facilita:** o discurso dos fabricantes é explícito.\n\n**O que dificulta:** E pode atrair quem associa máquina a progresso para todos.\n\n**Dados do INEP:** habilidade H16; nível mediano.",
        "Leia o trecho em voz alta como se fosse um anúncio de patrão e peça que os alunos escrevam a resposta de um operário de 1845. Ligue ao ludismo, às greves e à luta pela jornada de oito horas.",
        "O debate sobre automação e trabalho voltou com a inteligência artificial: discursos que associam tecnologia a cortes de salário e mais controle sobre o trabalhador lembram o de 1845.",
        recp("cap_ind", "mov_operario", "rev_ind"),
        (HPM.format(n=49), MEMO.format(n=49), INEP)),
    "50": mc(
        "O texto, do El País (2019), conta que nenhum dos quatro blocos de petróleo perto do **Parque de Abrolhos**, no sul da Bahia, atraiu empresas no leilão. A abertura da área, que tem **a maior biodiversidade do Atlântico Sul**, é contestada na Justiça e foi alvo de protesto de ambientalistas.\n\nA pergunta: o que justifica o protesto?",
        "Abrolhos abriga os maiores recifes de coral do Brasil e é berçário de muitas espécies, inclusive de baleias-jubarte. Um vazamento de petróleo nesse ambiente causaria danos enormes e de recuperação muito lenta. O protesto se justifica pela **fragilidade do ecossistema**. Resposta **B**.",
        {"A": "O turismo pode ser afetado, mas o texto destaca a **biodiversidade**, não o turismo.",
         "C": "Houve protesto; não há indiferença dos cidadãos.",
         "D": "A questão está na Justiça, mas o texto não acusa juízes de negligência.",
         "E": "Empregos não são citados como motivo do protesto."},
        "Quando o texto destaca \"a maior biodiversidade\", a justificativa provável é **ambiental**.",
        [rec("hpm50", "correta", "Hplusmed"), rec("memo50", "analise", "Memorize Vestibular"), rec("abrolhos", "enunciado"), rec("regiao_abrolhos", "dica")],
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Exploração de petróleo perto de Abrolhos e risco aos recifes"),
         cl(GEO, "Geografia: conceitos e população (complemento)", "Fontes de energia e matriz energética", "Leilões de blocos de petróleo e conflitos ambientais")],
        "**Objetivo:** relacionar um conflito ambiental à vulnerabilidade de um ecossistema.\n\n**O que facilita:** o texto informa a biodiversidade da área.\n\n**O que dificulta:** quase nada; A é o distrator mais forte.\n\n**Dados do INEP:** habilidade H30; nível \"facílima\".",
        "Mostre no mapa o banco dos Abrolhos e as áreas de exploração de petróleo da costa. Relembre o derramamento de óleo de 2019 no litoral brasileiro e debata: onde a exploração deveria ser proibida?",
        "Em 2019, manchas de óleo atingiram centenas de praias do Nordeste e do Sudeste. O debate sobre exploração de petróleo em áreas sensíveis, como a Margem Equatorial, continua atual.",
        recp("abrolhos", "regiao_abrolhos"),
        (HPM.format(n=50), MEMO.format(n=50), INEP)),
    "51": mc(
        "O texto, de uma pesquisa da UFRGS, define os **clubes negros**: espaços criados sobretudo a partir de 1870, **por e para pessoas negras**, com atividades culturais, sociais, políticas, dançantes, beneficentes, recreativas ou carnavalescas, com o objetivo de manter um **espaço de convívio social**.\n\nA pergunta: o que as ações dessas organizações buscavam promover?",
        "Num período em que pessoas negras eram excluídas de muitos clubes e espaços sociais, os clubes negros reuniam a comunidade para festas, ajuda mútua, cultura e política. Eram iniciativas **coletivas**, organizadas em **associações**. Resposta **D**: projetos coletivos e práticas associativas.",
        {"A": "Os clubes eram espaços de convivência e resistência ao racismo, não de ódio a estrangeiros ou de separatismo.",
         "B": "Não eram centros de pesquisa científica e muito menos promoviam o eurocentrismo.",
         "C": "As atividades listadas são culturais, sociais, recreativas e políticas; a religião não é o foco.",
         "E": "Formação profissional não aparece entre as atividades citadas."},
        "Palavras como **clube, centro, sociedade** e atividades \"beneficentes, recreativas, carnavalescas\" apontam para **associativismo**.",
        [rec("floresta_aurora", "correta"), rec("afro_gaucha", "enunciado"), rec("frente_negra", "dica"), rec("pfn_cat", "analise", "Profinho")],
        [cl(HIS, HISC, "Brasil República (1889-1930)", "Clubes negros e associativismo no pós-Abolição"),
         cl(SOC, SOCC, "Relações étnico-raciais", "Organização coletiva da população negra")],
        "**Objetivo:** reconhecer formas de organização coletiva da população negra no Brasil.\n\n**O que facilita:** o texto descreve as atividades dos clubes.\n\n**O que dificulta:** quase nada; os distratores destoam do texto.\n\n**Dados do INEP:** habilidade H13; nível \"facílima\". Não foram encontradas resoluções comentadas desta questão; um índice do Profinho a descreve como \"os clubes negros como espaços de ação coletiva\". A resolução acima é própria.",
        "Pesquise com a turma se há clubes ou sociedades negras históricas na sua cidade. Ligue o tema à Frente Negra Brasileira (1931) e ao movimento negro contemporâneo.",
        "A Sociedade Floresta Aurora, de Porto Alegre, fundada em 1872, é considerada o clube negro mais antigo em funcionamento no país. Clubes sociais negros vêm sendo reconhecidos como patrimônio cultural.",
        recp("floresta_aurora", "afro_gaucha", "frente_negra"),
        (PFN_CAT, HPM_IDX, INEP)),
    "52": mc(
        "A canção \"Casa da floresta\" (Nanan) fala do desejo de morar numa casinha numa floresta e plantar de tudo junto: abacaxi, banana, mandioca, cacau, feijão, café na sombra da goiaba, açaí, cajueiro, seringueira. Termina pedindo para \"apagar a ilusão de que o que é bom é o que produz demais\".\n\nA pergunta: que conciliação o trecho propõe para o uso do solo agrícola?",
        "Plantar **muitas espécies juntas** é **policultura**. E fazer isso **dentro da floresta**, com árvores dando sombra e protegendo o solo, sem buscar produção máxima a qualquer custo, é uma **prática conservacionista** (como as agroflorestas). Resposta **E**.",
        {"A": "Agricultura itinerante abre novas áreas e depois as abandona para descansar (pousio). A canção fala de plantar na mesma floresta, de forma permanente.",
         "B": "Sistema intensivo busca produzir muito por área, o que a letra critica; parceria (divisão da produção com o dono da terra) não aparece.",
         "C": "Silvicultura é o plantio de árvores para exploração (como eucalipto), e técnica extrativa é retirar recursos da mata. A canção fala em cultivar alimentos.",
         "D": "A letra rejeita a lógica empresarial de \"produzir demais\"; e o cultivo não é só de frutas."},
        "Muitas espécies no mesmo espaço = **policultura**; cuidado com o solo e a floresta = **conservação**.",
        [rec("agrofloresta", "correta"), rec("agric_trad", "dica"), rec("pfn_cat", "analise", "Profinho")],
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Agrofloresta: policultura e prática conservacionista"),
         cl(GEO, AMB, "Origem e evolução do conceito de sustentabilidade", "Crítica ao produtivismo no campo")],
        "**Objetivo:** reconhecer sistemas agrícolas a partir da descrição numa canção.\n\n**O que facilita:** a lista de plantas deixa clara a policultura.\n\n**O que dificulta:** os termos técnicos das alternativas (pousio, parceria, silvicultura) precisam ser conhecidos para serem descartados.\n\n**Dados do INEP:** habilidade H16; nível mediano. Não foram encontradas resoluções comentadas desta questão; um índice do Profinho a descreve como \"Geografia agrária: policultura e conservação\". A resolução acima é própria.",
        "Monte um glossário ilustrado com a turma: monocultura, policultura, agrofloresta, pousio, agricultura itinerante, silvicultura. Se possível, visite uma horta agroflorestal ou mostre um vídeo de SAF.",
        "Sistemas agroflorestais vêm sendo usados para recuperar áreas degradadas na Amazônia e na Mata Atlântica, produzindo alimentos e mantendo a floresta em pé.",
        recp("agrofloresta", "agric_trad"),
        (PFN_CAT, HPM_IDX, INEP)),
    "53": mc(
        "No trecho de **O Príncipe**, Maquiavel diz que muitos acham que as coisas do mundo são governadas pela **fortuna** (a sorte) e por Deus, e que os homens não podem corrigi-las com a prudência; por isso, seria melhor deixar tudo à sorte.\n\nA pergunta: diante dessas reflexões, qual é a função do **livre-arbítrio** na política?",
        "Maquiavel apresenta essa opinião para **discordar** dela. Para ele, a fortuna manda em parte dos acontecimentos, mas outra parte depende da ação humana. O governante precisa de **virtù**: capacidade de prever, se preparar e agir no momento certo. O livre-arbítrio serve para **orientar o soberano diante das incertezas**. Resposta **B**.",
        {"A": "O texto não trata de controlar a ambição dos súditos.",
         "C": "Diálogo não é a ferramenta destacada; a questão é agir diante da sorte.",
         "D": "Maquiavel separa política e moral em outras passagens, mas não é isso que o trecho discute.",
         "E": "A guerra aparece na obra, mas o livre-arbítrio aqui é sobre agir diante da incerteza, não sobre conquista."},
        "**Fortuna** (o que não controlamos) × **virtù** (a habilidade de agir). Para Maquiavel, o bom governante não se entrega à sorte.",
        [rec("memo53", "correta", "Memorize Vestibular"), rec("virtu", "dica"), rec("principe", "enunciado"), rec("maquiavel", "D")],
        [cl(FIL, FILC, "Filosofia moderna", "Maquiavel: fortuna, virtù e livre-arbítrio"),
         cl(FIL, FILC, "Filosofia política", "Ação do governante diante da incerteza")],
        "**Objetivo:** compreender a relação entre fortuna e virtù em Maquiavel.\n\n**O que facilita:** conhecer o par fortuna/virtù resolve a questão.\n\n**O que dificulta:** o trecho apresenta a opinião que Maquiavel vai **refutar**; quem lê como a opinião dele se perde. D e E atraem pela fama de Maquiavel (moral e guerra).\n\n**Dados do INEP:** habilidade H7; nível \"dificílima\".",
        "Leia a comparação de Maquiavel da fortuna com um rio que transborda: não se pode impedir a cheia, mas se pode construir diques. Peça que os alunos deem exemplos de \"diques\" que um governante pode construir.",
        "A ideia de que bons governos se preparam para o imprevisível aparece em debates sobre prevenção de desastres, como enchentes e secas extremas.",
        recp("principe", "virtu"),
        (MEMO.format(n=53), INEP)),
    "54": mc(
        "O texto, de uma historiadora da ciência, descreve as **expedições científicas** do século XIX: um intenso vaivém de produtos naturais e conhecimentos entre países, levados dos lugares de coleta para **museus e laboratórios**, onde eram analisados e depois podiam virar **produtos comerciais**. Isso gerou interação \"científica e político-financeira\" e ajudou a mundializar as ciências.\n\nA pergunta: com que objetivo essas viagens eram feitas?",
        "O texto mostra objetos e saberes circulando entre países, ligando instituições (museus, laboratórios) e interesses econômicos (comercialização). As expedições contribuíam para o **intercâmbio institucional e econômico entre países**. Resposta **E**.",
        {"A": "Demarcar fronteiras não aparece como objetivo no texto.",
         "B": "Não há menção a expulsão de populações.",
         "C": "O café não é citado; o texto fala de produtos naturais em geral.",
         "D": "Religião e filantropia não aparecem."},
        "Sublinhe as palavras do texto que indicam movimento (\"vaivém\", \"circulação internacional\", \"transferência\"): a resposta está nelas.",
        [rec("florence", "correta"), rec("museu_nacional", "dica"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(HIS, HISC, "Brasil Império", "Expedições científicas e circulação internacional de saberes no século XIX"),
         cl(SOC, SOCC, "Ciência, tecnologia e sociedade", "Mundialização da ciência e comércio de produtos naturais")],
        "**Objetivo:** interpretar o papel das expedições científicas na circulação de conhecimentos e mercadorias.\n\n**O que facilita:** a resposta parafraseia o texto.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H9; nível \"facílima\". Não foram encontradas resoluções comentadas desta questão; o gabarito E aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Mostre desenhos de expedições como a de Langsdorff (Hércules Florence, Rugendas, Taunay) e discuta: para quem esses registros foram feitos? Onde estão hoje? Quem lucrou com as plantas e animais levados?",
        "Discussões sobre biopirataria e repatriação de acervos (como o manto tupinambá devolvido ao Brasil pela Dinamarca em 2024) mostram que a circulação de objetos naturais e culturais ainda gera debates.",
        recp("florence", "museu_nacional"),
        (HPM_IDX, PFN_CAT, INEP)),
    "55": mc(
        "O trecho de **A sociedade de consumo**, de Jean Baudrillard, descreve o *homo economicus* contemporâneo: ele busca sem hesitar a **própria felicidade** e prefere os **objetos visíveis** que lhe trarão o máximo de satisfação.\n\nA pergunta: considerando esse tipo de racionalidade, em que se centram os projetos de autorrealização dominantes hoje?",
        "\"Objetos visíveis\" é a pista: na sociedade de consumo, as pessoas buscam se realizar por meio de coisas que **mostram** quem elas são e que posição ocupam. O valor está no **prestígio e no reconhecimento** que esses objetos dão. Isso é o **capital simbólico**. Resposta **C**.",
        {"A": "O texto fala em satisfação pessoal e objetos, não em aperfeiçoamento moral.",
         "B": "Não há relação com escolhas ou alinhamentos políticos.",
         "D": "A felicidade buscada está no consumo, não na religião.",
         "E": "\"Valor cultural\" é vago; o texto destaca o prestígio dos objetos visíveis, não a cultura."},
        "Consumir para **ser visto** e ganhar status = buscar **capital simbólico** (conceito de Pierre Bourdieu).",
        [rec("hpm55", "correta", "Hplusmed"), rec("capital_simb", "dica"), rec("simulacros", "analise")],
        [cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Baudrillard: sociedade de consumo e objetos como signos"),
         cl(SOC, SOCC, "Desigualdade e estratificação social", "Capital simbólico e distinção pelo consumo")],
        "**Objetivo:** relacionar o conceito de sociedade de consumo ao valor simbólico dos objetos.\n\n**O que facilita:** \"objetos visíveis\" aponta para status.\n\n**O que dificulta:** exige conhecer o termo \"capital simbólico\", que não aparece no texto.\n\n**Dados do INEP:** habilidade H3; nível fácil.",
        "Peça que os alunos analisem um anúncio de tênis ou celular: o que ele promete além da utilidade do produto? Discuta marcas, \"ostentação\" nas redes e a ideia de consumir para pertencer.",
        "A cultura de influenciadores digitais e a exibição de produtos nas redes sociais são exemplos atuais do consumo como forma de distinção social.",
        recp("capital_simb", "simulacros"),
        (HPM.format(n=55), HPM_IDX, INEP)),
}

salvar(PROVA, F)

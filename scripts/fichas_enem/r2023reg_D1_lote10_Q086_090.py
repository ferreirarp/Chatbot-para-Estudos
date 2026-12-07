#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 86 a 90."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D1_CD1"
GEO, HIS, FIL, SOC = "Geografia", "História", "Filosofia", "Sociologia"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2023/enem-dia-1-prova-azul-05-11-2023-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2023"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/1dia/enem2023_1dia.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2023 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    86: "o-comportamento-desenvolvido-pela-personagem-evidencia-uma-postura-de",
    87: "conforme-descrito-nos-textos-o-tratamento-dispensado-aos-grupos-mencionados-se-fundamentava-em",
    88: "de-acordo-com-diferenciacao-feita-pelo-autor-que-pratica-economica-e-considerada-moralmente",
    89: "qual-medida-e-capaz-de-minimizar-mudancas-apresentadas-nas-simulacoes",
    90: "descricao-critica-personagem-de-machado-de-assis-assemelha-se-caracteristicas-dos-sofistas",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
for n in range(86, 91):
    novo(f"pol{n}", f"Questão {n}, caderno azul: gabarito e resolução (Poliedro)", POL.format(n=n), "comentario")
novo("comedia_humana", "Obras de A Comédia Humana, de Balzac (inclui Ilusões perdidas)", "https://pt.wikipedia.org/wiki/Obras_de_A_Com%C3%A9dia_Humana_de_Balzac", "wikipedia")
novo("direitos_mulheres", "Direitos das mulheres", "https://pt.wikipedia.org/wiki/Direitos_das_mulheres", "wikipedia")
novo("antissem_br", "Antissemitismo no Brasil", "https://pt.wikipedia.org/wiki/Antissemitismo_no_Brasil", "wikipedia")
novo("gleizer", "Genny Gleizer", "https://pt.wikipedia.org/wiki/Genny_Gleizer", "wikipedia")
novo("dumping", "Dumping", "https://pt.wikipedia.org/wiki/Antidumping", "wikipedia")
novo("preco_predatorio", "Preço predatório", "https://pt.wikipedia.org/wiki/Pre%C3%A7o_predat%C3%B3rio", "wikipedia")
novo("geo_critica", "Geografia crítica (corrente de Milton Santos)", "https://pt.wikipedia.org/wiki/Geografia_cr%C3%ADtica", "wikipedia")
novo("sofistica", "Escola sofística", "https://pt.wikipedia.org/wiki/Escola_sof%C3%ADstica", "wikipedia")
novo("retorica", "Retórica", "https://pt.wikipedia.org/wiki/Ret%C3%B3rica", "wikipedia")
novo("bras_cubas", "Memórias Póstumas de Brás Cubas", "https://pt.wikipedia.org/wiki/Mem%C3%B3rias_P%C3%B3stumas_de_Br%C3%A1s_Cubas", "wikipedia")


def fontes(n):
    return (DESC.format(s=SLUG[n]), POL.format(n=n), OBJ)


F = {
    "86": mc(
        "No trecho de *Ilusões perdidas*, de Balzac, um padre escondido durante a Revolução Francesa educa **Anaïs**, filha de um fidalgo. Ele lhe dá uma **educação masculina**: transmite \"intrepidez de opiniões\" e \"facilidade de julgamento\", qualidades que, diz o narrador, são necessárias num homem mas \"**se tornam defeitos numa mulher** destinada aos humildes afazeres de mãe de família\". O padre recomendava que ela fosse **graciosa e modesta**, mas a jovem \"ficou com **excelente opinião de si mesma**\".\n\nA pergunta: que postura o comportamento da personagem evidencia?",
        "Na época, esperava-se da mulher modéstia, submissão e dedicação à casa. Anaïs é independente, tem opiniões firmes e confia em si: ela **foge do papel imposto às mulheres**. É uma **ruptura de valores institucionalizados**. Resposta **E**.",
        {"A": "O texto não fala de abandono de afetos. Ela continua com a família no castelo.",
         "B": "É o contrário: ela **afirma** a própria subjetividade (opiniões próprias, autoconfiança).",
         "C": "É justamente o oposto: ela **não aceita** o papel inferior reservado à mulher.",
         "D": "O texto não trata de classes sociais, e o comportamento dela desafia normas, não as consolida."},
        "Note a ironia do narrador: ele diz que as qualidades \"se tornam defeitos numa mulher\". Isso revela a **norma** da época. A personagem que age contra a norma representa **ruptura**.",
        [rec("comedia_humana", "analise"), rec("direitos_mulheres", "correta"), rec("desc86", "C", "Descomplica")],
        [cl(SOC, SOCC, "Gênero e sexualidade", "Educação e papéis de gênero no século XIX em Balzac"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Ruptura com normas sociais impostas às mulheres")],
        "**Objetivo:** identificar a ruptura com papéis de gênero num texto literário.\n\n**O que facilita:** o contraste entre o que se esperava (modéstia) e o resultado (\"excelente opinião de si\").\n\n**O que dificulta:** a ironia do narrador pode confundir; C atrai quem lê a frase sobre \"defeitos numa mulher\" como opinião da personagem.\n\n**Dados do INEP:** habilidade H25 de Ciências Humanas; dificuldade mediana (nota equivalente 590).",
        "Leia o trecho e peça que a turma liste as qualidades consideradas \"masculinas\" e \"femininas\" no texto. Compare com hoje: essas divisões ainda existem? Relacione com a luta pelo direito das mulheres à educação.",
        "A educação de meninas e o acesso das mulheres ao estudo são temas recorrentes no ENEM. Ainda hoje, em alguns países, meninas são impedidas de frequentar a escola, como no Afeganistão sob o Talibã.",
        recp("direitos_mulheres", "comedia_humana"),
        fontes(86)),
    "87": mc(
        "- **Texto I**: a romena **Genny Gleizer** chegou ao Brasil em 1932, como milhares de **judeus** do Leste Europeu que fugiam do **antissemitismo** crescente na Europa.\n- **Texto II**: a presença judaica gerou **desconfianças** na imprensa e na política. A onda nacionalista via os imigrantes como **concorrentes** dos trabalhadores brasileiros, como \"improdutivos\" e **exploradores**; e as elites os viam como portadores de **doutrinas anarquista e comunista**, \"indesejáveis\" que corromperiam a nação.\n\nA pergunta: em que se fundamentava o tratamento dado a esses grupos?",
        "Os motivos do Texto II são de dois tipos: **econômicos** (concorrência por empregos, exploração da riqueza) e **ideológicos** (medo do comunismo e do anarquismo, nacionalismo). O tratamento se baseava em **aspectos socioeconômicos e ideológicos**. Resposta **B**.",
        {"A": "Antissemitismo pode ter raízes religiosas, mas o texto apresenta motivos econômicos e políticos, não teológicos.",
         "C": "Não se fala de regras de território ou alfândega.",
         "D": "O texto trata de desconfianças e preconceitos, não de normas constitucionais.",
         "E": "Genny Gleizer chegou a ser expulsa por decreto, mas o texto explica os **motivos** do tratamento (preconceito econômico e ideológico), e não as leis usadas."},
        "Classifique as razões citadas no texto: \"concorrentes dos trabalhadores\" = **econômica**; \"doutrinas comunista e anarquista\" = **ideológica**. A alternativa certa junta as duas.",
        [rec("antissem_br", "correta"), rec("gleizer", "analise"), rec("desc87", "A", "Descomplica")],
        [cl(HIS, HISC, "Era Vargas", "Antissemitismo e anticomunismo contra imigrantes judeus"),
         cl(HIS, ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Imigrantes vistos como \"indesejáveis\" nos anos 1930")],
        "**Objetivo:** identificar os fundamentos do preconceito contra imigrantes judeus na Era Vargas.\n\n**O que facilita:** o Texto II lista os motivos claramente.\n\n**O que dificulta:** A atrai quem associa antissemitismo apenas à religião.\n\n**Dados do INEP:** habilidade H7 de Ciências Humanas; dificuldade fácil (nota equivalente 585).",
        "Apresente o caso de Genny Gleizer, presa e expulsa do Brasil em 1935, e compare com o de Olga Benário (deportada para a Alemanha nazista em 1936). Discuta como o anticomunismo e o antissemitismo se misturavam no período.",
        "O debate sobre imigração e xenofobia segue atual, no Brasil e no mundo. Discursos que retratam imigrantes como ameaça econômica ou política repetem padrões vistos nos anos 1930.",
        recp("antissem_br", "gleizer"),
        fontes(87)),
    "88": mc(
        "Milton Santos distingue **concorrência** de **competitividade**. A concorrência pode ser saudável, porque respeita **regras de convivência**. A competitividade busca \"novas armas de luta\" e sua **única regra é conquistar a melhor posição**: é \"uma espécie de guerra em que **tudo vale**\", que afrouxa os **valores morais** e convida à violência.\n\nA pergunta: que prática econômica seria moralmente condenável, segundo essa diferença?",
        "O **dumping** é vender abaixo do custo para **quebrar os concorrentes** e depois dominar o mercado. É uma estratégia de \"tudo vale\": não respeita as regras da concorrência leal, só busca a melhor posição. Encaixa-se na **competitividade** criticada pelo autor. Resposta **A**.",
        {"B": "Fundir funções administrativas é uma decisão de organização interna, sem relação com eliminar rivais por meios desleais.",
         "C": "Uma *holding* é uma forma de organizar empresas; por si só, não é prática de \"guerra\" contra concorrentes.",
         "D": "Limitar monopólios **protege** a concorrência. Seria algo positivo pela lógica do autor.",
         "E": "Modernizar a produção pode ser feito dentro das regras; não é, em si, condenável."},
        "Associe: **concorrência** = disputa com regras; **competitividade** (para Milton Santos) = vale-tudo. Procure a prática que **destrói o concorrente** sem respeitar regras: dumping.",
        [rec("dumping", "correta"), rec("preco_predatorio", "analise"), rec("geo_critica", "dica"), rec("desc88", "D", "Descomplica")],
        [cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Milton Santos: concorrência × competitividade"),
         cl(FIL, FILC, "Ética e moral", "Ética nas práticas econômicas: dumping")],
        "**Objetivo:** aplicar uma distinção conceitual a práticas econômicas concretas.\n\n**O que facilita:** a ideia de \"guerra em que tudo vale\".\n\n**O que dificulta:** o aluno precisa saber o que é dumping, *holding* e fusão; sem esse vocabulário, as alternativas parecem todas neutras. Isso explica a dificuldade alta.\n\n**Dados do INEP:** habilidade H18 de Ciências Humanas; dificuldade difícil (nota equivalente 681).",
        "Monte um glossário de práticas econômicas (dumping, cartel, truste, *holding*, fusão, monopólio) e peça que a turma classifique cada uma como \"concorrência\" ou \"competitividade\" no sentido de Milton Santos.",
        "Disputas por dumping são frequentes na Organização Mundial do Comércio; um exemplo é a acusação da União Europeia contra painéis solares chineses vendidos abaixo do custo. Milton Santos (1926-2001) é um dos geógrafos brasileiros mais reconhecidos internacionalmente.",
        recp("dumping", "preco_predatorio", "geo_critica"),
        fontes(88)),
    "89": mc(
        "Mapas do **IPCC** simulam como mudariam a **temperatura** média anual e a **chuva** (pluviosidade) no mundo em três cenários de aquecimento global: **1,5 °C, 2 °C e 4 °C**. Quanto maior o aquecimento, mais regiões ficam muito mais quentes, e mais áreas ficam muito mais secas ou muito mais úmidas.\n\nA pergunta: que medida pode minimizar essas mudanças?",
        "O aquecimento global é causado principalmente pelo aumento dos **gases de efeito estufa**, sobretudo o **gás carbônico** (CO₂) liberado pela queima de combustíveis fósseis e pelo desmatamento. Para ficar no cenário de menor aquecimento, é preciso **controlar as emissões de carbono**. Resposta **D**.",
        {"A": "Expandir o transporte marítimo **aumentaria** a queima de combustíveis e as emissões.",
         "B": "Fluxos migratórios não reduzem o aquecimento; podem até ser consequência dele (refugiados climáticos).",
         "C": "Vulcões não são a causa do aquecimento atual, e monitorá-los não reduz a temperatura.",
         "E": "Termelétricas (sobretudo a carvão e gás) **emitem** muito CO₂. Priorizá-las pioraria o problema."},
        "Aquecimento global → **gases de efeito estufa** → **reduzir emissões**. Elimine qualquer alternativa que aumente a queima de combustíveis.",
        [rec("aquecimento", "correta"), rec("efeito_estufa", "analise"), rec("desc89", "E", "Descomplica")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Cenários do IPCC e controle das emissões de carbono"),
         cl(GEO, NAT, "Situação geral da atmosfera e classificação climática", "Mudanças na temperatura e na pluviosidade com o aquecimento global")],
        "**Objetivo:** relacionar cenários de aquecimento global à principal medida de mitigação.\n\n**O que facilita:** as alternativas erradas aumentam emissões ou não têm relação com o clima.\n\n**O que dificulta:** quase nada; os mapas são complexos, mas não é preciso lê-los em detalhe.\n\n**Dados do INEP:** habilidade H30 de Ciências Humanas; dificuldade facílima (nota equivalente 495).",
        "Projete os mapas e peça que a turma compare a situação do Brasil nos três cenários (temperatura e chuva). Discuta quais regiões ficariam mais secas e o que isso significaria para a agricultura e o abastecimento de água.",
        "O Acordo de Paris (2015) busca limitar o aquecimento a bem menos de 2 °C, de preferência 1,5 °C. O ano de 2024 foi o mais quente já registrado e o primeiro a superar, na média anual, 1,5 °C acima do nível pré-industrial, segundo os principais serviços climáticos.",
        recp("aquecimento", "efeito_estufa"),
        fontes(89)),
    "90": mc(
        "Em *Memórias póstumas de Brás Cubas*, o narrador confessa que não tinha filosofia: da universidade, decorou \"**só as fórmulas, o vocabulário, o esqueleto**\". Do latim, guardou \"três versos de Virgílio, dois de Horácio, uma dúzia de locuções morais e políticas, **para as despesas da conversação**\". De tudo colheu \"a **fraseologia, a casca, a ornamentação**\".\n\nA pergunta: por que essa descrição lembra os sofistas, criticados pelos filósofos gregos?",
        "Brás Cubas não busca a **verdade** nem o conhecimento: guarda frases de efeito para **impressionar nas conversas**. Os sofistas ensinavam a arte de **convencer pelo discurso**, e Sócrates e Platão os criticavam justamente por valorizarem a persuasão mais que a verdade. A semelhança está na **utilização persuasiva do discurso**. Resposta **B**.",
        {"A": "Elaborar conceitos é o que faziam os **filósofos** (Sócrates, Platão), justamente os críticos dos sofistas. Brás faz o contrário: decora fórmulas sem entendê-las.",
         "C": "Os rapsodos eram recitadores de poemas épicos (como os de Homero). Não têm relação com o uso que Brás faz das frases.",
         "D": "A investigação da *physis* (natureza) era própria dos filósofos pré-socráticos, não dos sofistas.",
         "E": "\"Expressão pictográfica da pólis\" não corresponde a nenhuma característica dos sofistas."},
        "**Sofistas** = mestres da retórica, da arte de convencer. **Sócrates e Platão** = busca da verdade. Se o personagem usa frases \"para as despesas da conversação\", ele está do lado da retórica.",
        [rec("sofistica", "correta"), rec("bras_cubas", "analise"), rec("retorica", "dica"), rec("desc90", "A", "Descomplica")],
        [cl(FIL, FILC, "Filosofia antiga", "Sofistas e a utilização persuasiva do discurso"),
         cl(FIL, FILC, "Lógica e argumentação", "Retórica × busca da verdade em Brás Cubas")],
        "**Objetivo:** relacionar um personagem literário à caracterização dos sofistas.\n\n**O que facilita:** a expressão \"para as despesas da conversação\".\n\n**O que dificulta:** é preciso conhecer a crítica de Sócrates e Platão aos sofistas; A atrai porque \"elaboração conceitual\" soa como filosofia em geral.\n\n**Dados do INEP:** habilidade H4 de Ciências Humanas; dificuldade difícil (nota equivalente 667).",
        "Mostre à turma exemplos atuais de \"frases de efeito\" usadas para impressionar (citações em redes sociais, discursos políticos) e discuta a diferença entre convencer e buscar a verdade. Leia um trecho do diálogo *Górgias*, de Platão.",
        "A preocupação com discursos que persuadem sem compromisso com a verdade voltou ao centro do debate com a desinformação nas redes sociais. A crítica de Platão aos sofistas é frequentemente lembrada nesse contexto.",
        recp("sofistica", "retorica", "bras_cubas"),
        fontes(90)),
}

salvar(PROVA, F)

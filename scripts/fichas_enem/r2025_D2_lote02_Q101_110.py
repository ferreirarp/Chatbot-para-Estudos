#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2025/enem-dia-2-16-11-2025-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2025"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2025/segundo-dia/{s}/"
W = "https://pt.wikipedia.org/wiki/"

for n in range(101, 111):
    novo(f"pol{n}", f"Resolução da questão {n} (caderno azul, Poliedro)", POL.format(n=n), "comentario")
D = {
    102: "que-acao-poderia-evitar-essa-intoxicacao",
    103: "essa-doenca-resulta-da-insuficiencia-funcional-de-qual-estrutura-celular",
    104: "qual-acao-mitigadora-auxilia-na-remocao-desse-gas-presente-na-atmosfera-reduzindo-seus-niveis",
    105: "para-o-ecossistema-aquatico-ineficiencia-sistema-de-agua-de-refrigeracao-tem-como-consequencia",
    106: "em-1909-representacoes-das-substancias-acido-nitrico-e-cloreto-de-calcio-tendo-por-base-essas",
    107: "qual-alternativa-representa-proporcao-fenotipica-da-prole-resultante-cruzamento-entre-individuo",
    109: "o-lcc-tecnico-e-produzido-por-meio-de-uma-reacao-organica-tipo",
    110: "massa-de-cobalto-60-em-miligrama-que-restara-ao-final-desse-tempo-e-mais-proxima-de",
}
for n, s in D.items():
    novo(f"des{n}", f"Questão {n} comentada (Descomplica)", DES.format(s=s), "comentario")
novo("mem108", "Resolução passo a passo da questão 108 (caderno azul)", "https://www.memorizevestibular.com/blog/questoes/enem-2025/dia-2-questao-108", "comentario")
novo("salinha108", "Questão 108: caixa no plano inclinado (explicação)", "https://salinhadobreno.com.br/questoes-enem-fisica/2025/questao-108-caixa-plano-inclinado/", "comentario")
novo("quanta108", "Questão 108 com gabarito (Quanta Aulas)", "https://quantaaulas.com/enem/questoes/2025-q108/", "comentario")
novo("vstiba106", "Resolução da questão 106 (Vstiba)", "https://www.vstiba.com/questoes/enem/2025/106", "comentario")
novo("elite109", "Questão 109 resolvida (Elite Campinas)", "https://sisq.elitecampinas.com.br/GabaritoVestibulares/VisualizarQuestao?id_questao_tipo=15834", "comentario")
novo("elite110", "Questão 110 resolvida (Elite Campinas)", "https://sisq.elitecampinas.com.br/GabaritoVestibulares/VisualizarQuestao?id_questao_tipo=15833", "comentario")
novo("yt101", "Vídeo: questão 101 resolvida (olhos vermelhos nas fotos)", "https://www.youtube.com/watch?v=IivbXe0FheI", "video")
novo("yt105", "Vídeo: questão 105 resolvida (usinas termonucleares)", "https://www.youtube.com/watch?v=wu4vDWuZfR4", "video")
novo("yt107", "Vídeo: questão 107 resolvida (Memorize)", "https://www.youtube.com/watch?v=mh3YTBc00rE", "video")
novo("yt109", "Vídeo: questão 109 resolvida (Memorize)", "https://www.youtube.com/watch?v=DD4wF0V4-oA", "video")
novo("olhos_vermelhos", "Efeito dos olhos vermelhos", W + "Efeito_dos_olhos_vermelhos", "wikipedia")
novo("flash", "Flash (fotografia)", W + "Flash_(fotografia)", "wikipedia")
novo("tetrodotoxina", "Tetrodotoxina", W + "Tetrodotoxina", "wikipedia")
novo("baiacu", "Baiacu", W + "Baiacu", "wikipedia")
novo("lisossomo", "Lisossomo", W + "Lisossomo", "wikipedia")
novo("poluicao_termica", "Poluição térmica", W + "Polui%C3%A7%C3%A3o_t%C3%A9rmica", "wikipedia")
novo("codominancia", "Codominância", W + "Codomin%C3%A2ncia", "wikipedia")
novo("dominancia_incompleta", "Dominância incompleta", W + "Domin%C3%A2ncia_incompleta", "wikipedia")
novo("atrito", "Atrito", W + "Atrito", "wikipedia")
novo("coef_atrito", "Coeficiente de atrito", W + "Coeficiente_de_atrito", "wikipedia")
novo("descarboxilacao", "Descarboxilação", W + "Descarboxila%C3%A7%C3%A3o", "wikipedia")
novo("meia_vida", "Meia-vida", W + "Meia-vida", "wikipedia")
novo("radioatividade", "Radioatividade", W + "Radioatividade", "wikipedia")

F = {
    "101": mc(
        "Em fotos antigas com **flash**, as pessoas às vezes saem com os **olhos vermelhos**. O texto explica: a luz do flash entra no olho e é **refletida** por uma região cheia de **vasos sanguíneos** (o fundo do olho).\n\nA pergunta: por que isso acontece mais **à noite** ou em lugares **pouco iluminados**?",
        "No escuro, a **pupila se dilata** (abre) para deixar entrar mais luz. O flash é rápido demais para a pupila ter tempo de fechar. Então uma **grande quantidade de luz** atravessa a pupila aberta, chega à **retina**, bate no fundo do olho, rico em sangue, e volta para a câmera com cor **vermelha**. Resposta **A**.",
        {"B": "No escuro a pupila fica **dilatada**, não retraída. Pupila retraída é o que acontece em ambiente claro, e aí o efeito diminui.",
         "C": "Erra o estado da pupila (no escuro ela dilata) e inventa uma \"luz vermelha\" chegando aos bastonetes. O vermelho vem da reflexão nos vasos sanguíneos, não de um filtro de cor.",
         "D": "Pupila retraída deixaria entrar **menos** luz, o que reduziria o efeito. E a cor do reflexo não depende de faltar azul ou verde nos cones.",
         "E": "Acerta que a pupila está dilatada, mas a explicação é outra: o efeito acontece porque **entra mais luz**, não porque falta luz azul e verde nos bastonetes."},
        "Pupila funciona como o **diafragma** de uma câmera: escuro → abre; claro → fecha. Mais abertura = mais luz entrando (e saindo refletida).",
        [rec("olhos_vermelhos", "correta"), rec("flash", "dica"), rec("pol101", "analise", "Poliedro"), rec("yt101", "B")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Reflexão e refração", "Reflexão da luz do flash no fundo do olho (efeito olhos vermelhos)"),
         cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Reflexo pupilar: dilatação da pupila no escuro")],
        "**Objetivo:** relacionar a abertura da pupila à quantidade de luz que entra no olho.\n\n**O que facilita:** é uma situação do cotidiano; muita gente já viu foto com olho vermelho.\n\n**O que dificulta:** as alternativas misturam termos de fisiologia (cones, bastonetes, luz azul e verde) que soam técnicos e atraem quem não decide primeiro se a pupila está aberta ou fechada.\n\n**Dados do INEP:** habilidade H22; dificuldade mediana.",
        "Em duplas, um aluno fecha os olhos por 30 segundos e o outro observa a pupila quando ele os abre perto de uma janela: ela é grande e logo diminui. Depois explique por que câmeras modernas disparam pequenos flashes antes da foto (para a pupila fechar antes do flash principal).",
        "Celulares e câmeras atuais já trazem a função \"redução de olhos vermelhos\", que dispara luzes antes da foto, e programas que corrigem a cor depois. O mesmo reflexo do fundo do olho é usado no **teste do olhinho** em recém-nascidos.",
        recp("olhos_vermelhos", "flash"),
        (POL.format(n=101), "https://www.youtube.com/watch?v=IivbXe0FheI")),
    "102": mc(
        "O sashimi de **baiacu** (peixe cru) é uma comida muito apreciada no Japão, mas pode matar por parada respiratória. O peixe tem a **tetrodotoxina**, uma neurotoxina **termoestável** (não é destruída pelo calor) que fica nas **gônadas e vísceras** (órgãos internos).\n\nA pergunta: que ação evitaria a intoxicação?",
        "Se o veneno está **nos órgãos internos**, o perigo é ele passar para a carne que vai ser comida. A solução é **retirar os órgãos sem rompê-los**, para que a toxina não contamine o filé. Por isso no Japão só cozinheiros com licença especial podem preparar o baiacu. Resposta **E**.",
        {"A": "Pelo texto, a toxina é produzida e guardada pelo próprio peixe; criar em cativeiro não muda isso.",
         "B": "O tipo de pesca não muda a presença da toxina nos órgãos do peixe.",
         "C": "O texto avisa que a toxina é **termoestável**: cozinhar ou fritar **não** a destrói. É a armadilha principal da questão.",
         "D": "Higiene evita contaminação por micróbios, mas a tetrodotoxina já está no peixe; ela não vem de sujeira."},
        "Grife as palavras do texto que **eliminam** alternativas: \"termoestável\" derruba o cozimento; \"gônadas e vísceras\" diz onde está o perigo.",
        [rec("tetrodotoxina", "correta"), rec("baiacu", "dica"), rec("pol102", "C", "Poliedro"), rec("des102", "analise", "Descomplica")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Prevenção de intoxicação por tetrodotoxina no preparo do baiacu"),
         cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Neurotoxina que causa parada respiratória")],
        "**Objetivo:** propor uma medida de prevenção coerente com as informações do texto.\n\n**O que facilita:** o texto dá a localização da toxina e informa que ela resiste ao calor.\n\n**O que dificulta:** C e D parecem \"regras de segurança alimentar\" conhecidas e atraem quem não usa a palavra \"termoestável\".\n\n**Observação:** a Wikipédia informa que a tetrodotoxina é produzida por bactérias e acumulada pelo animal; o enunciado simplifica dizendo que o peixe a produz. Para resolver, vale o que está no texto.\n\n**Dados do INEP:** H30; fácil.",
        "Compare três situações: carne malcozida (o calor resolve), baiacu (o calor não resolve) e cogumelos venenosos (não se come). Peça que os alunos expliquem por que \"cozinhar bem\" não serve para tudo.",
        "Casos de intoxicação por baiacu também acontecem no litoral brasileiro, geralmente com pescadores que preparam o peixe em casa. Não existe antídoto específico; o tratamento é dar suporte à respiração até a toxina ser eliminada.",
        recp("tetrodotoxina", "baiacu"),
        (POL.format(n=102), DES.format(s=D[102]))),
    "103": mc(
        "A falta da enzima **lipase ácida** causa uma doença em que as células **não conseguem degradar** colesterol esterificado nem triglicerídeos. Essas gorduras se acumulam em vários órgãos, principalmente no fígado.\n\nA pergunta: qual estrutura celular está funcionando mal?",
        "Quem faz a **digestão dentro da célula** são os **lisossomos**: bolsinhas cheias de enzimas que funcionam em **meio ácido**. A lipase ácida é uma dessas enzimas. Sem ela, o lisossomo recebe as gorduras mas não consegue quebrá-las, e elas se acumulam. Resposta **A**.",
        {"B": "Ribossomos **fabricam** proteínas; não degradam gorduras.",
         "C": "Mitocôndrias fazem a respiração celular e produzem energia; não são o lugar onde o colesterol esterificado é digerido.",
         "D": "Peroxissomos oxidam alguns ácidos graxos e decompõem água oxigenada, mas não têm a lipase **ácida** citada no texto.",
         "E": "O retículo endoplasmático liso **produz** lipídios; o problema descrito é de **degradação**."},
        "Viu \"enzima que degrada\" + \"ácida\"? Pense em **lisossomo**, o \"estômago\" da célula.",
        [rec("lisossomo", "correta"), rec("pol103", "analise", "Poliedro"), rec("des103", "D", "Descomplica")],
        [cl(BIO, "Moléculas, células e tecidos", "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Lisossomos e digestão intracelular de lipídios"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Aspectos genéticos do funcionamento do corpo humano", "Doença de depósito por deficiência de enzima lisossômica")],
        "**Objetivo:** associar a função de uma enzima à organela em que ela atua.\n\n**O que facilita:** a palavra \"ácida\" e o verbo \"degradar\".\n\n**O que dificulta:** peroxissomos e mitocôndrias também participam do metabolismo de lipídios, o que confunde quem só associa \"gordura\" a uma organela.\n\n**Dados do INEP:** H14; difícil.",
        "Monte com a turma um quadro \"organela → verbo\": ribossomo **fabrica** proteína, REL **fabrica** lipídio, mitocôndria **libera** energia, lisossomo **digere**, peroxissomo **oxida**. Depois apresente doenças de depósito lisossômico como exemplos do que acontece quando uma enzima falta.",
        "Doenças raras causadas por falta de enzimas lisossômicas podem hoje ser tratadas, em alguns casos, com reposição da enzima por via venosa. O acesso a esses remédios caros é tema frequente de debates sobre o SUS.",
        recp("lisossomo"),
        (POL.format(n=103), DES.format(s=D[103]))),
    "104": mc(
        "O texto (da BBC) diz que o CO₂ na atmosfera aumentou 50% e que o planeta já esquentou cerca de 1,2 °C desde o século XIX. Os países precisam de **ações mitigadoras** que reduzam as emissões **e também** os níveis de CO₂ já presentes no ar.\n\nA pergunta: qual ação **remove** CO₂ da atmosfera?",
        "Remover é diferente de \"não emitir\". A única alternativa que **tira** CO₂ do ar é **plantar árvores**: na **fotossíntese**, as plantas absorvem CO₂ e usam o carbono para formar seu corpo (madeira, folhas, raízes). Uma floresta em crescimento funciona como um **sumidouro de carbono**. Resposta **A**.",
        {"B": "Usinas eólicas **evitam novas emissões**, mas não retiram o CO₂ que já está no ar.",
         "C": "Energia solar também só **reduz emissões** futuras; não remove CO₂ existente.",
         "D": "Deixar o petróleo e o carvão no solo evita emissões, mas não diminui o que já foi emitido.",
         "E": "Menos lixo reduz emissões (principalmente de metano nos aterros), mas não absorve CO₂ da atmosfera."},
        "Leia o verbo do comando: **remover**. Só processos que **absorvem** CO₂ (fotossíntese) servem. Os outros apenas **param de emitir**.",
        [rec("sequestro_c", "correta"), rec("ciclo_carbono", "dica"), rec("efeito_estufa", "B"), rec("pol104", "analise", "Poliedro"), rec("des104", "E", "Descomplica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Mitigação: remoção de CO₂ por reflorestamento"),
         cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Fotossíntese como sumidouro de carbono")],
        "**Objetivo:** diferenciar ações que reduzem emissões de ações que removem CO₂ da atmosfera.\n\n**O que facilita:** todas as alternativas são \"boas para o clima\", mas só uma tem mecanismo de absorção.\n\n**O que dificulta:** quem não lê o verbo \"remoção\" pode achar que várias alternativas estão certas.\n\n**Dados do INEP:** H4; fácil.",
        "Peça que os alunos separem as alternativas em duas colunas: \"para de emitir\" e \"tira do ar\". Depois discuta: por que só plantar árvores não resolve, se continuarmos emitindo? Use a imagem de uma banheira com a torneira aberta.",
        "As metas do Acordo de Paris falam em limitar o aquecimento a 1,5 °C. O Brasil, por ter grandes florestas, tem papel central: reduzir o desmatamento e restaurar áreas degradadas são as principais apostas do país para cumprir seus compromissos climáticos.",
        recp("sequestro_c", "ciclo_carbono", "aquecimento"),
        (POL.format(n=104), DES.format(s=D[104]))),
    "105": mc(
        "O esquema mostra uma usina termonuclear com três circuitos de água: o **primário** (amarelo, passa pelo reator), o **secundário** (azul, vira vapor e move a turbina) e o **sistema de refrigeração** (verde), que pega água fria de um rio, lago ou mar, resfria o condensador e devolve essa água **mais quente** ao ambiente.\n\nA pergunta: se a refrigeração funcionar mal, qual a consequência para o ecossistema aquático?",
        "Se a refrigeração é ineficiente, a água devolvida ao ambiente sai **quente demais**: é a **poluição térmica**. Gases se dissolvem **menos** em água quente (pense no refrigerante quente, que perde gás mais rápido). Com a água aquecida, há **menos oxigênio dissolvido**, e peixes e outros organismos aquáticos podem morrer por falta de O₂. Resposta **E**.",
        {"A": "O problema é de temperatura, não de acidez. Não há substância ácida sendo lançada na água.",
         "B": "O sistema de refrigeração devolve água, não gases poluentes.",
         "C": "O combustível nuclear fica no circuito primário, dentro do vaso de contenção; a água de refrigeração não tem contato com ele.",
         "D": "Os três circuitos são **separados**: a água de refrigeração não passa pelo reator, então não carrega material radioativo. A questão fala só de uma falha de eficiência térmica."},
        "Nas questões de usina e ambiente aquático, \"água quente\" quase sempre leva a **menos O₂ dissolvido**. Gás + calor = menos solubilidade.",
        [rec("poluicao_termica", "correta"), rec("pol105", "analise", "Poliedro"), rec("des105", "D", "Descomplica"), rec("yt105", "dica")],
        [cl(QUI, "Água", "Solubilidade", "Solubilidade do O₂ diminui com o aumento da temperatura"),
         cl(QUI, "Energias Químicas no Cotidiano", "Vantagens e desvantagens do uso de energia nuclear", "Poluição térmica causada por usinas termonucleares"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Poluição térmica e falta de oxigênio para organismos aquáticos")],
        "**Objetivo:** relacionar aumento de temperatura da água à menor solubilidade de gases e ao impacto ecológico.\n\n**O que facilita:** o texto já usa a expressão \"poluição térmica\".\n\n**O que dificulta:** a palavra \"nuclear\" puxa a atenção para D (radiação), mesmo o esquema mostrando circuitos separados.\n\n**Dados do INEP:** H23; difícil.",
        "Experimento simples: dois copos de refrigerante, um gelado e um em temperatura ambiente; observe qual solta gás mais rápido. Depois leve a ideia para o oxigênio dos rios e discuta por que peixes morrem em lagoas aquecidas no verão.",
        "As usinas de Angra dos Reis (RJ) usam água do mar para refrigeração. O monitoramento da temperatura da água devolvida ao mar faz parte do licenciamento ambiental dessas usinas.",
        recp("poluicao_termica"),
        (POL.format(n=105), DES.format(s=D[105]), "https://www.youtube.com/watch?v=wu4vDWuZfR4")),
    "106": mc(
        "Uma foto de 1909 mostra uma lousa com equações químicas escritas do jeito antigo. Duas diferenças em relação a hoje:\n1. o nitrogênio era o **azoto**, símbolo **Az**;\n2. os números que hoje vão **embaixo** (índices) eram escritos **em cima**, como expoentes: AzO² (hoje NO₂), H²SO⁴ (hoje H₂SO₄), MgCl² (hoje MgCl₂). O nitrato de sódio era NaAzO³ (hoje NaNO₃).\n\nA pergunta: como seriam escritos o **ácido nítrico** e o **cloreto de cálcio** em 1909?",
        "Faça a \"tradução\" em dois passos:\n- **Ácido nítrico** hoje é **HNO₃**. Trocando N por Az e passando o índice para cima: **HAzO³**.\n- **Cloreto de cálcio** hoje é **CaCl₂** (o cálcio forma Ca²⁺ e precisa de dois Cl⁻). Passando o índice para cima: **CaCl²**.\n\nResposta **A**.",
        {"B": "Troca a posição do número: o 3 é do oxigênio (HNO₃), não do nitrogênio. E em CaCl₂ o 2 é do cloro, não do cálcio.",
         "C": "H³AzO⁴ seria o análogo do ácido fosfórico (H₃PO₄), não do nítrico. E CaCl ignora a carga 2+ do cálcio.",
         "D": "KCl² usa o potássio (K), não o cálcio (Ca). E o 3 do ácido nítrico está no lugar errado.",
         "E": "HAzO² corresponderia ao ácido nitroso (HNO₂), e KCl é cloreto de **potássio**."},
        "Escreva primeiro a fórmula **atual** e só depois aplique as regras de \"tradução\" do texto. Cuidado com Ca (cálcio) × K (potássio).",
        [rec("pol106", "correta", "Poliedro"), rec("des106", "analise", "Descomplica"), rec("vstiba106", "B", "Vstiba")],
        [cl(QUI, "Representação das transformações químicas", "Fórmulas químicas", "Leitura de fórmulas em notação histórica (azoto, índices como expoentes)"),
         cl(QUI, "Água", "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "Fórmulas do ácido nítrico e do cloreto de cálcio")],
        "**Objetivo:** aplicar uma regra de representação nova a fórmulas conhecidas.\n\n**O que facilita:** o texto dá exemplos suficientes (AzO², NaAzO³) para descobrir a regra.\n\n**O que dificulta:** é preciso saber as fórmulas atuais de HNO₃ e CaCl₂ e não confundir Ca com K. A foto da lousa também traz MgCl² e H²SO⁴, que ajudam quem observa.\n\n**Dados do INEP:** H3; dificuldade mediana.",
        "Mostre a lousa de 1909 e peça que os alunos \"traduzam\" todas as equações para a notação atual. Comente a origem do nome azoto (do grego, \"sem vida\"), que sobrevive em palavras como \"azida\" e \"composto azo\".",
        "A IUPAC continua atualizando regras de nomenclatura e símbolos; os nomes dos elementos mais recentes da tabela (como o nihônio e o oganessônio) foram aprovados em 2016. A linguagem química também tem história.",
        recp("pol106", "des106"),
        (POL.format(n=106), DES.format(s=D[106]), "https://www.vstiba.com/questoes/enem/2025/106")),
    "107": mc(
        "A figura mostra um cruzamento de insetos:\n- **pais:** macho com **quatro bolinhas** × fêmea com **um traço vertical**;\n- **primeira geração (F1):** machos e fêmeas com **as duas marcas juntas** (bolinhas + traço).\n\nA pergunta: qual a proporção de fenótipos dos filhotes do cruzamento entre dois indivíduos da F1?",
        "Na F1 aparecem **as duas características ao mesmo tempo**, sem mistura: é **codominância**. Chamando os alelos de B (bolinhas) e T (traço):\n- pais: BB × TT → F1: todos **BT** (bolinhas + traço);\n- F1 × F1: BT × BT → **1 BB : 2 BT : 1 TT**.\n\nEm fenótipos: **1 com bolinhas : 2 com bolinhas e traço : 1 com traço**. É o que mostra a alternativa **E** (uma de cada tipo \"puro\" e duas com as duas marcas).",
        {"A": "Todos com bolinhas seria o resultado se \"bolinhas\" fosse dominante e os pais fossem homozigotos, mas a F1 mostra as duas marcas juntas.",
         "B": "Todos com traço também ignora que a F1 expressa as duas características.",
         "C": "Todos com as duas marcas repetiria a F1. Mas, cruzando dois heterozigotos, os alelos se separam e reaparecem os tipos \"puros\" dos avós.",
         "D": "Metade bolinhas e metade traço esquece os heterozigotos (BT), que são a maior parte da prole (2 em 4)."},
        "Filho com **as duas características dos pais ao mesmo tempo** = codominância. Cruzando dois heterozigotos, a proporção é **1 : 2 : 1**, e o fenótipo do meio é o heterozigoto.",
        [rec("codominancia", "correta"), rec("dominancia_incompleta", "dica"), rec("mendeliana", "C"), rec("pol107", "analise", "Poliedro"), rec("yt107", "D")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Codominância: proporção 1:2:1 no cruzamento de heterozigotos")],
        "**Objetivo:** reconhecer codominância a partir de figuras e prever a proporção fenotípica da F2.\n\n**O que facilita:** a figura é clara: a F1 tem as duas marcas.\n\n**O que dificulta:** a questão não usa nenhum termo de genética; o aluno precisa identificar sozinho o tipo de herança. Quem usa a regra \"3:1\" da dominância completa não encontra essa proporção nas alternativas e pode chutar C ou D.\n\n**Dados do INEP:** H13; dificuldade mediana.",
        "Use contas coloridas ou tampinhas: cada aluno sorteia um alelo de cada \"pai\" BT e monta o filhote. Junte os resultados da turma e compare com 1:2:1. Depois contraste codominância (as duas marcas aparecem) com dominância incompleta (marca intermediária).",
        "O exemplo humano mais conhecido de codominância é o grupo sanguíneo AB: a pessoa produz os antígenos A e B ao mesmo tempo. Isso importa para transfusões e doação de sangue.",
        recp("codominancia", "dominancia_incompleta", "mendeliana"),
        (POL.format(n=107), DES.format(s=D[107]), "https://www.youtube.com/watch?v=mh3YTBc00rE")),
    "108": mc(
        "Um trabalhador arrasta uma caixa por um **plano inclinado** do primeiro ao segundo piso. Ele começa com uma força **grande** e depois **diminui a força**, puxando devagar. A caixa **nunca para** e a **rugosidade** das superfícies é a mesma em todo o caminho.\n\nA pergunta: qual gráfico mostra a força de **atrito** na caixa durante a subida do plano inclinado?",
        "Como a caixa está **sempre deslizando**, o atrito é **cinético**: F_at = μ · N.\n- μ (rugosidade) não muda, diz o texto;\n- no plano inclinado, a normal é N = m · g · cos θ, e massa, gravidade e inclinação não mudam.\n\nEntão o atrito é **constante**: uma linha reta horizontal. A força do trabalhador muda, mas o atrito cinético **não depende** dela (a força é paralela ao deslocamento, então não altera a normal). Resposta **C**.",
        {"A": "Mostra o atrito caindo e depois subindo. Nada no plano inclinado muda μ ou N para isso acontecer.",
         "B": "Mostra um pico e depois um valor menor. Isso lembra a passagem de atrito estático para cinético, mas a caixa já entra no plano em movimento.",
         "D": "Copia o comportamento da **força do trabalhador** (alta e depois diminuindo). O atrito cinético não acompanha a força aplicada.",
         "E": "Também mistura a força aplicada com o atrito. Reduzir a força muda a aceleração da caixa, não o atrito."},
        "Atrito **cinético** depende só de **μ** e da **normal**. Se nenhum dos dois muda, o atrito é constante, não importa quanto se puxe.",
        [rec("atrito", "correta"), rec("coef_atrito", "dica"), rec("mem108", "analise", "Memorize Vestibular"), rec("salinha108", "D", "Salinha do Breno"), rec("quanta108", "B", "Quanta Aulas")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força de atrito, força peso, força normal de contato e tração", "Atrito cinético constante no plano inclinado (F_at = μ·m·g·cos θ)"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura de gráfico força × tempo")],
        "**Objetivo:** reconhecer que o atrito cinético independe da força aplicada e da velocidade.\n\n**O que facilita:** o texto avisa que a rugosidade não muda e que a caixa não para.\n\n**O que dificulta:** o enunciado descreve com detalhes a força do trabalhador mudando, o que leva o aluno a achar que o atrito também muda (D e E). Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H3; dificílima.",
        "Puxe um livro sobre a mesa com um dinamômetro (ou um elástico) em velocidade constante e depois acelerando: a leitura muda, mas explique que a parte do atrito é a mesma. Faça o diagrama de forças no plano inclinado com a turma, mostrando que a força aplicada não tem componente perpendicular ao plano.",
        "Rampas de acessibilidade e de carga seguem normas de inclinação máxima. Uma rampa mais íngreme reduz a normal (cos θ menor), mas aumenta muito a parcela do peso que precisa ser vencida.",
        recp("atrito", "coef_atrito"),
        ("https://www.memorizevestibular.com/blog/questoes/enem-2025/dia-2-questao-108", "https://salinhadobreno.com.br/questoes-enem-fisica/2025/questao-108-caixa-plano-inclinado/", "https://quantaaulas.com/enem/questoes/2025-q108/", POL.format(n=108))),
    "109": mc(
        "O líquido da casca da castanha de caju (**LCC**) tem **ácido anacárdico**. Aquecido a 180–200 °C, ele vira **cardanol** (o \"LCC técnico\"). O esquema mostra: o ácido anacárdico tem um grupo **–COOH** (ácido carboxílico) ligado ao anel; o cardanol é a mesma molécula **sem esse grupo**, e aparece **CO₂** como produto.\n\nA pergunta: que tipo de reação é essa?",
        "Compare as duas estruturas: a única diferença é que o grupo **carboxila (–COOH)** saiu da molécula na forma de **CO₂**, e um H ficou no lugar. Perder o grupo carboxila liberando CO₂ é uma **descarboxilação** (des = retirar; carboxila = o grupo –COOH). Resposta **E**.",
        {"A": "Hidrólise é quebra de uma molécula **pela água**. A água não aparece no esquema.",
         "B": "Fenilação seria **acrescentar** um grupo fenil (anel benzênico). O anel já estava lá; nada foi acrescentado.",
         "C": "Esterificação é ácido + álcool formando **éster** e água. Não há éster no produto.",
         "D": "Hidrogenação é adicionar H₂ a ligações duplas. A cadeia C₁₅H₃₁ é igual antes e depois."},
        "Em reações orgânicas, **compare reagente e produto** e veja o que entrou ou saiu. Saiu CO₂ de um –COOH? **Descarboxilação**.",
        [rec("descarboxilacao", "correta"), rec("pol109", "analise", "Poliedro"), rec("des109", "C", "Descomplica"), rec("yt109", "dica"), rec("elite109", "D", "Elite Campinas")],
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Ácido carboxílico e fenol: descarboxilação do ácido anacárdico"),
         cl(QUI, "Transformações Químicas", "Reações químicas", "Identificação do tipo de reação orgânica pelo esquema")],
        "**Objetivo:** classificar uma reação orgânica comparando reagente e produto.\n\n**O que facilita:** o CO₂ está desenhado no produto.\n\n**O que dificulta:** a molécula é grande e a cadeia C₁₅H₃₁ intimida; quem não sabe o nome das reações não consegue relacionar a perda de CO₂ ao termo certo.\n\n**Dados do INEP:** H27; dificuldade mediana.",
        "Monte um \"dicionário de reações\" com a turma: o prefixo/sufixo e o que entra ou sai (hidr-: água ou H₂; des-: retira; -ação: processo). Depois aplique a outros exemplos: descarboxilação na fermentação alcoólica, hidrogenação de óleos na margarina.",
        "O LCC é um subproduto do agronegócio do caju, forte no Ceará e no Rio Grande do Norte. O cardanol é estudado para fabricar resinas, tintas e aditivos, aproveitando um resíduo que antes era descartado.",
        recp("descarboxilacao"),
        (POL.format(n=109), DES.format(s=D[109]), "https://sisq.elitecampinas.com.br/GabaritoVestibulares/VisualizarQuestao?id_questao_tipo=15834")),
    "110": mc(
        "O **cobalto-60** é usado em medicina (diagnóstico e tratamento do câncer). Sua **meia-vida** é de **5,3 anos**: a cada 5,3 anos, metade da amostra se desintegra. Um frasco com **2,00 mg** fica guardado por **26,5 anos**.\n\nA pergunta: quanto cobalto-60 sobra?",
        "**1. Quantas meias-vidas?** 26,5 ÷ 5,3 = **5**.\n\n**2. Dividindo por 2 cinco vezes:**\n2,00 → 1,00 → 0,50 → 0,25 → 0,125 → **0,0625 mg**.\n\nOu direto: 2,00 ÷ 2⁵ = 2,00 ÷ 32 ≈ **0,06 mg**. Resposta **E**.",
        {"A": "Seria o caso se nada tivesse se desintegrado.",
         "B": "1,00 mg é o que sobra depois de **uma** meia-vida (5,3 anos), não de cinco.",
         "C": "0,40 mg vem de dividir 2,00 por 5 (o número de meias-vidas). Mas o decaimento é por **metades sucessivas**, não uma divisão simples.",
         "D": "0,13 mg (0,125) corresponde a **quatro** meias-vidas. Faltou a última divisão."},
        "Meia-vida: conte **quantas** cabem no tempo dado e **divida por 2** esse mesmo número de vezes. Nunca divida pelo número de meias-vidas.",
        [rec("meia_vida", "correta"), rec("radioatividade", "dica"), rec("pol110", "analise", "Poliedro"), rec("des110", "C", "Descomplica"), rec("elite110", "D", "Elite Campinas")],
        [cl(QUI, "Transformações Químicas e Energia", "Desintegração radioativa e radioisótopos", "Meia-vida do cobalto-60: cálculo da massa restante"),
         cl("Matemática", "Conhecimentos numéricos", "sequências e progressões", "Divisões sucessivas por 2 (progressão geométrica de razão 1/2)")],
        "**Objetivo:** calcular a massa restante de um radioisótopo após um número inteiro de meias-vidas.\n\n**O que facilita:** 26,5 é exatamente 5 × 5,3.\n\n**O que dificulta:** as alternativas C e D foram montadas com os erros mais comuns (dividir por 5; parar uma divisão antes).\n\n**Dados do INEP:** H22; dificuldade mediana.",
        "Simulação com moedas ou M&Ms: cada aluno joga 32 moedas, retira as \"caras\" (decaídas) e repete. Em cinco rodadas, sobra cerca de uma moeda. A turma visualiza o decaimento por metades e o caráter aleatório da desintegração.",
        "O cobalto-60 também é usado para esterilizar materiais hospitalares e irradiar alimentos. Fontes de cobalto-60 descartadas sem controle já causaram acidentes; o caso do césio-137 em Goiânia (1987) é o exemplo brasileiro mais lembrado de perigo com fontes radioativas abandonadas.",
        recp("meia_vida", "radioatividade"),
        (POL.format(n=110), DES.format(s=D[110]), "https://sisq.elitecampinas.com.br/GabaritoVestibulares/VisualizarQuestao?id_questao_tipo=15833")),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 91 a 100."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
ASS = "https://plataformaassaad.com.br/?p={p}"
AGQ = "https://projetoagathaedu.com.br/questoes-enem/resolucao-quimica/por-ano/2022-2.php"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão (questão -> id do post)
PID = {91: 19161, 92: 19163, 93: 19165, 94: 19167, 95: 19169, 96: 19200, 97: 19202, 98: 19205, 99: 19204, 100: 19203}
for n, p in PID.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2022 PPL, dia 2: resolução comentada (Plataforma Assaad)", ASS.format(p=p), "comentario")
novo("agq22", "Química no ENEM PPL 2022: questões resolvidas (Projeto Agatha Edu)", AGQ, "comentario")
novo("ag_dioptro", "Dioptro plano: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/optica/dioptro-plano.php", "comentario")
# leitura de apoio
novo("amalgama", "Amálgama (InfoEscola)", "https://www.infoescola.com/quimica/amalgama/", "artigo")
novo("conducao", "Condução térmica (Prepara Enem)", "https://www.preparaenem.com/fisica/conducao-termica.htm", "artigo")
novo("fenois", "Fenóis (InfoEscola)", "https://www.infoescola.com/quimica/fenois/", "artigo")
novo("ind_refr", "Índice de refração (Prepara Enem)", "https://www.preparaenem.com/fisica/indice-refracao.htm", "artigo")
novo("cond_sol", "Condutividade elétrica das soluções (Prepara Enem)", "https://www.preparaenem.com/quimica/condutividade-eletrica-das-solucoes.htm", "artigo")
novo("inmetro_led", "Cartilha do Inmetro sobre lâmpadas LED (PDF)", "https://www.gov.br/inmetro/pt-br/centrais-de-conteudo/publicacoes/cartilhas/lampadaled.pdf", "apostila")


def fontes(n, *extra):
    return (ASS.format(p=PID[n]),) + extra


F = {
    "91": mc(
        "Em 2013, a União Europeia proibiu por dois anos três inseticidas que estavam matando milhares de **abelhas**. O texto lembra que as abelhas têm papel importante na agricultura e, por isso, na produção de alimentos.\n\nA pergunta: por que a morte das abelhas afeta a produção de alimentos agrícolas?",
        "Grande parte do que comemos são **frutos e sementes**, e eles se formam a partir das **flores**, depois que o pólen chega ao lugar certo da flor (a **polinização**). As abelhas são as principais polinizadoras de muitas culturas. Menos abelhas → **menos polinização** → menos frutos e sementes. Resposta **B**.",
        {"A": "O mel cai junto, mas o texto fala da produção de **alimentos agrícolas**, que depende da polinização das lavouras, não do mel.",
         "C": "Abelhas mortas não \"contaminam\" o solo de forma relevante; a perda é a do serviço que elas prestavam vivas.",
         "D": "Resíduos de inseticida nos alimentos são outro problema, mas não explicam o papel das **abelhas** na produção, que é o foco do texto.",
         "E": "Mudanças na cadeia alimentar podem acontecer, mas o efeito **direto** sobre a agricultura é a falta de polinizadores."},
        "Pergunte: **o que a abelha faz pela planta?** Ela leva o pólen de flor em flor. Sem isso, muitas plantas não formam fruto.",
        [rec("polinizador", "correta"), rec("pesticida", "D"), rec("ass91", "analise", "Plataforma Assaad")],
        [cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Polinização por abelhas e produção agrícola"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Inseticidas e declínio de polinizadores")],
        "**Objetivo:** relacionar a morte de polinizadores à queda na produção de alimentos.\n\n**O que facilita:** a ligação abelha-flor é muito conhecida.\n\n**O que dificulta:** \"redução da produção de mel\" (A) é uma consequência real e atrai quem não lê \"alimentos agrícolas\".\n\n**Dados do INEP:** habilidade H10 (analisar perturbações ambientais e seus efeitos); fácil.",
        "Peça que os alunos listem os alimentos do almoço e marquem quais vêm de frutos ou sementes que dependem de polinização (tomate, café, feijão, maçã...). A lista costuma surpreender.",
        "Os inseticidas da notícia são **neonicotinoides**. A União Europeia ampliou a restrição em 2018, e o tema segue em debate no Brasil, onde parte desses produtos continua registrada.",
        recp("polinizador", "pesticida"),
        fontes(91)),
    "92": mc(
        "Uma lâmpada **incandescente de 60 W** foi trocada por uma **LED de 8 W**. Ela fica acesa **8 horas por dia**.\n\nA pergunta: quanto se economiza de energia, em **kWh**, em **30 dias**?",
        "**1. Diferença de potência:** 60 − 8 = **52 W**.\n\n**2. Tempo de uso no mês:** 8 h/dia × 30 dias = **240 h**.\n\n**3. Energia economizada:** E = P·t = 52 W × 240 h = 12.480 Wh = **12,48 kWh** (divide por 1.000 para passar de Wh para kWh). Resposta **D**.",
        {"A": "0,24 kWh = 8 W × 30 h ÷ 1.000: é o consumo da LED esquecendo as 8 horas por dia (como se ficasse acesa 1 h por dia).",
         "B": "1,80 kWh = 60 W × 30 h ÷ 1.000: consumo da incandescente, também esquecendo as 8 horas por dia.",
         "C": "1,92 kWh = 8 W × 240 h ÷ 1.000 é o **consumo da LED** no mês, não a redução.",
         "E": "14,40 kWh = 60 W × 240 h ÷ 1.000 é o **consumo da incandescente** no mês. A pergunta quer a diferença."},
        "Energia = potência × tempo. Watt × hora dá Wh; divida por 1.000 para ter kWh. E leia o que se pede: **redução** = diferença.",
        [rec("ass92", "correta", "Plataforma Assaad"), rec("inmetro_led", "dica")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Economia em kWh ao trocar lâmpada incandescente por LED")],
        "**Objetivo:** calcular energia elétrica (E = P·t) e comparar dois aparelhos.\n\n**O que facilita:** números redondos e uma só fórmula.\n\n**O que dificulta:** C e E são os consumos de cada lâmpada (contas conferidas); A e B saem de esquecer as 8 h diárias (conferidas).\n\n**Dados do INEP:** H23 (avaliar métodos de geração e uso de energia); dificuldade mediana.",
        "Leve uma conta de luz e peça que a turma calcule quanto custaria, em reais, a economia da questão com a tarifa da conta. Depois façam o mesmo para todas as lâmpadas da casa.",
        "A venda de lâmpadas incandescentes de uso geral foi encerrada gradualmente no Brasil entre 2012 e 2016, por exigência de eficiência energética, o que abriu espaço para as LEDs.",
        recp("inmetro_led"),
        fontes(92)),
    "93": mc(
        "Amálgamas dentárias (as antigas \"obturações de prata\") são feitas misturando **mercúrio (Hg)**, **prata (Ag)** e **estanho (Sn)**. A equação mostra a formação de Ag₂Hg₃ e Sn₈Hg.\n\nA pergunta: como se classificam esses materiais?",
        "Todos os elementos envolvidos são **metais**. A mistura sólida de metais (com propriedades metálicas) chama-se **liga metálica**. Quando o mercúrio faz parte da liga, ela recebe o nome especial de **amálgama**. As \"fórmulas\" Ag₂Hg₃ e Sn₈Hg só indicam a proporção dos átomos nas fases da liga; não são compostos iônicos nem moleculares. Resposta **B**.",
        {"A": "Precipitado é um sólido que se forma dentro de uma **solução** líquida. Aqui os metais são misturados diretamente.",
         "C": "Compostos iônicos se formam entre **metal e não metal** (como NaCl). Só há metais na equação.",
         "D": "Não há oxigênio nem formação de íons metálicos: os metais continuam com caráter metálico.",
         "E": "Ligações covalentes ocorrem entre **não metais**. Metal com metal faz ligação metálica."},
        "Olhe os elementos: **metal + não metal** → iônico; **não metal + não metal** → covalente; **metal + metal** → liga metálica.",
        [rec("amalgama", "correta"), rec("ass93", "analise", "Plataforma Assaad"), rec("agq22", "analise", "Projeto Agatha Edu")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Metais e Ligas metálicas", "Amálgama dentária: liga de mercúrio, prata e estanho"),
         cl(QUI, "Materiais, suas propriedades e usos", "Ligações metálicas", "Classificação de materiais pelo tipo de ligação")],
        "**Objetivo:** reconhecer uma liga metálica pela natureza dos elementos.\n\n**O que facilita:** todos os elementos são metais conhecidos.\n\n**O que dificulta:** as fórmulas com índices (Ag₂Hg₃) fazem o aluno pensar em \"composto\" e marcar iônico ou covalente.\n\n**Dados do INEP:** H8 (identificar etapas em processos de obtenção, transformação e uso de materiais); fácil.",
        "Mostre exemplos de ligas do dia a dia (bronze, latão, aço, solda, ouro 18 quilates) e peça que os alunos digam quais metais compõem cada uma. Feche com a amálgama e a discussão sobre o mercúrio.",
        "O uso de amálgama com mercúrio vem sendo reduzido no mundo por causa da Convenção de Minamata sobre o Mercúrio, que prevê a diminuição gradual desse material na odontologia; resinas ocupam o lugar.",
        recp("amalgama", "mercurio"),
        fontes(93, AGQ)),
    "94": mc(
        "Num remanescente de **Floresta de Araucária** em Fazenda Rio Grande (PR), cerca de **40% das espécies de sapos e rãs** (anuros) da região dependem da mata. O texto lembra que a alteração de hábitats é uma causa conhecida do declínio de anfíbios.\n\nA pergunta: qual é a proposta adequada para conservar esses anuros?",
        "Se as espécies dependem **daquela mata**, o mais importante é **manter a mata**: o hábitat é o que garante abrigo, alimento e locais de reprodução. Por isso, **acabar com o desmatamento do remanescente** é a medida que ataca a causa do problema. Resposta **E**.",
        {"A": "Eucalipto é exótico e forma um ambiente bem diferente da mata nativa; não recria o hábitat dos anuros.",
         "B": "Modificar geneticamente as espécies não resolve a perda de hábitat, que é a causa do declínio.",
         "C": "Soltar animais de cativeiro num fragmento que continua sendo destruído não resolve; a população volta a cair.",
         "D": "Introduzir espécies de árvores de fora altera o ecossistema e pode prejudicar as espécies nativas."},
        "Para conservar uma espécie, a medida mais eficaz quase sempre é **proteger o hábitat** dela.",
        [rec("araucaria", "correta"), rec("planta_exotica", "D"), rec("ass94", "analise", "Plataforma Assaad")],
        [cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Proteção do hábitat florestal para conservar anfíbios anuros"),
         cl(BIO, "Ecologia e ciências ambientais", "Habitat e nicho ecológico", "Dependência dos anuros da Floresta de Araucária")],
        "**Objetivo:** escolher uma intervenção de conservação coerente com a causa do problema.\n\n**O que facilita:** o próprio texto aponta a alteração de hábitat como causa.\n\n**O que dificulta:** quase nada; as outras propostas são intervenções artificiais.\n\n**Dados do INEP:** H4 (avaliar propostas de intervenção no ambiente); fácil.",
        "Monte com a turma um quadro \"causa × medida\": para cada problema ambiental (perda de hábitat, caça, poluição, espécie invasora), qual medida ataca a causa? Use a questão como primeiro exemplo.",
        "A Floresta com Araucárias é uma das formações mais reduzidas da Mata Atlântica; a araucária está na lista de espécies ameaçadas, e os remanescentes são pequenos e isolados.",
        recp("araucaria", "mata_atlantica", "snuc"),
        fontes(94)),
    "95": mc(
        "A mãe pede ao menino que tire a panela do fogo segurando **só pelo cabo de madeira**, sem tocar na **base de metal**.\n\nA pergunta: que propriedade o metal tem maior que a madeira?",
        "O metal é **bom condutor de calor**: ele transfere calor rapidamente para a mão, e queima. A madeira é **isolante térmico**: conduz calor muito devagar. A grandeza que mede essa facilidade de conduzir calor é a **condutividade térmica**. Resposta **D**.",
        {"A": "Calor específico é quanto calor é preciso para aquecer 1 g em 1 °C. O dos metais é até **menor** que o da madeira; não explica a queimadura.",
         "B": "Energia interna depende da massa e da temperatura do objeto; não é uma propriedade do material que explique por que um queima e o outro não.",
         "C": "Temperatura não é propriedade do material. O cabo, mais longe do fogo, de fato esquenta menos, mas mesmo à mesma temperatura o metal queimaria mais, porque transfere calor mais rápido.",
         "E": "Dilatação térmica é o aumento de tamanho com o aquecimento; não tem relação com queimar a mão."},
        "Queima a mão quem **passa calor rápido** para ela. Isso é **condução**, e quem conduz bem tem alta condutividade térmica.",
        [rec("conducao", "correta"), rec("ass95", "analise", "Plataforma Assaad")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Condução do calor", "Metal como bom condutor e madeira como isolante térmico")],
        "**Objetivo:** associar a sensação de queimadura à condutividade térmica do material.\n\n**O que facilita:** situação comum na cozinha.\n\n**O que dificulta:** \"temperatura\" (C) atrai quem pensa que o metal está mais quente; é bom discutir que, à mesma temperatura, o metal ainda passa mais calor.\n\n**Dados do INEP:** H21 (utilizar leis físicas para interpretar processos naturais ou tecnológicos); fácil.",
        "Peça que os alunos toquem numa maçaneta de metal e numa porta de madeira da sala. Ambas estão à temperatura ambiente, mas o metal \"parece\" mais frio. Pergunte por quê: é o mesmo conceito da questão, ao contrário.",
        "Cabos de panela, luvas de cozinha e paredes de geladeiras usam materiais isolantes justamente por terem baixa condutividade térmica.",
        recp("conducao"),
        fontes(95)),
    "96": mc(
        "O Brasil usa em larga escala o **álcool (etanol) da cana-de-açúcar** como combustível, por isso chamado de **biocombustível**; os carros \"flex\" funcionam com gasolina, álcool ou mistura.\n\nA pergunta: para que essa atitude contribui diretamente?",
        "A cana **absorve CO₂** do ar enquanto cresce (fotossíntese). Quando o etanol é queimado, o CO₂ liberado é, em boa parte, aquele que a planta retirou do ar pouco antes. Já a gasolina libera carbono que estava guardado havia milhões de anos no subsolo. Resultado: a **emissão efetiva** (o saldo) de CO₂ é menor. Resposta **E**.",
        {"A": "Trocar gasolina por álcool não tem efeito direto sobre rios e lagos; a monocultura de cana pode até trazer impactos à água.",
         "B": "Grandes áreas de monocultura não preservam a biodiversidade; o benefício está no carbono.",
         "C": "O buraco na camada de ozônio é causado por gases como os **CFCs**, não pelo CO₂ dos combustíveis.",
         "D": "Não há ligação direta entre o uso de etanol e espécies ameaçadas."},
        "Biocombustível → planta absorveu CO₂ ao crescer → saldo de emissão menor. Não confunda **efeito estufa** (CO₂) com **camada de ozônio** (CFC).",
        [rec("etanol_br", "correta"), rec("cfc", "C"), rec("ciclo_carbono", "dica"), rec("ass96", "analise", "Plataforma Assaad")],
        [cl(QUI, "Energias Químicas no Cotidiano", "Biocombustíveis", "Etanol de cana e emissão efetiva de CO₂"),
         cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Ciclo do carbono: CO₂ absorvido na fotossíntese e liberado na combustão")],
        "**Objetivo:** reconhecer a vantagem ambiental de um biocombustível.\n\n**O que facilita:** a palavra \"efetiva\" e o termo \"biocombustível\" orientam para o CO₂.\n\n**O que dificulta:** a confusão clássica entre efeito estufa e camada de ozônio (C).\n\n**Dados do INEP:** H30 (avaliar propostas de alcance social para a preservação ambiental); facílima.",
        "Desenhe o ciclo: CO₂ do ar → cana → etanol → motor → CO₂ do ar. Compare com o caminho do petróleo. Discuta por que o saldo não é zero (adubo, colheita, transporte usam energia).",
        "O Proálcool começou em 1975; os carros flex chegaram em 2003. Hoje a gasolina vendida no Brasil já contém etanol anidro misturado por lei.",
        recp("etanol_br", "ciclo_carbono", "efeito_estufa"),
        fontes(96)),
    "97": mc(
        "O **timol** (do tomilho e do orégano) tem um anel aromático com um grupo **–OH** ligado diretamente ao anel (é um **fenol**). Ele quase não se dissolve em água, mas se dissolve numa solução de **hidróxido de sódio (NaOH)**.\n\nA pergunta: por que ele se dissolve no NaOH?",
        "Fenóis são **ácidos fracos**: o H do –OH pode sair. Em água pura isso quase não acontece, mas uma **base forte** como o NaOH \"puxa\" esse H⁺:\n\ntimol–OH + NaOH → timol–O⁻ Na⁺ + H₂O\n\nO produto é um **sal orgânico** (fenóxido de sódio), formado por íons. Íons interagem muito bem com a água, então o sal se dissolve. Resposta **A**.",
        {"B": "O OH⁻ não ataca o anel aromático (que é bem estável); ele reage com o H ácido do grupo –OH.",
         "C": "O Na⁺ não forma complexo com os elétrons do anel; ele fica como contraíon do fenóxido.",
         "D": "Ligações de hidrogênio sozinhas não explicariam a grande diferença de solubilidade: a água também faz ligações de hidrogênio com o timol e mesmo assim ele quase não se dissolve. O que muda é a reação ácido-base.",
         "E": "A água já é muito polar; o que torna o timol solúvel é a sua transformação em íon, não uma mudança no solvente."},
        "**–OH ligado a anel aromático = fenol = ácido fraco.** Ácido + base forte → sal + água. Sal (iônico) costuma dissolver bem em água.",
        [rec("fenois", "correta"), rec("ass97", "analise", "Plataforma Assaad"), rec("agq22", "analise", "Projeto Agatha Edu")],
        [cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos oxigenados", "Acidez de fenóis: timol reage com NaOH formando fenóxido"),
         cl(QUI, "Água", "Solubilidade", "Sal orgânico iônico mais solúvel em água que o fenol de origem")],
        "**Objetivo:** reconhecer o caráter ácido do fenol e a formação de sal com base forte.\n\n**O que facilita:** a estrutura mostra o –OH no anel.\n\n**O que dificulta:** muitos alunos não sabem que fenóis são ácidos e escolhem D, que fala de ligações de hidrogênio, um termo familiar. Foi a questão mais difícil do lote.\n\n**Dados do INEP:** H18 (relacionar propriedades físicas, químicas ou biológicas de produtos com seus usos); dificílima.",
        "Compare três substâncias: etanol (álcool), fenol e ácido acético. Pergunte quais reagem com NaOH e quais com bicarbonato. A sequência de acidez (álcool < fenol < ácido carboxílico) fica clara.",
        "O timol é usado como antisséptico em enxaguantes bucais e produtos veterinários; sua ação vem justamente do grupo fenólico.",
        recp("fenois"),
        fontes(97, AGQ)),
    "98": mc(
        "O **DNA mitocondrial** passa **só da mãe para os filhos** (herança materna). Para identificar um cadáver, compara-se o DNA mitocondrial dele com o de parentes. Há cinco parentes disponíveis: sobrinha (filha de um irmão), tia (irmã do pai), primo (filho da irmã da mãe), avô materno e prima (filha do irmão da mãe).\n\nA pergunta: quem tem o mesmo DNA mitocondrial do cadáver?",
        "O cadáver recebeu o DNA mitocondrial da **mãe**, que o recebeu da **avó materna**. A **irmã da mãe** também recebeu o mesmo DNA da avó, e o passou para o **filho** dela (o primo). Homens recebem mas **não transmitem** mitocôndrias. Logo, o primo, filho da irmã da mãe, tem o mesmo DNA mitocondrial. Resposta **C**.",
        {"A": "A sobrinha é filha de um **irmão** do cadáver; o DNA mitocondrial dela veio da mãe dela (a cunhada), não da família do cadáver.",
         "B": "A tia é irmã do **pai**; o DNA mitocondrial dela é o da avó paterna, linhagem diferente.",
         "D": "O avô materno tem o DNA mitocondrial da mãe **dele**, que não é a avó materna do cadáver.",
         "E": "A prima é filha do **irmão** da mãe; o tio não transmite mitocôndrias, então o DNA dela veio da mãe dela (outra família)."},
        "Siga só as **mulheres** da árvore: o DNA mitocondrial passa de mãe para filho(a), e só as filhas o passam adiante.",
        [rec("dna_mito", "correta"), rec("ass98", "analise", "Plataforma Assaad")],
        [cl(BIO, "Moléculas, células e tecidos", "Aplicações de tecnologias relacionadas ao DNA a investigações científicas, determinação da paternidade, investigação criminal e identificação de indivíduos", "Identificação de cadáver por DNA mitocondrial de parentes da linhagem materna"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Herança mitocondrial (materna)")],
        "**Objetivo:** aplicar a herança materna do DNA mitocondrial a um heredograma descrito em texto.\n\n**O que facilita:** o texto já informa que a herança é materna.\n\n**O que dificulta:** montar a árvore de cabeça; a prima (E) e o avô materno (D) atraem quem pensa só em \"lado da mãe\" sem ver que passam por homens.\n\n**Dados do INEP:** H13 (reconhecer mecanismos de transmissão da vida); dificuldade mediana.",
        "Desenhe a árvore no quadro e pinte de uma cor só quem tem o mesmo DNA mitocondrial. Depois peça que os alunos descubram quem, na família deles, tem o mesmo DNA mitocondrial que eles.",
        "O DNA mitocondrial é usado na identificação de vítimas de desastres e de restos muito degradados, porque cada célula tem centenas de cópias dele.",
        recp("dna_mito"),
        fontes(98)),
    "99": mc(
        "No livro *O homem invisível*, um cientista deixa todos os tecidos do corpo com o **mesmo índice de refração do ar**, e por isso fica transparente. O autor não explorou um problema: isso afetaria a visão dele.\n\nA pergunta: qual seria a deficiência visual?",
        "Para enxergar, a luz precisa **mudar de direção** (refratar) ao entrar no olho, na córnea e no cristalino, para formar uma imagem focada na retina. A refração só acontece quando os índices de refração são **diferentes**. Se o olho tiver o mesmo índice do ar, a luz passa direto, sem desviar: **nenhuma imagem se forma** na retina. E, sendo transparente, a retina nem absorveria a luz. Resultado: **cegueira**. Resposta **B**.",
        {"A": "Na miopia o olho desvia a luz **demais** (imagem antes da retina). Aqui não há desvio nenhum.",
         "C": "Daltonismo é uma falha na percepção de cores, ligada às células da retina (cones), e não à refração.",
         "D": "Astigmatismo é desvio **desigual** em direções diferentes (córnea irregular); continua havendo refração.",
         "E": "Na hipermetropia o olho desvia a luz **de menos** (imagem depois da retina); ainda há algum desvio."},
        "Sem diferença de índice de refração, não há refração. Sem refração, não há imagem.",
        [rec("ind_refr", "correta"), rec("ass99", "analise", "Plataforma Assaad"), rec("ag_dioptro", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Reflexão e refração", "Índice de refração igual ao do ar impede a formação de imagem no olho"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Instrumentos ópticos simples", "O olho humano como sistema de lentes")],
        "**Objetivo:** entender que a formação de imagem no olho depende da refração.\n\n**O que facilita:** as alternativas de defeito (miopia, hipermetropia, astigmatismo) pressupõem refração, que não existe aqui.\n\n**O que dificulta:** pensar no olho como sistema óptico e não só como órgão.\n\n**Dados do INEP:** H1 (reconhecer características ou propriedades de fenômenos ondulatórios ou oscilatórios); dificuldade mediana.",
        "Mergulhe um bastão de vidro (ou pirex) em óleo de cozinha ou glicerina: ele \"some\", porque os índices são parecidos. Use a demonstração para discutir o homem invisível.",
        "Pesquisadores desenvolvem \"metamateriais\" que desviam a luz em torno de um objeto; reportagens os chamam de \"capas de invisibilidade\", ainda limitadas a laboratório.",
        recp("ind_refr"),
        fontes(99, "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/optica/dioptro-plano.php")),
    "100": mc(
        "A bula de um soro (frasco de 500 mL) informa: **cloreto de potássio = 75 mg**, **cloreto de sódio = 0,07 g** e **glicose = 0,00008 kg**.\n\nA pergunta: qual substância está em **maior concentração** e qual **não conduz corrente elétrica** em água?",
        "**1. Maior concentração:** todas estão no mesmo volume (500 mL), então basta comparar as massas na mesma unidade:\n- KCl: 75 mg;\n- NaCl: 0,07 g = **70 mg**;\n- glicose: 0,00008 kg = 0,08 g = **80 mg**.\nA **glicose** é a maior.\n\n**2. Não condutora:** KCl e NaCl são compostos **iônicos**: em água liberam íons, que conduzem corrente. A glicose é **molecular** e se dissolve sem formar íons, então **não conduz**.\n\nResposta: glicose e glicose, **A**.",
        {"B": "Acerta a maior concentração, mas o NaCl libera íons Na⁺ e Cl⁻ em água e **conduz** corrente.",
         "C": "O NaCl é o de **menor** massa (70 mg). Comparar os números sem converter as unidades levaria ao KCl (75 é o maior número escrito, alternativa D), não ao NaCl; não identificamos um erro comum que faça o NaCl parecer o mais concentrado. A segunda parte (glicose não conduz) está certa.",
         "D": "O KCl (75 mg) fica atrás da glicose (80 mg) depois da conversão. É a escolha de quem compara os números sem converter as unidades (75 é o maior número escrito na bula). A segunda parte (glicose não conduz) está certa.",
         "E": "NaCl e KCl são ambos eletrólitos e conduzem corrente; e nenhum dos dois é o de maior concentração."},
        "Antes de comparar, **converta tudo para a mesma unidade** (aqui, mg). Para condutividade: iônico em água conduz; molecular como açúcar, não.",
        [rec("cond_sol", "correta"), rec("ass100", "analise", "Plataforma Assaad"), rec("agq22", "analise", "Projeto Agatha Edu")],
        [cl(QUI, "Água", "Concentração das soluções", "Comparação de concentrações após conversão de mg, g e kg"),
         cl(QUI, "Materiais, suas propriedades e usos", "Substâncias iônicas: características e propriedades", "Eletrólitos (NaCl, KCl) × não eletrólito (glicose) em solução aquosa")],
        "**Objetivo:** converter unidades de massa e distinguir eletrólitos de não eletrólitos.\n\n**O que facilita:** a segunda parte (glicose não conduz) é clássica.\n\n**O que dificulta:** a conversão de 0,00008 kg; quem compara os números sem converter vê o 75 do KCl como o maior e cai em D.\n\n**Dados do INEP:** H17 (relacionar informações em diferentes formas de linguagem); dificuldade mediana.",
        "Monte com a turma um circuito simples com pilha e LED e teste água com sal, água com açúcar e água pura. A diferença entre eletrólito e não eletrólito aparece na hora.",
        "Soros de reidratação e de hospital combinam sais (para repor eletrólitos) e glicose (para energia); a bula traz a composição, o que torna esse tipo de leitura útil no dia a dia.",
        recp("cond_sol"),
        fontes(100, AGQ)),
}

salvar(PROVA, F)

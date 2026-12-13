#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 71 a 80 (Ciências da Natureza).

Resoluções publicadas registradas em r2016reg_D1_comum.py. Q71, Q73, Q75, Q76 e Q80, que antes ficaram sem resolução específica, ganharam link na 2ª rodada de buscas (registrado no comum). Conta da Q77 conferida em Python.
Q74 e Q79 foram escritas a partir das figuras (circuito e esquema dos mecanismos).
"""
from base import cl, mc, salvar
from r2016reg_D1_comum import BIO, FIS, QUI, PROVA, fontes, inep, nota, recs, recsp

ECO = "Ecologia e ciências ambientais"

F = {
    "71": mc(
        "Vegetação com: raízes que se expandem **horizontalmente**, ancorando as plantas no **substrato lamacento**; raízes que crescem **verticalmente** por causa da **baixa oxigenação** do solo; folhas com **glândulas que eliminam excesso de sal**; folhas com cutícula espessa para reduzir a perda de água.\n\nA pergunta: essas plantas são adaptadas a qual bioma?",
        "Solo lamacento, pobre em oxigênio, e **excesso de sal**: é o ambiente de encontro do rio com o mar, sujeito às marés. As raízes de escora, as raízes respiratórias (pneumatóforos) e as glândulas de sal são típicas do **manguezal**. Resposta **D**.",
        {"A": "O Cerrado tem solo seco e ácido, sem sal nem lama; suas plantas têm raízes profundas e casca grossa.",
         "B": "Os Pampas são campos de gramíneas, sem solo salino alagado.",
         "C": "O Pantanal alaga, mas com água doce: não há excesso de sal.",
         "E": "A Mata de Cocais (babaçu, carnaúba) é de transição, sem água salgada."},
        "Que bioma tem lama, pouco oxigênio no solo e água salgada ao mesmo tempo?",
        recs(71),
        [cl(BIO, ECO, "Biomas brasileiros", "Manguezal: adaptações das plantas"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Pneumatóforos, raízes-escora e glândulas de sal")],
        "**Objetivo:** associar adaptações vegetais ao ambiente.\n\n**O que facilita:** as glândulas de sal só fazem sentido no mangue.\n\n**O que dificulta:** C atrai quem pensa só no solo alagado."
        + nota(71, "pelas adaptações: glândulas de sal indicam ambiente salino; raízes respiratórias e de escora indicam lama pobre em oxigênio, ou seja, manguezal",
               "eliminação: Cerrado, Pampas, Pantanal e Mata de Cocais não têm solo salino; só o manguezal combina sal, lama e marés")
        + inep(71),
        "Mostre fotos de pneumatóforos (raízes que saem da lama) e peça que a turma explique sua função comparando com um \"snorkel\".",
        "Os manguezais armazenam muito carbono e protegem a costa; o Brasil tem uma das maiores áreas de mangue do mundo.",
        recsp(71),
        fontes(71)),
    "72": mc(
        "Numa sauna úmida, uma pessoa coloca todos os dias folhas de capim-cidreira e de eucalipto na **saída do vapor**, aromatizando o ambiente (a figura mostra o vapor atravessando as folhas).\n\nA pergunta: que processo de separação causa a aromatização?",
        "O vapor quente passa pelas folhas e **arrasta** as substâncias aromáticas voláteis (óleos essenciais), levando-as para o ar da sauna. Esse é o princípio da **extração por arraste a vapor**, usada para obter óleos essenciais de plantas. Resposta **C**.",
        {"A": "Filtração separa sólido de líquido (ou gás) por um filtro; aqui nada é retido.",
         "B": "Na destilação simples, a mistura é aquecida e o vapor é condensado em outro recipiente; não há condensação recolhida na sauna.",
         "D": "Sublimação é a passagem direta de sólido para gás; as folhas não sublimam.",
         "E": "Decantação separa por diferença de densidade, com repouso; não é o caso."},
        "O que o vapor leva das folhas para o ar da sauna?",
        recs(72),
        [cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Extração por arraste a vapor de óleos essenciais"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química no cotidiano", "Aromatização com plantas")],
        "**Objetivo:** reconhecer um método de separação numa situação cotidiana.\n\n**O que facilita:** a figura mostra o vapor passando pelas folhas.\n\n**O que dificulta:** B atrai quem associa vapor a destilação."
        + nota(72) + inep(72),
        "Mostre uma montagem simples de arraste a vapor (ou um vídeo) com casca de laranja e discuta por que o óleo sai junto com o vapor.",
        "A extração de óleos essenciais por arraste a vapor é base da indústria de aromas e cosméticos, inclusive com plantas da Amazônia.",
        recsp(72),
        fontes(72)),
    "73": mc(
        "Embrapa: ecossistemas degradados por agricultura intensa perdem diversidade e estabilidade. Os **sistemas agroflorestais** (árvores junto com cultivos) aceleram a sucessão e, ao mesmo tempo, dão produção escalonada e diversificada.\n\nA pergunta: por que essa estratégia concilia recuperação ambiental e produção agrícola?",
        "As árvores derrubam folhas e galhos, e suas raízes e as diversas plantas aumentam a **matéria orgânica** do solo. Mais matéria orgânica alimenta fungos, bactérias, minhocas e insetos: **mais vida no solo**, mais nutrientes e mais estabilidade, sem deixar de produzir. Resposta **C**.",
        {"A": "O sistema **junta** árvores e cultivos; não substitui os cultivos por árvores.",
         "B": "Biocidas (agrotóxicos) reduzem a diversidade, o contrário do objetivo.",
         "D": "Sementes cultivadas dispersas pela fauna não são o mecanismo da recuperação.",
         "E": "Espécies pioneiras precisam de **muita** luz; diminuir a insolação favorece espécies de estágios mais avançados, não pioneiras."},
        "O que as árvores devolvem ao solo? Quem se alimenta disso no solo?",
        recs(73),
        [cl(BIO, ECO, "Conservação e recuperação de ecossistemas", "Sistemas agroflorestais"),
         cl(BIO, ECO, "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Aceleração da sucessão ecológica")],
        "**Objetivo:** relacionar diversidade vegetal, matéria orgânica e vida no solo.\n\n**O que facilita:** B é claramente contrária à recuperação.\n\n**O que dificulta:** E usa vocabulário de sucessão e parece técnica, mas inverte a necessidade de luz das pioneiras."
        + nota(73, "pelo mecanismo: árvores e cultivos diversos aumentam a serapilheira e a matéria orgânica, que sustentam a biodiversidade do solo e a fertilidade",
               "eliminação: A contradiz a ideia de integração, B usa biocidas, D não explica a recuperação, E inverte a ecologia das pioneiras; sobra C")
        + inep(73),
        "Compare com a turma amostras de solo de um gramado, de uma horta e de um canteiro com árvores: cor, cheiro, presença de bichos.",
        "Sistemas agroflorestais com cacau, açaí e café são apontados como alternativa para recuperar áreas degradadas na Amazônia e na Mata Atlântica.",
        recsp(73),
        fontes(73)),
    "74": mc(
        "Circuito com uma bateria e três lâmpadas idênticas (L1, L2, L3). Pela figura, cada lâmpada liga o fio vertical da esquerda ao fio vertical da direita, ou seja, as três estão em **paralelo**. **A** fica no fio da esquerda logo acima da bateria (abaixo de todas as derivações); **B** fica no fio da esquerda entre as derivações de L2 e L3; **C** e **D** ficam nos fios que saem de L1 e de L2, respectivamente, até o fio da direita; **E** fica no fio da direita logo acima da bateria.\n\nA pergunta: quais correntes têm o mesmo valor?",
        "Seja i a corrente em cada lâmpada (iguais, pois estão em paralelo com a mesma tensão).\n\n- **A** e **E**: por ali passa a corrente total, que sai e volta à bateria: **3i**.\n- **B**: acima da derivação de L3, só passam as correntes de L1 e L2: **2i**.\n- **C** (só L1) e **D** (só L2): **i** cada.\n\nIguais: **IA = IE** e **IC = ID**. Resposta **A**.",
        {"B": "IB = 2i, diferente de IA = IE = 3i, porque a corrente de L3 já se desviou antes de B.",
         "C": "IA ≠ IB (3i x 2i); e a alternativa ignora IA = IE e IC = ID.",
         "D": "IB = 2i não é igual a IA = IE = 3i.",
         "E": "IC = i e IB = 2i."},
        "Siga a corrente saindo da bateria: onde ela se divide? Quantas lâmpadas \"alimenta\" o trecho onde fica B?",
        recs(74),
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Associação em paralelo e lei dos nós"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Representação gráfica de circuitos", "Leitura de esquema elétrico")],
        "**Objetivo:** aplicar a conservação da corrente nos nós de um circuito em paralelo.\n\n**O que facilita:** lâmpadas idênticas, todas com a mesma corrente.\n\n**O que dificulta:** localizar B no esquema. Quem pensa que B também carrega a corrente total marca **B**."
        + nota(74) + inep(74),
        "Monte o circuito com pilhas, três LEDs e um multímetro e meça a corrente em cada ponto.",
        "As tomadas de uma casa estão ligadas em paralelo: cada aparelho recebe a mesma tensão, e a corrente no disjuntor geral é a soma de todas.",
        recsp(74),
        fontes(74)),
    "75": mc(
        "Figura sobre o movimento da **seiva xilêmica** (água e sais) numa planta, da raiz às folhas (teoria da tensão-coesão-adesão). Mesmo que a planta sofresse ação contínua do vento e sua copa crescesse **voltada para baixo**, a seiva continuaria naturalmente seu percurso.\n\nA pergunta: o que garante o transporte dessa seiva?",
        "A água sai das folhas por **transpiração**. Essa perda \"puxa\" a coluna de água no xilema (as moléculas de água ficam unidas por **coesão** e presas às paredes dos vasos por **adesão**), criando uma **tensão** que faz a água subir da raiz até as folhas, em qualquer direção. Resposta **E**.",
        {"A": "Gutação é a eliminação de gotas pelas folhas quando o solo está muito úmido; é consequência, não o motor do transporte.",
         "B": "A gravidade não pode ser o motor: a seiva sobe contra ela, e o texto diz que o percurso continua mesmo com a copa para baixo.",
         "C": "A respiração celular não move a seiva do xilema.",
         "D": "A fotossíntese consome um pouco de água, mas o fluxo do xilema é puxado pela transpiração."},
        "Por onde a água sai da planta? Se ela sai em cima, o que acontece com a água que está embaixo?",
        recs(75),
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Transporte no xilema: tensão-coesão-adesão"),
         cl(BIO, "Moléculas, células e tecidos", "Principais tecidos animais e vegetais", "Xilema e transpiração foliar")],
        "**Objetivo:** reconhecer a transpiração como motor da seiva bruta.\n\n**O que facilita:** a citação da teoria da tensão-coesão-adesão.\n\n**O que dificulta:** B atrai quem não lê a frase sobre a copa para baixo."
        + nota(75, "pela teoria citada: a transpiração nas folhas gera a tensão que puxa a coluna de água coesa no xilema",
               "pelo dado do enunciado: o fluxo continua com a copa para baixo, o que exclui a gravidade; e gutação, respiração e fotossíntese não produzem fluxo contínuo de água da raiz às folhas")
        + inep(75),
        "Coloque um ramo de aipo em água com corante e compare com um ramo com as folhas cobertas por saco plástico: qual tinge mais rápido?",
        "O estresse hídrico em secas prolongadas pode romper a coluna de água do xilema (embolia), uma das causas de morte de árvores em florestas.",
        recsp(75),
        fontes(75)),
    "76": mc(
        "Nucleófilos (Nu⁻) reagem com haletos de alquila por **substituição nucleofílica**: R–X + Nu⁻ → R–Nu + X⁻. Reação: **metóxido de sódio** (Nu⁻ = CH₃O⁻) com **brometo de metila** (CH₃Br).\n\nA pergunta: o produto orgânico pertence a qual função?",
        "O CH₃O⁻ substitui o Br: CH₃Br + CH₃O⁻ → **CH₃–O–CH₃** + Br⁻. Um oxigênio ligado a dois grupos carbônicos é a função **éter** (aqui, o éter dimetílico). Resposta **A**.",
        {"B": "Éster tem O ligado a um carbono de carbonila (–COO–); o produto não tem C=O.",
         "C": "Álcool tem –OH; o produto não tem H no oxigênio. (Com NaOH, como na Q58, o produto seria álcool.)",
         "D": "O haleto é o reagente; o bromo sai como Br⁻.",
         "E": "O produto tem oxigênio; não é hidrocarboneto."},
        "Escreva o produto trocando o Br do CH₃Br pelo CH₃O. Quantos carbonos estão ligados ao oxigênio?",
        recs(76),
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Síntese de éter por substituição nucleofílica (Williamson)"),
         cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos oxigenados", "Éter dimetílico")],
        "**Objetivo:** prever o produto de uma substituição e reconhecer sua função.\n\n**O que facilita:** o esquema geral é dado.\n\n**O que dificulta:** C atrai quem lembra da reação com NaOH (álcool), que apareceu na Q58."
        + nota(76, "pela reação: CH₃Br + CH₃O⁻ → CH₃–O–CH₃ + Br⁻; o produto tem R–O–R, função éter",
               "pelo esquema geral R–Nu: com R = CH₃ e Nu = OCH₃, o produto é R–O–CH₃, que só pode ser éter entre as alternativas (sem C=O, sem OH, sem halogênio)")
        + inep(76),
        "Monte com modelos moleculares a troca do Br pelo grupo OCH₃ e compare o produto com o metanol (Q58).",
        "O éter dimetílico é estudado como combustível alternativo ao diesel por queimar com pouca fuligem.",
        recsp(76),
        fontes(76)),
    "77": mc(
        "Trilho de ar horizontal, sem atrito. O carrinho 1 (**150,0 g**) anda com velocidade constante e bate no carrinho 2, parado; os dois seguem **juntos** com velocidade constante. Dados dos sensores (posição; instante): carrinho 1: 15,0 cm em 0,0 s; 30,0 cm em 1,0 s; 75,0 cm em 8,0 s; 90,0 cm em 11,0 s. Carrinho 2: 45,0 cm parado em 0 e 1 s; 75,0 cm em 8,0 s; 90,0 cm em 11,0 s.\n\nA pergunta: qual a massa do carrinho 2?",
        "**1) Velocidade antes:** v₁ = (30 − 15) ÷ (1 − 0) = **15 cm/s**.\n\n**2) Velocidade depois (juntos):** v = (90 − 75) ÷ (11 − 8) = **5 cm/s**.\n\n**3) Conservação da quantidade de movimento:** 150 × 15 = (150 + m₂) × 5 → 2 250 = 750 + 5m₂ → **m₂ = 300 g**. Resposta **C**.",
        {"A": "50 g = 150 × 5 ÷ 15: inverte a razão entre as velocidades.",
         "B": "Não identificamos erro comum que dê 250 g; usar o trecho de 1 s a 8 s como velocidade final daria cerca de 375 g, não 250.",
         "D": "450 g = 150 × 15 ÷ 5 é a massa **total** do conjunto; falta subtrair os 150 g do carrinho 1.",
         "E": "600 g é um erro de sinal no último passo: em 2 250 = 750 + 5m₂, passar o 750 para o outro lado somando (5m₂ = 2 250 + 750 = 3 000) dá m₂ = 600 g."},
        "Calcule as duas velocidades com os dados da tabela (antes: carrinho 1 entre 0 e 1 s; depois: os dois juntos entre 8 e 11 s).",
        recs(77),
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Lei da conservação da quantidade de movimento (momento linear) e teorema do impulso", "Colisão perfeitamente inelástica no trilho de ar"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Grandezas fundamentais da mecânica: tempo, espaço, velocidade e aceleração", "Velocidade média a partir de tabela de posições")],
        "**Objetivo:** usar dados experimentais e a conservação do momento linear.\n\n**O que facilita:** os números dão contas exatas.\n\n**O que dificulta:** lembrar que o 5 cm/s é da massa **total**. Quem não subtrai a massa do carrinho 1 cai em **D**."
        + nota(77) + inep(77),
        "Reproduza o choque com dois carrinhos de brinquedo e velcro, filmando com o celular para medir as velocidades quadro a quadro.",
        "Testes de colisão de carros usam a mesma conservação do momento para reconstruir acidentes em perícias de trânsito.",
        recsp(77),
        fontes(77)),
    "78": mc(
        "Pneus queimados geram gases poluentes que causam **chuva ácida**; eles podem ser borbulhados numa solução que os retenha. Quadro (equilíbrio em água; constante): fenol: C₆H₅OH + H₂O ⇌ C₆H₅O⁻ + H₃O⁺, 1,3 × 10⁻¹⁰; piridina: C₅H₅N + H₂O ⇌ C₅H₅NH⁺ + OH⁻, 1,7 × 10⁻⁹; metilamina: CH₃NH₂ + H₂O ⇌ CH₃NH₃⁺ + OH⁻, 4,4 × 10⁻⁴; **hidrogenofosfato de potássio**: HPO₄²⁻ + H₂O ⇌ H₂PO₄⁻ + OH⁻, **2,8 × 10⁻²**; hidrogenossulfato de potássio: HSO₄⁻ + H₂O ⇌ SO₄²⁻ + H₃O⁺, 3,1 × 10⁻².\n\nA pergunta: qual substância remove os gases com maior eficiência?",
        "Os gases da chuva ácida (como SO₂ e SO₃, da queima do enxofre da borracha vulcanizada) são **óxidos ácidos**. Para retê-los, a solução deve ser **básica** (liberar OH⁻). Das que liberam OH⁻ (piridina, metilamina, hidrogenofosfato), a de **maior constante** produz mais OH⁻: o **hidrogenofosfato de potássio** (2,8 × 10⁻²). Resposta **D**.",
        {"A": "O fenol libera H₃O⁺: é ácido e não neutraliza gases ácidos.",
         "B": "A piridina é base, mas muito fraca (1,7 × 10⁻⁹).",
         "C": "A metilamina é base, mas sua constante (4,4 × 10⁻⁴) é bem menor que a do hidrogenofosfato.",
         "E": "Tem a maior constante do quadro, mas libera H₃O⁺: é ácido. É a armadilha de quem olha só o número."},
        "Os gases da chuva ácida são ácidos. Para neutralizá-los, você precisa de ácido ou de base? Agora olhe só as equações que liberam OH⁻.",
        recs(78),
        [cl(QUI, "Transformação Química e Equilíbrio", "Constante de equilíbrio", "Força de bases pela constante de equilíbrio"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica", "Chuva ácida e lavagem de gases")],
        "**Objetivo:** usar constantes de equilíbrio para comparar a força de bases.\n\n**O que facilita:** as equações mostram quem libera OH⁻.\n\n**O que dificulta:** é a armadilha principal: quem escolhe só a maior constante do quadro marca **E**, que é um ácido. Foi uma das questões mais difíceis da prova, segundo os dados do INEP."
        + nota(78) + inep(78),
        "Faça a demonstração: gás de um palito de fósforo queimado borbulhado em água com indicador (repolho roxo) muda a cor para ácido.",
        "Usinas termelétricas a carvão usam lavadores de gases com calcário para reduzir as emissões de SO₂.",
        recsp(78),
        fontes(78)),
    "79": mc(
        "Vacinas atenuadas (patógenos avirulentos) e probióticos (bactérias benéficas) usam microrganismos vivos. A figura mostra cinco mecanismos dos probióticos no intestino: **1** competição por nutrientes; **2** produção de substâncias antimicrobianas; **3** disputa por sítio de adesão; **4** estímulo à produção de **imunoglobulinas**; **5** manutenção da integridade epitelial. Alternativas: A) 5; B) 4; C) 3; D) 2; E) 1.\n\nA pergunta: qual mecanismo tem efeito similar ao da vacina?",
        "A vacina age estimulando o **sistema imune** a produzir **anticorpos** (imunoglobulinas) e memória. O único mecanismo da figura que atua sobre o sistema imune é o **4, estímulo à produção de imunoglobulinas**. Atenção: as alternativas estão em ordem inversa; o mecanismo 4 é a letra **B**. Resposta **B**.",
        {"A": "O mecanismo 5 (integridade do epitélio) é uma barreira física, não uma resposta imune.",
         "C": "O mecanismo 3 (disputa por sítio de adesão) é competição por espaço, não imunidade.",
         "D": "O mecanismo 2 (antimicrobianos) mata patógenos diretamente, como um antibiótico, sem envolver o sistema imune.",
         "E": "O mecanismo 1 (competição por nutrientes) só tira alimento do patógeno."},
        "Como uma vacina protege o corpo: matando o micróbio diretamente ou ensinando o corpo a produzir anticorpos? Qual mecanismo fala de anticorpos (imunoglobulinas)?",
        recs(79),
        [cl(BIO, "Hereditariedade e diversidade da vida", "Antígenos e anticorpos", "Vacinas e estímulo à produção de imunoglobulinas"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Probióticos e exclusão de patógenos")],
        "**Objetivo:** relacionar o mecanismo da vacina a um efeito dos probióticos.\n\n**O que facilita:** a palavra \"imunoglobulinas\" no mecanismo 4.\n\n**O que dificulta:** a ordem invertida das alternativas (A = 5 ... E = 1): quem procura o \"4\" na quarta letra marca **D** (mecanismo 2).\n\n**Nota:** o resumo de uma das buscas sugeria que outra resolução indicaria letra diferente (C); não conseguimos conferir essa página, e seguimos o gabarito oficial, B, que corresponde ao mecanismo 4."
        + nota(79) + inep(79),
        "Peça que a turma compare em uma tabela: vacina, soro, antibiótico e probiótico — o que cada um faz e se gera memória.",
        "Pesquisas investigam como a microbiota intestinal influencia a resposta às vacinas, inclusive em crianças.",
        recsp(79),
        fontes(79)),
    "80": mc(
        "IPCC (2014): as estratégias de **mitigação** atacam a **causa** das mudanças climáticas, reduzindo os gases de efeito estufa; as estratégias de **adaptação** atacam os **efeitos**, preparando os sistemas humanos para as mudanças já em curso.\n\nA pergunta: qual ação é de adaptação?",
        "Diques de contenção nas costas **não reduzem** a emissão de gases; eles protegem as cidades da **elevação do nível do mar**, um efeito das mudanças. É adaptação. Resposta **E**.",
        {"A": "Usinas eólicas substituem combustíveis fósseis e reduzem emissões: mitigação.",
         "B": "Tratar resíduos reduz emissões de metano: mitigação.",
         "C": "Veículos mais eficientes queimam menos combustível: mitigação.",
         "D": "Agricultura de baixo carbono reduz emissões: mitigação."},
        "Quatro alternativas reduzem a emissão de gases. Qual delas só se prepara para um efeito que já está acontecendo?",
        recs(80),
        [cl(BIO, ECO, "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Mitigação x adaptação às mudanças climáticas"),
         cl(BIO, ECO, "Tecnologias ambientais", "Obras de proteção costeira contra a elevação do mar")],
        "**Objetivo:** aplicar uma definição dada no texto.\n\n**O que facilita:** as definições estão no próprio enunciado.\n\n**O que dificulta:** D tem \"sustentável\" e pode parecer adaptação."
        + nota(80, "pela definição: adaptação trata dos efeitos; diques respondem à elevação do nível do mar, que é efeito",
               "eliminação: A, B, C e D reduzem emissões de gases de efeito estufa, isto é, atacam a causa (mitigação); sobra E")
        + inep(80),
        "Peça que a turma classifique ações da própria cidade (ciclovias, piscinões, arborização, alerta de enchentes) em mitigação ou adaptação.",
        "Depois das enchentes de 2024 no Rio Grande do Sul, planos de adaptação climática das cidades ganharam destaque no debate público.",
        recsp(80),
        fontes(80)),
}

salvar(PROVA, F)

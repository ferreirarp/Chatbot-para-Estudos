#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 91 a 100."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/2dia/enem2023_2dia.pdf"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/segundo-dia/{s}/"

novo("obj23", "Resolução comentada do 2º dia do ENEM 2023 (Curso Objetivo, PDF; numeração de outro caderno)", OBJ, "comentario")
novo("fisnet23", "Resolução das questões de Física do ENEM 2023 (Física.net)", "https://fisica.net/enem/provas/resolvidas/2023/", "comentario")
novo("desc91", "Questão 91 comentada (Descomplica)", DESC.format(s="o-numero-de-abelhas-encontra-se-em-declinio-em-varias-regioes-mundo-inclusive-no-brasil"), "comentario")
novo("desc92", "Questão 92 comentada (Descomplica)", DESC.format(s="os-mais-antigos-cozinhavam-o-feijao-na-panela-de-ferro-fim-de-acabar-com-palidez-de-seus-filhos"), "comentario")
novo("xeq92", "Questão 124 amarela / 92 azul: gabarito e resolução (Xeque-Mate ENEM)", "https://xequematenem.com.br/blog/questao-124-amarela-enem-2023/", "comentario")
novo("desc93", "Questão 93 comentada (Descomplica)", DESC.format(s="geracao-dessa-energia-tem-como-caracteristica"), "comentario")
novo("vst93", "Resolução da questão 125 do caderno amarelo = 93 do azul (Vstiba)", "https://www.vstiba.com/questoes/enem/2023/125", "comentario")
novo("assaad94", "Questão 94 do ENEM 2023: resolução comentada (Plataforma Assaad)", "https://plataformaassaad.com.br/questao-94-caderno-azul-do-enem-2023-dia-2/", "comentario")
novo("quanta94", "Questão 94 do ENEM 2023 com gabarito (Quanta Aulas)", "https://quantaaulas.com/enem/questoes/2023-q094/", "comentario")
novo("assaad96", "Questão 96 do ENEM 2023: resolução comentada (Plataforma Assaad)", "https://plataformaassaad.com.br/questao-96-caderno-azul-do-enem-2023-dia-2/", "comentario")
novo("espfis96", "Questão 96: quanto o antimofo ganha de massa (Espaço da Física)", "https://espacodafisica.com.br/blog/enem/2023/questao-96-antimofo-cloreto-calcio-hidratacao", "comentario")
novo("ncs96", "Questão 96 do ENEM 2023 (NCS)", "https://ncs.org.br/enem/questoes/2023/ciencias-da-natureza/96", "comentario")
novo("nogab96", "ENEM 2023 Q96: gabarito e resolução (No Gabarito)", "https://nogabarito.com.br/questao/enem-2023-d2-azul-096", "comentario")
novo("desc97", "Questão 97 comentada (Descomplica)", DESC.format(s="aceleracao-desse-processo-e-causada-por"), "comentario")
novo("vst97", "Resolução da questão 103 do caderno amarelo = 97 do azul (Vstiba)", "https://www.vstiba.com/questoes/enem/2023/103", "comentario")
novo("desc98", "Questão 98 comentada (Descomplica)", DESC.format(s="essa-adaptacao-confere-esse-organismo-capacidade-de-obter-primariamente"), "comentario")
novo("desc99", "Questão 99 comentada (Descomplica)", DESC.format(s="em-qual-material-biologico-dos-caes-presenca-desse-protozoario-representa-risco-de-transmissao"), "comentario")
novo("vst99", "Resolução da questão 105 do caderno amarelo = 99 do azul (Vstiba)", "https://www.vstiba.com/questoes/enem/2023/105", "comentario")
novo("assaad100", "Questão 100 do ENEM 2023: resolução comentada (Plataforma Assaad)", "https://plataformaassaad.com.br/questao-100-caderno-azul-do-enem-2023-dia-2/", "comentario")
novo("mem100", "Questão 100 do ENEM 2023: resolução passo a passo (Memorize Vestibular)", "https://www.memorizevestibular.com/blog/questoes/enem-2023/dia-2-questao-100", "comentario")
novo("desc100", "Questão 100 comentada (Descomplica)", DESC.format(s="escolha-que-corresponde-combinacao-correta-e"), "comentario")
# leitura de apoio (Wikipédia)
novo("anemia_ferro", "Anemia por deficiência de ferro", "https://pt.wikipedia.org/wiki/Anemia_por_defici%C3%AAncia_de_ferro", "wikipedia")
novo("anemia", "Anemia", "https://pt.wikipedia.org/wiki/Anemia", "wikipedia")
novo("energia_nuclear", "Energia nuclear", "https://pt.wikipedia.org/wiki/Energia_nuclear", "wikipedia")
novo("central_nuclear", "Central nuclear", "https://pt.wikipedia.org/wiki/Central_nuclear", "wikipedia")
novo("dureza_agua", "Dureza da água", "https://pt.wikipedia.org/wiki/Dureza_da_%C3%A1gua", "wikipedia")
novo("tecido_muscular", "Tecido muscular (fibras vermelhas e brancas)", "https://pt.wikipedia.org/wiki/Tecido_muscular", "wikipedia")
novo("cloreto_calcio", "Cloreto de cálcio", "https://pt.wikipedia.org/wiki/Cloreto_de_c%C3%A1lcio", "wikipedia")
novo("dessecante", "Dessecante", "https://pt.wikipedia.org/wiki/Dessecante", "wikipedia")
novo("cleptoplastia", "Cleptoplastia", "https://pt.wikipedia.org/wiki/Cleptoplastia", "wikipedia")
novo("elysia", "Elysia chlorotica (lesma-do-mar fotossintetizante)", "https://pt.wikipedia.org/wiki/Elysia_chlorotica", "wikipedia")
novo("leish_visceral", "Leishmaniose visceral", "https://pt.wikipedia.org/wiki/Leishmaniose_visceral", "wikipedia")
novo("queda_livre", "Queda livre", "https://pt.wikipedia.org/wiki/Queda_livre", "wikipedia")

F = {
    "91": mc(
        "O número de abelhas está caindo no mundo todo. Nos Estados Unidos, uma estratégia para ajudar é arremessar **bombas de sementes**: bolinhas de argila e adubo com **sementes de plantas nativas**, que germinam mesmo em solo pobre.\n\nA pergunta: por que esse método ajuda a preservar as abelhas?",
        "As abelhas se alimentam de **néctar e pólen**, que vêm das **flores**. As bombas de sementes fazem nascer mais plantas nativas; mais plantas = mais flores = **mais alimento** para as abelhas. Resposta **D**.",
        {"A": "O método não afeta os predadores das abelhas; ele só aumenta o número de plantas.",
         "B": "Nada no texto fala em diminuir agrotóxicos. As bombas acrescentam plantas; não retiram pesticidas do ambiente.",
         "C": "Abelhas não disputam abrigo com outras espécies por causa das plantas citadas, e o texto não fala de abrigo.",
         "E": "Abelhas fazem colmeias em ocos, frestas ou no solo; o que as plantas oferecem diretamente é **comida** (néctar e pólen), não local de reprodução."},
        "Pergunte: **o que a planta dá à abelha?** Flor → néctar e pólen → alimento.",
        [rec("polinizador", "correta"), rec("mutualismo", "dica"), rec("desc91", "analise", "Descomplica"), rec("obj23", "analise", "Curso Objetivo")],
        [cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Bombas de sementes de plantas nativas e oferta de néctar e pólen para abelhas"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Relação abelha-planta: polinização em troca de alimento")],
        "**Objetivo:** avaliar uma intervenção ambiental pelo seu efeito sobre uma população (abelhas).\n\n**O que facilita:** a relação flor-abelha é conhecida desde o ensino fundamental.\n\n**O que dificulta:** \"locais de reprodução\" (E) atrai quem pensa em \"habitat\" de forma genérica.\n\n**Dados do INEP:** habilidade H4 (avaliar propostas de intervenção no ambiente, com vistas à conservação); fácil.",
        "Peça que os alunos montem uma cadeia de consequências: bomba de sementes → plantas nativas → flores → néctar e pólen → abelhas → polinização → mais sementes. Depois discuta por que se usam **espécies nativas** e não qualquer planta.",
        "O declínio de polinizadores é tema frequente de relatórios ambientais; entre as causas discutidas estão perda de habitat, agrotóxicos e doenças das colmeias. A recuperação de vegetação nativa é uma das medidas propostas.",
        recp("polinizador", "mutualismo"),
        (DESC.format(s="o-numero-de-abelhas-encontra-se-em-declinio-em-varias-regioes-mundo-inclusive-no-brasil"), OBJ)),
    "92": mc(
        "Antigamente, as famílias cozinhavam o feijão em **panela de ferro**, e algumas punham até um **prego enferrujado** no cozimento, \"para acabar com a palidez\" das crianças. O texto lembra que o ferro é essencial à vida humana.\n\nA pergunta: qual era o objetivo dessas estratégias?",
        "O ferro faz parte da **hemoglobina**, a proteína das hemácias que transporta oxigênio. Pouco ferro na dieta → pouca hemoglobina → **anemia ferropriva**, cujo sinal clássico é a **palidez**. Cozinhar em panela de ferro (ou com o prego) libera um pouco de ferro na comida. A intenção era **prevenir a anemia**. Resposta **B**.",
        {"A": "Diarreia tem causas infecciosas (vírus, bactérias, parasitas); ingerir ferro não a trata.",
         "C": "Verminoses se evitam com saneamento, higiene e calçados. Algumas verminoses até **causam** anemia, mas o ferro não impede a infecção.",
         "D": "Raquitismo é ligado à falta de **vitamina D** e cálcio, não de ferro.",
         "E": "Febre amarela é uma doença viral transmitida por mosquitos; previne-se com **vacina**."},
        "Palidez + ferro = **hemoglobina** = anemia. Associe cada nutriente à sua carência clássica: ferro → anemia; vitamina D → raquitismo; vitamina C → escorbuto.",
        [rec("anemia_ferro", "correta"), rec("anemia", "dica"), rec("desc92", "analise", "Descomplica"), rec("xeq92", "analise", "Xeque-Mate ENEM")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Aspectos biológicos da pobreza e do desenvolvimento humano", "Anemia ferropriva e o ferro da dieta"),
         cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Ferro na hemoglobina e transporte de oxigênio")],
        "**Objetivo:** relacionar um costume popular a um conhecimento científico (ferro e anemia).\n\n**O que facilita:** \"palidez\" é um sintoma muito conhecido de anemia.\n\n**O que dificulta:** quase nada; os distratores são doenças sem relação com o ferro.\n\n**Dados do INEP:** H3 (confrontar interpretações científicas com as do senso comum); classificada como \"para não zerar\", o nível mais fácil da escala.",
        "Bom gancho para discutir **saber popular × ciência**: aqui o costume tem base real (o ferro passa para o alimento), mas peça que os alunos pesquisem outro costume que **não** se sustenta. Ligue também à absorção do ferro: vitamina C ajuda; chá e café atrapalham.",
        "A anemia por deficiência de ferro é uma das carências nutricionais mais comuns no mundo, sobretudo em crianças e gestantes. No Brasil, farinhas de trigo e milho são fortificadas com ferro por norma sanitária.",
        recp("anemia_ferro", "anemia"),
        (DESC.format(s="os-mais-antigos-cozinhavam-o-feijao-na-panela-de-ferro-fim-de-acabar-com-palidez-de-seus-filhos"), "https://xequematenem.com.br/blog/questao-124-amarela-enem-2023/", OBJ)),
    "93": mc(
        "O texto lembra os riscos da tecnologia nuclear (Chernobyl, o acidente com césio-137 em Goiânia, Fukushima) e algumas desvantagens, mas afirma que a geração de energia nuclear tem **vantagens** em relação a outras fontes.\n\nA pergunta: qual é uma característica dessa geração de energia?",
        "Numa usina nuclear, a **fissão** de núcleos de urânio libera muito calor. Esse calor ferve água, o vapor gira turbinas e gera eletricidade. Não há **queima** de carvão, petróleo ou gás. Ou seja: produz **calor sem consumir combustíveis fósseis** (e sem emitir CO₂ na geração). Resposta **E**.",
        {"A": "O lixo radioativo é justamente uma das **desvantagens**: fica perigoso por muito tempo e precisa ser guardado com segurança. Não é facilmente reciclável.",
         "B": "Usinas nucleares ocupam áreas pequenas para a energia que geram; desmatamento em larga escala é mais associado a hidrelétricas (alagamento) e a fronteiras agrícolas.",
         "C": "Chuva ácida vem de óxidos de enxofre e nitrogênio liberados na **queima** de combustíveis fósseis. A fissão não queima nada.",
         "D": "A usina nuclear não emite gases de combustão. O vapor que sai das torres de resfriamento é água."},
        "A pergunta pede uma **vantagem** (o texto avisa). Descarte as alternativas que descrevem problemas de outras fontes, como queimar combustível fóssil.",
        [rec("central_nuclear", "correta"), rec("energia_nuclear", "A"), rec("desc93", "analise", "Descomplica"), rec("vst93", "analise", "Vstiba")],
        [cl(QUI, "Energias Químicas no Cotidiano", "Vantagens e desvantagens do uso de energia nuclear", "Fissão nuclear: calor sem queima de combustível fóssil"),
         cl(FIS, "O calor e os fenômenos térmicos", "Aplicações e fenômenos térmicos de uso cotidiano", "Usina termonuclear: calor da fissão gera vapor e eletricidade")],
        "**Objetivo:** reconhecer uma vantagem da geração nuclear frente às termelétricas a combustível fóssil.\n\n**O que facilita:** as alternativas A a D descrevem problemas, e o enunciado pede vantagem.\n\n**O que dificulta:** quem lê rápido pode marcar uma desvantagem por associação com os acidentes citados.\n\n**Dados do INEP:** H12 (avaliar impactos em ambientes naturais de atividades sociais ou econômicas); fácil.",
        "Monte com a turma uma tabela comparando fontes (nuclear, carvão, hidrelétrica, solar, eólica): emissão de CO₂ na geração, resíduos, área ocupada, risco de acidente. A discussão mostra que toda fonte tem custo, e o ENEM gosta dessa visão equilibrada.",
        "O Brasil tem duas usinas nucleares em operação em Angra dos Reis (RJ) e a obra de Angra 3 ficou paralisada por anos. A energia nuclear voltou ao debate internacional como fonte de baixa emissão de carbono.",
        recp("central_nuclear", "energia_nuclear"),
        (DESC.format(s="geracao-dessa-energia-tem-como-caracteristica"), "https://www.vstiba.com/questoes/enem/2023/125", "https://fisica.net/enem/provas/resolvidas/2023/", OBJ)),
    "94": mc(
        "Em caldeiras industriais, a **dureza da água** é um problema: **sais pouco solúveis** formados a partir de **sulfatos e carbonatos** se acumulam e entopem as tubulações. A tabela lista cinco testes: 1) cálcio; 2) cloreto; 3) turbidez; 4) coliformes totais; 5) sólidos sedimentáveis.\n\nA pergunta: qual teste controla esse tipo de obstrução?",
        "\"Água dura\" é água com muitos íons **cálcio (Ca²⁺)** e magnésio (Mg²⁺). Esses íons se juntam ao carbonato e ao sulfato e formam sais quase insolúveis:\n- Ca²⁺ + CO₃²⁻ → CaCO₃ (sólido)\n- Ca²⁺ + SO₄²⁻ → CaSO₄ (sólido)\n\nNo calor da caldeira, esses sólidos se depositam nas paredes (as \"incrustações\"). Quem controla a obstrução é a **medida de cálcio**. Resposta **A** (teste 1).",
        {"B": "O cloreto forma sais **solúveis** com o cálcio (o CaCl₂ dissolve bem). Excesso de cloreto está mais ligado à corrosão que à incrustação.",
         "C": "Turbidez mede partículas em suspensão que deixam a água \"turva\" (argila, matéria orgânica), não os sais que precipitam por causa da dureza.",
         "D": "Coliformes totais indicam contaminação biológica, importante para água de beber, não para a formação de sais nas tubulações.",
         "E": "Sólidos sedimentáveis já estão na água como partículas e se depositam por gravidade; os sais da dureza estão **dissolvidos** e só precipitam depois, na caldeira."},
        "Dureza da água = **cálcio e magnésio**. Se o enunciado fala de \"sais pouco solúveis de carbonato e sulfato\", procure o **cátion** que se liga a eles.",
        [rec("dureza_agua", "correta"), rec("assaad94", "analise", "Plataforma Assaad"), rec("quanta94", "B", "Quanta Aulas"), rec("obj23", "analise", "Curso Objetivo")],
        [cl(QUI, "Água", "Solubilidade", "Dureza da água: precipitação de CaCO₃ e CaSO₄ em caldeiras"),
         cl(QUI, "Materiais, suas propriedades e usos", "Substâncias iônicas do grupo: cloreto, carbonato, nitrato e sulfato", "Solubilidade dos sais de cálcio: carbonato e sulfato × cloreto")],
        "**Objetivo:** escolher, entre parâmetros de qualidade da água, o que se relaciona com a formação de incrustações.\n\n**O que facilita:** a tabela é curta e o texto diz que o problema vem de sais de sulfato e carbonato.\n\n**O que dificulta:** o termo \"dureza\" é pouco trabalhado; muitos alunos não sabem que ele se refere a Ca²⁺ e Mg²⁺. \"Sólidos sedimentáveis\" (E) parece uma escolha natural para \"entupimento\".\n\n**Dados do INEP:** H7 (selecionar testes de controle, parâmetros ou critérios para comparar materiais e produtos); classificada como \"impossível\", o nível mais difícil da escala. O resultado mostra que o conceito de dureza é pouco conhecido.",
        "Mostre a crosta branca dentro de uma chaleira ou de um chuveiro elétrico velho e pingue vinagre: o borbulhamento (CO₂) indica carbonato de cálcio. Daí, explique por que regiões de água \"pesada\" sofrem mais com isso.",
        "Incrustações em caldeiras reduzem a troca de calor e aumentam o gasto de combustível; por isso indústrias usam abrandadores (resinas de troca iônica) que retiram o cálcio e o magnésio da água.",
        recp("dureza_agua", "assaad94"),
        ("https://plataformaassaad.com.br/questao-94-caderno-azul-do-enem-2023-dia-2/", "https://quantaaulas.com/enem/questoes/2023-q094/", DESC.format(s="qual-teste-deve-ser-considerado-para-controlar-formacao-desse-tipo-de-obstrucao-de-tubulacoes"), OBJ)),
    "95": mc(
        "As aves têm músculos **vermelhos** e **brancos**. Aves migratórias (garças, gansos, patos selvagens) têm os músculos vermelhos bem desenvolvidos, com **muitos vasos sanguíneos**.\n\nA pergunta: nas viagens longas, esses músculos favorecem o quê?",
        "Muitos vasos sanguíneos = muito **oxigênio** chegando ao músculo. As fibras vermelhas também têm muita **mioglobina** (que guarda oxigênio) e muitas **mitocôndrias**. Com oxigênio de sobra, a célula faz **respiração aeróbica** sem parar e produz muita energia (ATP) por horas. Isso é um **metabolismo elevado e contínuo**, que sustenta o esforço longo da migração. Resposta **B**.",
        {"A": "Manobras rápidas e explosivas são típicas das fibras **brancas** (contração rápida, mas que cansam logo).",
         "C": "Aerodinâmica depende do formato do corpo e das penas, não do tipo de fibra muscular.",
         "D": "Velocidade alta em arrancadas curtas também é coisa das fibras brancas; o texto destaca **distância**, não velocidade.",
         "E": "Voar alto exige lidar com pouco oxigênio, e há adaptações para isso (na hemoglobina, nos pulmões), mas o texto liga os músculos vermelhos à **rede de vasos** e às **grandes distâncias**: isso aponta para o metabolismo aeróbico. O gabarito oficial é B."},
        "Músculo vermelho = **resistência** (maratona, aeróbico). Músculo branco = **explosão** (arrancada, anaeróbico). Pense no peito do frango (branco, voo curto) × peito do pato (vermelho, voo longo).",
        [rec("tecido_muscular", "correta"), rec("obj23", "E", "Curso Objetivo")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Fibras musculares vermelhas e voo de longa distância em aves migratórias"),
         cl(BIO, "Moléculas, células e tecidos", "Principais tecidos animais e vegetais", "Tecido muscular: fibras vermelhas (aeróbicas) e brancas (anaeróbicas)")],
        "**Objetivo:** associar uma característica do tecido muscular (vascularização) ao modo de vida (migração).\n\n**O que facilita:** a pista \"ampla rede de vasos sanguíneos\".\n\n**O que dificulta:** D e E parecem \"coisas de ave migratória\" e atraem quem não liga vascularização a metabolismo aeróbico.\n\n**Divergência registrada:** a resolução do Curso Objetivo traz a resposta B e, logo depois, um comentário que defende também a alternativa E com base em reportagem da revista *Pesquisa FAPESP* sobre voo em grandes altitudes. O gabarito oficial é **B**, e esta ficha segue o gabarito.\n\n**Dados do INEP:** H28 (associar características adaptativas dos organismos ao seu modo de vida); classificada como \"dificílima\".",
        "Compare carne de peito de frango (branca) com coxa (mais escura) ou com peito de pato. Pergunte: qual músculo trabalha o dia todo e qual só em arrancadas? Depois traga o exemplo humano: velocistas × maratonistas e os tipos de fibra predominantes.",
        "Pesquisas com aves migratórias usam rastreadores por satélite e mostram voos de milhares de quilômetros sem parada em algumas espécies, o que exige metabolismo aeróbico muito eficiente.",
        recp("tecido_muscular", "obj23"),
        (OBJ,)),
    "96": mc(
        "Um antimofo de armário contém **cloreto de cálcio anidro** (CaCl₂, sem água). Aberto, ele absorve umidade e vira **cloreto de cálcio di-hidratado** (CaCl₂·2H₂O). Dados: água = 18 g/mol; CaCl₂ = 111 g/mol.\n\nA pergunta: qual é o ganho percentual de massa na hidratação?",
        "**1. O que entra:** cada CaCl₂ recebe **2 H₂O**: 2 × 18 = **36 g** por mol.\n\n**2. Massa inicial:** 111 g (o anidro).\n\n**3. Ganho percentual (sobre a massa inicial):** 36 ÷ 111 ≈ 0,324 → **≈ 32%**. Resposta **D**.",
        {"A": "≈ 14% sai de 18 ÷ 129: contar só **uma** água e dividir pela massa final do mono-hidrato (111 + 18). Dois erros juntos.",
         "B": "≈ 16% sai de 18 ÷ 111: esquecer o \"di\" e contar **uma** molécula de água só.",
         "C": "≈ 24% sai de 36 ÷ 147: dividir pela massa **final** (111 + 36). Isso é a porcentagem de água **no hidrato**, não o ganho em relação ao produto inicial.",
         "E": "≈ 75% sai de 111 ÷ 147: é a porcentagem de CaCl₂ **dentro** do hidrato, não um ganho."},
        "\"Ganho percentual\" = quanto **aumentou** ÷ quanto **havia no começo**. Divida pela massa inicial, não pela final.",
        [rec("cloreto_calcio", "correta"), rec("dessecante", "dica"), rec("assaad96", "analise", "Plataforma Assaad"), rec("espfis96", "analise", "Espaço da Física")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Ganho percentual de massa na hidratação do CaCl₂ (anidro → di-hidratado)"),
         cl(QUI, "Representação das transformações químicas", "Grandezas Químicas: massa, volume, mol, massa molar, constante de Avogadro", "Massa molar de sal hidratado")],
        "**Objetivo:** calcular uma variação percentual de massa a partir de massas molares.\n\n**O que facilita:** os dados são poucos e as contas curtas.\n\n**O que dificulta:** a **base** da porcentagem. Quem divide pela massa final chega a 24% (C), e quem esquece o \"di\" chega a 16% (B). Todas as alternativas erradas foram conferidas e saem de erros identificáveis (ver os distratores).\n\n**Dados do INEP:** H26 (implicações na produção ou consumo de recursos, identificando transformações químicas); difícil. Segundo o site No Gabarito, cerca de 26% dos candidatos acertaram.",
        "Se puder, pese um sachê de antimofo novo e, depois de uns dias aberto, pese de novo. Compare o ganho com a conta da questão. Em seguida, treine a diferença entre \"porcentagem de água no hidrato\" e \"ganho de massa\": são perguntas diferentes com os mesmos números.",
        "Antimofos de cloreto de cálcio são vendidos em supermercados; o sal absorve tanta água que chega a se dissolver nela (deliquescência), formando o líquido que se acumula no fundo do pote.",
        recp("cloreto_calcio", "dessecante"),
        ("https://plataformaassaad.com.br/questao-96-caderno-azul-do-enem-2023-dia-2/", "https://espacodafisica.com.br/blog/enem/2023/questao-96-antimofo-cloreto-calcio-hidratacao", "https://ncs.org.br/enem/questoes/2023/ciencias-da-natureza/96", "https://nogabarito.com.br/questao/enem-2023-d2-azul-096", OBJ)),
    "97": mc(
        "Um garoto comprou abacates verdes. A mãe disse para colocá-los num **recipiente fechado**, que amadureceriam mais rápido. Ele testou: parte no recipiente fechado, parte na fruteira aberta. Os do recipiente fechado amadureceram antes.\n\nA pergunta: o que causa essa aceleração?",
        "Frutos como o abacate liberam **etileno**, um **hormônio vegetal gasoso** que estimula o amadurecimento. Na fruteira aberta, o gás se espalha no ar. No recipiente fechado, ele **fica preso e se acumula** ao redor dos frutos, e o amadurecimento acelera. Resposta **A**.",
        {"B": "Num recipiente fechado a umidade tende a **aumentar** (o fruto transpira), não a diminuir. E umidade não é o sinal que dispara o amadurecimento.",
         "C": "O CO₂ até se acumula pela respiração do fruto, mas ele **retarda** o amadurecimento (por isso se usa atmosfera rica em CO₂ para conservar frutas).",
         "D": "O amadurecimento não depende de luz; frutos amadurecem no escuro (por exemplo, embrulhados em jornal).",
         "E": "O recipiente comum não isola o O₂ por completo e, se isolasse, o fruto respiraria menos, o que **atrasa** o amadurecimento."},
        "\"Embrulhar a fruta no jornal\" funciona pelo mesmo motivo: **prende o etileno**. Hormônio gasoso das plantas = etileno.",
        [rec("frutificacao", "correta"), rec("maturacao", "dica"), rec("desc97", "analise", "Descomplica"), rec("vst97", "analise", "Vstiba")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Etileno: hormônio gasoso do amadurecimento dos frutos"),
         cl(BIO, "Origem e evolução da vida", "A biologia como ciência: história, métodos, técnicas e experimentação", "Experimento com grupo controle: recipiente fechado × fruteira aberta")],
        "**Objetivo:** explicar um saber popular com base na fisiologia vegetal (etileno).\n\n**O que facilita:** o etileno é o \"clássico\" do amadurecimento.\n\n**O que dificulta:** C e E soam plausíveis para quem pensa em \"recipiente fechado = mudança na composição do ar\" sem saber que CO₂ alto e O₂ baixo **retardam** o amadurecimento.\n\n**Dados do INEP:** H3 (confrontar interpretações científicas com as do senso comum); difícil.",
        "Experimento fácil: três bananas verdes, uma num saco fechado sozinha, uma num saco fechado com uma maçã madura (que libera muito etileno) e uma ao ar livre. Os alunos registram a cor por alguns dias e discutem qual é o grupo controle.",
        "O setor de frutas usa câmaras com etileno controlado para amadurecer bananas e outros frutos perto da venda, e filtros que retiram o etileno para conservar frutas no transporte.",
        recp("frutificacao", "maturacao"),
        (DESC.format(s="aceleracao-desse-processo-e-causada-por"), "https://www.vstiba.com/questoes/enem/2023/103", OBJ)),
    "98": mc(
        "Algumas **lesmas-do-mar** comem algas e guardam os **cloroplastos** delas, que continuam funcionando dentro das células da lesma. Pesquisadores portugueses viram que as lesmas podem usar esses cloroplastos até melhor que as próprias algas.\n\nA pergunta: essa adaptação permite à lesma obter principalmente o quê?",
        "Cloroplasto é a organela da **fotossíntese**: com luz, CO₂ e água, produz **glicose**, um **carboidrato**. Se a lesma mantém cloroplastos ativos, ela passa a fabricar açúcar dentro das suas células. Resposta **B**.",
        {"A": "Ácidos nucleicos (DNA, RNA) não são o produto da fotossíntese. O cloroplasto tem DNA próprio, mas não \"produz\" ácidos nucleicos como alimento.",
         "C": "Proteínas são feitas nos ribossomos a partir de aminoácidos; não são o produto primário da fotossíntese.",
         "D": "Vitaminas não são o que o cloroplasto entrega como produto principal.",
         "E": "Lipídios podem ser fabricados depois, a partir dos açúcares, mas o produto **primário** da fotossíntese é o carboidrato."},
        "Palavra-chave do comando: **primariamente**. O primeiro produto da fotossíntese é o **açúcar** (carboidrato).",
        [rec("cleptoplastia", "correta"), rec("elysia", "dica"), rec("desc98", "analise", "Descomplica"), rec("obj23", "analise", "Curso Objetivo")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Cleptoplastia: cloroplastos roubados produzem carboidratos na lesma-do-mar"),
         cl(BIO, "Identidade dos seres vivos", "Autótrofos e heterótrofos", "Heterótrofo que passa a obter açúcar por fotossíntese")],
        "**Objetivo:** associar a organela (cloroplasto) ao seu produto (carboidrato) num contexto incomum.\n\n**O que facilita:** basta saber o que a fotossíntese produz.\n\n**O que dificulta:** o contexto estranho (animal com cloroplasto) pode fazer o aluno duvidar do óbvio.\n\n**Dados do INEP:** H28 (associar características adaptativas dos organismos ao seu modo de vida); difícil.",
        "Use o caso para revisar a teoria endossimbiótica: a lesma \"repete\" algo parecido com o que ocorreu na origem dos cloroplastos. Pergunte: a lesma vira autótrofa? (Discussão boa: ela continua precisando comer algas para repor os cloroplastos.)",
        "A *Elysia chlorotica* é estudada justamente porque consegue manter cloroplastos ativos por meses, algo raro entre animais.",
        recp("cleptoplastia", "elysia"),
        (DESC.format(s="essa-adaptacao-confere-esse-organismo-capacidade-de-obter-primariamente"), OBJ)),
    "99": mc(
        "A **leishmaniose visceral** é causada por um protozoário (*Leishmania*) e chega ao ser humano **de forma indireta, por vetores** do ambiente doméstico. O cão é um hospedeiro importante. Um centro de zoonoses quer verificar a presença do protozoário nos cães.\n\nA pergunta: em qual material do cão a presença do protozoário representa **risco de transmissão**?",
        "O vetor é o **mosquito-palha** (flebotomíneo, também chamado birigui), um inseto que **pica e suga sangue**. Ele se infecta ao picar um cão com o protozoário no **sangue** (e na pele) e depois transmite ao picar uma pessoa. Como a transmissão é **indireta, pelo vetor hematófago**, o material que importa é o **sangue**. Resposta **D**.",
        {"A": "A urina não é via de transmissão dessa doença; o protozoário chega às pessoas pela picada do inseto. (Urina de animais é lembrada na leptospirose.)",
         "B": "Saliva do cão não transmite leishmaniose; o texto diz que a transmissão é por vetor, não por contato direto. (Saliva é a via da raiva.)",
         "C": "Fezes estão ligadas a doenças de transmissão fecal-oral, não a doenças transmitidas por inseto que pica.",
         "E": "Conjuntivite aparece entre os sintomas do cão, mas a secreção ocular não é o que o mosquito-palha ingere."},
        "Doença transmitida por **inseto que pica** → o agente precisa estar no **sangue** do hospedeiro. Use a pista \"forma indireta, por vetores\".",
        [rec("leish_visceral", "correta"), rec("desc99", "analise", "Descomplica"), rec("vst99", "analise", "Vstiba")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Leishmaniose visceral: cão como reservatório e mosquito-palha como vetor"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Parasitismo com vetor hematófago")],
        "**Objetivo:** relacionar o modo de transmissão (vetor hematófago) ao material biológico de risco.\n\n**O que facilita:** o texto diz que a transmissão é indireta, por vetores.\n\n**O que dificulta:** a lista de sintomas (diarreia, conjuntivite, feridas) leva o aluno a escolher fezes ou secreção ocular, pensando em \"onde o protozoário aparece\" e não em **como ele é transmitido**.\n\n**Dados do INEP:** H30 (avaliar propostas que visam à preservação da saúde individual ou coletiva); classificada como \"impossível\", o nível mais difícil da escala.",
        "Faça um quadro com doenças e vias: raiva (saliva/mordida), leptospirose (urina), verminoses (fezes), leishmaniose, dengue e malária (picada de inseto → sangue). Depois discuta medidas de controle da leishmaniose: coleira repelente nos cães, limpeza de quintais com matéria orgânica (onde o mosquito-palha se cria).",
        "A leishmaniose visceral se espalhou de áreas rurais para cidades em várias regiões do Brasil; campanhas de saúde usam coleiras com inseticida em cães e testes sorológicos nos animais.",
        recp("leish_visceral"),
        (DESC.format(s="em-qual-material-biologico-dos-caes-presenca-desse-protozoario-representa-risco-de-transmissao"), "https://www.vstiba.com/questoes/enem/2023/105", OBJ)),
    "100": mc(
        "Um professor lança uma esfera **verticalmente para cima**; ela sobe, para e volta. Ele mostra uma tabela com todas as combinações possíveis: velocidade (v ≠ 0 para cima, v ≠ 0 para baixo ou v = 0) e aceleração (a ≠ 0 para cima, a ≠ 0 para baixo ou a = 0).\n\nA pergunta: qual combinação vale **no instante da altura máxima**?",
        "**Velocidade:** no ponto mais alto, a esfera **para por um instante** antes de inverter o sentido → **v = 0**.\n\n**Aceleração:** a gravidade **não desliga** no topo. O peso continua agindo, então a aceleração é **g, para baixo** → **a ≠ 0, para baixo**. (Se a aceleração fosse zero no topo, a esfera ficaria parada lá para sempre.)\n\nResposta **C**.",
        {"A": "Acerta v = 0, mas erra o sentido: a aceleração da gravidade aponta **para baixo** o tempo todo.",
         "B": "Erra as duas: no topo a velocidade é nula, e a aceleração não é. É o erro de achar que \"no topo tudo para\".",
         "D": "No topo a esfera não está subindo (v = 0), e a aceleração nunca aponta para cima nesse movimento.",
         "E": "Descreve a esfera **um pouco depois** do topo, já descendo. No instante exato da altura máxima, v = 0."},
        "No lançamento vertical, a aceleração é **sempre g para baixo**: subindo, no topo e descendo. Só a velocidade muda.",
        [rec("queda_livre", "correta"), rec("assaad100", "analise", "Plataforma Assaad"), rec("mem100", "analise", "Memorize Vestibular"), rec("fisnet23", "analise", "Física.net")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Grandezas fundamentais da mecânica: tempo, espaço, velocidade e aceleração", "Lançamento vertical: v = 0 e a = g para baixo na altura máxima"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Conceituação de grandezas vetoriais e escalares", "Módulo e sentido de velocidade e aceleração")],
        "**Objetivo:** distinguir velocidade e aceleração num ponto de inversão do movimento.\n\n**O que facilita:** a tabela organiza as possibilidades.\n\n**O que dificulta:** a concepção alternativa muito comum de que \"no topo a aceleração é zero\" (leva a B). A resolução do Curso Objetivo comenta ainda a resistência do ar: no topo ela se anula (pois v = 0) e sobra só o peso, então a conclusão não muda.\n\n**Dados do INEP:** H20 (caracterizar causas ou efeitos dos movimentos de objetos); dificuldade mediana.",
        "Jogue uma bola para cima e pergunte: \"no topo, ela está acelerando?\". Depois mostre que, se a aceleração fosse zero ali, a bola não voltaria. Um vídeo em câmera lenta ou um app de análise de vídeo ajuda a ver a velocidade passando por zero.",
        "A ideia de que \"no ponto mais alto tudo para\" é uma das concepções alternativas mais estudadas no ensino de Física; questões como essa medem justamente se o aluno separa velocidade de aceleração.",
        recp("queda_livre", "fisnet23"),
        ("https://plataformaassaad.com.br/questao-100-caderno-azul-do-enem-2023-dia-2/", "https://www.memorizevestibular.com/blog/questoes/enem-2023/dia-2-questao-100", DESC.format(s="escolha-que-corresponde-combinacao-correta-e"), OBJ)),
}

salvar(PROVA, F)

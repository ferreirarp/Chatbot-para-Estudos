#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 91 a 100."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-2-10-11-2024-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2024"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024/"
VST = "https://www.vstiba.com/questoes/enem/2024/{n}"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/segundo-dia/{s}/"
DS = {
    91: "muitas-pessoas-ainda-se-espantam-com-o-fato-de-um-passageiro-sair-ileso-de-um-acidente",
    92: "celulas-combustivel-microbianas-ccm-sao-capazes-de-gerar-eletricidade-partir-de-aguas",
    93: "no-senso-comum-considera-se-ainda-hoje-que-compostos-organicos-sao-substancias-presentes",
    94: "nimesulida-e-um-farmaco-pouco-soluvel-em-agua-utilizado-como-anti-inflamatorio",
    95: "nesse-contexto-essa-tecnica-e-importante-para-detectar-genes",
    96: "nos-automoveis-e-importante-garantir-que-o-centro-de-massa-cm-de-cada-conjunto-roda-pneu",
    97: "o-soro-caseiro-serve-para-combater-desidratacao-por-meio-da-reposicao-da-agua-e-sais-minerais",
    98: "ao-longo-processo-evolutivo-percebem-se-entre-esses-animais-perdas-e-ganhos-nos-padroes-citado",
    99: "uma-ambulancia-em-alta-velocidade-com-sirene-ligada-desloca-se-em-direcao-um-radar-operado-por",
    100: "a-natureza-da-imagem-formada-e-a-distancia-vertical-entre-cada-ponto-objeto-e-seu-correspondente-ponto-imagem-sao",
}
for n in range(91, 101):
    novo(f"ass{n}", f"Questão {n}: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
    novo(f"desc{n}", f"Questão {n}: resolução (Descomplica)", DESC.format(s=DS[n]), "comentario")
for n in (91, 92, 94, 95, 96, 97, 98, 100):
    novo(f"pol{n}", f"Questão {n}: resolução (Poliedro Resolve)", POL.format(n=n), "comentario")
for n in (92, 93, 94, 95, 96, 97, 98, 99):
    novo(f"vst{n}", f"Questão {n}: resolução (Vstiba)", VST.format(n=n), "comentario")

novo("teste_impacto", "Teste de impacto (inclui a zona de deformação dos veículos)", "https://pt.wikipedia.org/wiki/Teste_de_impacto", "wikipedia")
novo("cinto", "Cinto de segurança", "https://pt.wikipedia.org/wiki/Cinto_de_seguran%C3%A7a", "wikipedia")
novo("ccm", "Célula de combustível microbiana", "https://pt.wikipedia.org/wiki/C%C3%A9lula_de_combust%C3%ADvel_microbiana", "wikipedia")
novo("celula_comb", "Célula de combustível", "https://pt.wikipedia.org/wiki/C%C3%A9lula_de_combust%C3%ADvel", "wikipedia")
novo("composto_org", "Composto orgânico", "https://pt.wikipedia.org/wiki/Composto_org%C3%A2nico", "wikipedia")
novo("forca_vital", "Teoria da Força Vital", "https://pt.wikipedia.org/wiki/Teoria_da_For%C3%A7a_Vital", "wikipedia")
novo("wohler", "Síntese de Wöhler (ureia a partir do cianato de amônio)", "https://pt.wikipedia.org/wiki/S%C3%ADntese_de_W%C3%B6hler", "wikipedia")
novo("bronsted", "Teoria ácido-base de Brønsted-Lowry", "https://pt.wikipedia.org/wiki/Teoria_%C3%A1cido-base_de_Br%C3%B8nsted-Lowry", "wikipedia")
novo("acido_base", "Reação ácido-base", "https://pt.wikipedia.org/wiki/Rea%C3%A7%C3%A3o_%C3%A1cido%E2%80%93base", "wikipedia")
novo("centro_massa", "Centro de massa", "https://pt.wikipedia.org/wiki/Centro_de_massa", "wikipedia")
novo("mamiferos", "Mamíferos", "https://pt.wikipedia.org/wiki/Mam%C3%ADferos", "wikipedia")
novo("monotremata", "Monotremata (mamíferos que põem ovos)", "https://pt.wikipedia.org/wiki/Monotremata", "wikipedia")
novo("marsupiais", "Marsupiais", "https://pt.wikipedia.org/wiki/Marsupiais", "wikipedia")
novo("placentarios", "Placentários", "https://pt.wikipedia.org/wiki/Placent%C3%A1rios", "wikipedia")
novo("doppler", "Efeito Doppler", "https://pt.wikipedia.org/wiki/Efeito_Doppler", "wikipedia")
novo("radar_doppler", "Radar Doppler", "https://pt.wikipedia.org/wiki/Radar_Doppler", "wikipedia")
novo("espelho_concavo", "Espelho côncavo", "https://pt.wikipedia.org/wiki/Espelho_c%C3%B4ncavo", "wikipedia")
novo("espelho_esferico", "Espelho esférico", "https://pt.wikipedia.org/wiki/Espelho_esf%C3%A9rico", "wikipedia")

F = {
    "91": mc(
        "O texto explica que carro \"duro\", que quase não amassa na batida, **não** é o mais seguro. Desde 1958 os carros têm uma **região deformável** na frente (*crumple zone*), feita para amassar.\n\nA pergunta trata carro, ocupantes e muro como um **sistema isolado** e quer saber por que essa deformação protege os passageiros.",
        "Para amassar a lataria é preciso **realizar trabalho**: a energia de movimento (energia **cinética**) que o carro tinha vira energia de deformação da estrutura, calor e som. A zona deformável é desenhada para \"gastar\" essa energia **nela mesma**, em vez de repassá-la para a cabine e para as pessoas. Resposta **B**.\n\nUm detalhe que ajuda: amassar também **alonga o tempo** da batida, o que diminui a força média sobre os ocupantes. As duas ideias andam juntas, mas, entre as alternativas, só a B descreve o que a deformação faz corretamente.",
        {"A": "O airbag é disparado por **sensores** de desaceleração ligados a um circuito, não pela lataria amassando. Ele é um dispositivo à parte, citado no próprio texto (\"além dos cintos de segurança e dos airbags\").",
         "C": "Num **sistema isolado** a quantidade de movimento total **se conserva**; ela não é \"consumida\". O que pode ser transformada em outras formas é a energia cinética.",
         "D": "A zona deformável fica **na frente** do carro e é justamente a parte que se destrói. Quem protege os ocupantes como barreira é a cabine rígida, não a região que amassa.",
         "E": "Sem forças externas, a velocidade do **centro de massa** de um sistema isolado é **constante**. A deformação (força interna) não muda isso."},
        "Em batidas, separe as duas grandezas: **quantidade de movimento** se conserva no sistema isolado; **energia cinética** pode virar deformação, calor e som. Quem \"some\" numa colisão é a energia cinética, nunca a quantidade de movimento.",
        [rec("teste_impacto", "correta"), rec("cinto", "A"), rec("ass91", "analise", "Plataforma Assaad"), rec("desc91", "C", "Descomplica")],
        [cl(FIS, "Energia, trabalho e potência", "Conservação de energia mecânica e dissipação de energia", "Energia cinética dissipada na deformação da zona de impacto (crumple zone)"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Lei da conservação da quantidade de movimento (momento linear) e teorema do impulso", "Sistema isolado: quantidade de movimento conservada e centro de massa com velocidade constante")],
        "**Objetivo:** distinguir o que se conserva numa colisão (quantidade de movimento) do que se transforma (energia cinética).\n\n**O que facilita:** o texto diz que o sistema é isolado, o que elimina C e E para quem conhece a conservação do momento.\n\n**O que dificulta:** a explicação mais ensinada para o *crumple zone* é a do impulso (mais tempo, menos força). Quem só lembra dela pode procurar \"quantidade de movimento\" e cair na C, que usa o verbo errado (\"consome\").\n\n**Dados do INEP:** habilidade H18 (relacionar propriedades físicas, químicas ou biológicas de produtos, sistemas ou procedimentos tecnológicos às finalidades a que se destinam); dificuldade mediana (nota 554).",
        "Faça a \"queda do ovo\": soltar um ovo cru dentro de caixas com enchimentos diferentes (papel amassado, espuma, nada). Os alunos medem quanto o enchimento afunda e discutem para onde foi a energia. Depois compare com a frente de um carro em teste de impacto (vídeos de *crash test* são fáceis de achar).",
        "Programas de avaliação de segurança de carros novos, como o Latin NCAP, testam a deformação da frente dos veículos em batidas controladas; nota baixa costuma estar ligada a cabine que se deforma demais ou a estrutura que transfere a energia aos ocupantes.",
        recp("teste_impacto", "cinto"),
        (POL.format(n=91), ASS.format(n=91), DESC.format(s=DS[91]))),
    "92": mc(
        "Numa **célula a combustível microbiana (CCM)**, bactérias \"comem\" a matéria orgânica do esgoto (representada pelo acetato, CH₃COO⁻) e liberam elétrons. O esquema dá as duas semirreações:\n- **ânodo**: CH₃COO⁻ + 2 H₂O → 2 CO₂ + 7 H⁺ + **8 e⁻**\n- **cátodo**: 4 H⁺ + O₂ + **4 e⁻** → 2 H₂O\n\nA pergunta: qual é a **equação global**?",
        "Para somar semirreações, o número de elétrons perdidos tem de ser igual ao de elétrons ganhos.\n\n**1. Igualar os elétrons:** o ânodo libera 8 e⁻; o cátodo usa 4 e⁻. Multiplique o cátodo por **2**: 8 H⁺ + 2 O₂ + 8 e⁻ → 4 H₂O.\n\n**2. Somar:** CH₃COO⁻ + 2 H₂O + 8 H⁺ + 2 O₂ → 2 CO₂ + 7 H⁺ + 4 H₂O.\n\n**3. Cortar o que aparece dos dois lados:** sobram 1 H⁺ à esquerda (8 − 7) e 2 H₂O à direita (4 − 2).\n\n**CH₃COO⁻ + H⁺ + 2 O₂ → 2 CO₂ + 2 H₂O**. Resposta **C**.\n\nConferência: 2 C, 4 H e 6 O de cada lado; carga zero dos dois lados.",
        {"A": "É o que sai somando as semirreações **sem multiplicar o cátodo por 2**: sobram 4 e⁻ do lado dos produtos, que foram apagados. Os átomos fecham, mas a carga não: −1 à esquerda e +3 à direita.",
         "B": "Põe o acetato como **produto**, invertendo o sentido do processo (no ânodo ele é consumido). Além disso, não está balanceada: 1 C à esquerda e 2 C à direita.",
         "D": "Equivale a somar o ânodo com o cátodo **escrito ao contrário** (duas oxidações). Os átomos fecham, mas 16 elétrons foram apagados e a carga não bate (−1 contra +15). Ainda por cima produz O₂, que no esquema é consumido.",
         "E": "Equivale a somar o cátodo com o ânodo **escrito ao contrário** (duas reduções). Fabrica acetato a partir de CO₂, o oposto do tratamento do esgoto, e a carga não fecha (+11 contra −1)."},
        "Na equação global de uma pilha, **elétrons não aparecem**: multiplique as semirreações até os elétrons se cancelarem e só então some. Depois confira átomos **e carga**.",
        [rec("ccm", "enunciado"), rec("celula_comb", "dica"), rec("ass92", "analise", "Plataforma Assaad"), rec("desc92", "A", "Descomplica"), rec("vst92", "correta", "Vstiba")],
        [cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Soma de semirreações com igualação de elétrons numa célula a combustível microbiana"),
         cl(QUI, "Transformações Químicas e Energia", "Pilha", "Ânodo (oxidação do acetato) e cátodo (redução do O₂) numa célula a combustível")],
        "**Objetivo:** montar a equação global de uma célula eletroquímica a partir das semirreações.\n\n**O que facilita:** as semirreações estão prontas na figura; é só somar.\n\n**O que dificulta:** esquecer de igualar os elétrons leva direto à alternativa A, que tem os átomos certos e, por isso, parece balanceada. Só a conferência da **carga** denuncia o erro. As alternativas D e E pegam quem inverte uma das semirreações.\n\n**Dados do INEP:** H26 (avaliar implicações sociais, ambientais e/ou econômicas na produção ou no consumo de recursos energéticos ou minerais); dificuldade alta (nota 686).",
        "Peça que os alunos resolvam a questão em duplas: um soma sem igualar elétrons, o outro igualando. Depois os dois conferem a carga das duas equações. A diferença entre A e C fica evidente e vira regra prática.",
        "As células a combustível microbianas são estudadas como forma de tratar esgoto e, ao mesmo tempo, gerar um pouco de eletricidade. A reportagem usada no enunciado é do Jornal da USP, sobre pesquisas com esgoto sanitário e efluentes agroindustriais.",
        recp("ccm", "celula_comb"),
        (ASS.format(n=92), DESC.format(s=DS[92]), POL.format(n=92), VST.format(n=92))),
    "93": mc(
        "No dia a dia, \"orgânico\" costuma significar \"vindo de ser vivo\" ou \"sem agrotóxico\". O texto lembra que, na Química, a expressão já mudou de sentido ao longo de mais de 200 anos.\n\nA pergunta: como a ciência **atual** define composto orgânico?",
        "Hoje, composto orgânico é aquele formado principalmente por **carbono** (em geral ligado a hidrogênio, oxigênio, nitrogênio...). A origem não importa: um plástico fabricado a partir do petróleo é tão orgânico quanto a glicose de uma fruta. Resposta **E**.\n\nA virada histórica: no início do século XIX acreditava-se que só seres vivos produziam essas substâncias (a **teoria da força vital**). Em 1828, Friedrich Wöhler obteve a ureia em laboratório a partir de um composto inorgânico, e essa ideia foi perdendo força. A definição passou a ser pela **composição** (carbono), não pela origem.",
        {"A": "\"Bom para a saúde\" não define nada em Química. Há compostos orgânicos muito tóxicos, como o metanol e muitos agrotóxicos.",
         "B": "Muitos compostos orgânicos **não** são biodegradáveis ou demoram séculos para se degradar, como diversos plásticos.",
         "C": "O CO₂ é matéria-prima da fotossíntese, mas grande parte dos compostos orgânicos é sintetizada a partir de outras fontes, como o petróleo. A origem não entra na definição.",
         "D": "É o sentido de \"alimento orgânico\" (produzido sem agrotóxico), que é uso do comércio e da agricultura, não da Química."},
        "Quando a questão contrasta **senso comum** e **ciência**, as alternativas do senso comum (saudável, natural, sem agrotóxico) são as armadilhas. Em Química, orgânico = **carbono** como elemento central.",
        [rec("composto_org", "correta"), rec("forca_vital", "analise"), rec("wohler", "analise"), rec("ass93", "D", "Plataforma Assaad"), rec("desc93", "enunciado", "Descomplica")],
        [cl(QUI, "Compostos de Carbono", "Características gerais dos compostos orgânicos", "Definição atual de composto orgânico (carbono como elemento central) e abandono do vitalismo")],
        "**Objetivo:** reconhecer a definição científica atual de composto orgânico e separá-la dos usos do senso comum.\n\n**O que facilita:** a resposta é conceito básico da primeira aula de Química Orgânica.\n\n**O que dificulta:** as alternativas A, B e D usam sentidos comuns da palavra \"orgânico\" (alimento, saúde, natureza).\n\n**Dados do INEP:** H3 (confrontar interpretações científicas com as baseadas no senso comum, ao longo do tempo ou em diferentes culturas); dificuldade mediana (nota 590). A habilidade combina com o enunciado, que contrapõe senso comum e ciência.",
        "Monte uma tabela com rótulos reais: \"alimento orgânico\", \"adubo orgânico\", \"solvente orgânico\", \"lixo orgânico\". Os alunos decidem, para cada um, se o termo está no sentido químico ou no comercial. Feche com a história de Wöhler e da ureia.",
        "O selo de \"produto orgânico\" no Brasil é regulado pelo Ministério da Agricultura e se refere ao **modo de produção**, sem agrotóxicos sintéticos. É um bom exemplo de como a mesma palavra muda de sentido conforme o contexto.",
        recp("composto_org", "forca_vital", "wohler"),
        (ASS.format(n=93), DESC.format(s=DS[93]), VST.format(n=93))),
    "94": mc(
        "A nimesulida é um remédio pouco solúvel em água. Para dissolvê-la melhor, ela é tratada com uma **base de Brönsted-Lowry**: uma espécie que **captura um próton (H⁺)**. A molécula vira um íon (carregado), que se dissolve mais na água.\n\nA figura destaca cinco grupos da molécula: metila, sulfonamida, éter, fenila e nitro. A pergunta: qual deles reage com a base?",
        "Se a base **tira um H⁺**, o grupo que reage precisa ter um **hidrogênio ácido**, fácil de sair.\n\n- Éter e nitro: **não têm hidrogênio** no grupo destacado.\n- Metila e fenila: têm hidrogênios ligados a carbono, que praticamente não saem.\n- **Sulfonamida** (–SO₂–NH–): o H está ligado ao **nitrogênio**, e esse nitrogênio está preso ao grupo SO₂, que \"puxa\" elétrons com força. Isso deixa a ligação N–H mais fraca e estabiliza a carga negativa que fica depois que o H⁺ sai.\n\nÉ esse H do N que a base captura, formando o ânion solúvel. Resposta **A**.",
        {"B": "Na metila os hidrogênios estão ligados a carbono (C–H). Essa ligação quase não libera H⁺; metila não tem caráter ácido.",
         "C": "Os hidrogênios do anel aromático também são C–H e não saem com uma base comum. A fenila não tem caráter ácido.",
         "D": "O grupo nitro (–NO₂) não tem hidrogênio para doar. Ele ajuda a acidez de outra parte da molécula ao puxar elétrons, mas não é ele que reage.",
         "E": "O oxigênio do éter (C–O–C) não está ligado a hidrogênio, então não pode ceder H⁺."},
        "Pela definição de Brönsted-Lowry, base **recebe** H⁺ e ácido **doa** H⁺. Para achar onde a base ataca, procure o **H ligado a átomo eletronegativo** (O, N) e vizinho de grupos que puxam elétrons.",
        [rec("bronsted", "correta"), rec("acido_base", "dica"), rec("ass94", "analise", "Plataforma Assaad"), rec("pol94", "correta", "Poliedro"), rec("desc94", "D", "Descomplica")],
        [cl(QUI, "Água", "Conceitos de ácidos e base", "Ácido e base de Brönsted-Lowry: H ácido da sulfonamida da nimesulida"),
         cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos nitrogenados", "Sulfonamida: N–H ácido pela vizinhança do grupo SO₂")],
        "**Objetivo:** aplicar o conceito de Brönsted-Lowry a uma molécula orgânica e localizar o hidrogênio ácido.\n\n**O que facilita:** a figura nomeia os grupos e só a sulfonamida mostra um H fora de carbono.\n\n**O que dificulta:** o aluno pode não ligar \"base captura H⁺\" a \"procure o H que sai\" e escolher o nitro, que é o grupo mais \"chamativo\" (tem carga na fórmula). Também pesa a pouca familiaridade com sulfonamidas.\n\n**Dados do INEP:** H24 (utilizar códigos e nomenclatura da química para caracterizar materiais, substâncias ou transformações químicas); faixa de dificuldade \"impossível\" no item (nota 802), a mais alta do lote.",
        "Desenhe a molécula no quadro e peça que os alunos circulem todos os hidrogênios. Em seguida, classifiquem cada um em \"ligado a C\" ou \"ligado a N/O\". A sulfonamida aparece sozinha. Vale mostrar que o mesmo raciocínio explica por que fenol e ácido carboxílico são ácidos e o álcool comum quase não é.",
        "Transformar um fármaco pouco solúvel em sal é uma estratégia comum da indústria farmacêutica para melhorar a absorção. O artigo de onde saiu a questão, publicado na Química Nova, propõe usar comprimidos de nimesulida e propranolol para ensinar reações ácido-base.",
        recp("bronsted", "acido_base"),
        (ASS.format(n=94), POL.format(n=94), DESC.format(s=DS[94]), VST.format(n=94))),
    "95": mc(
        "O texto apresenta a **RT-PCR**: uma variação da PCR que usa a enzima **transcriptase reversa** para fabricar DNA a partir de **RNA**.\n\nA pergunta: por causa disso, essa técnica serve para detectar que tipo de gene?",
        "Um gene só produz RNA mensageiro quando está **ativo**, isto é, quando está sendo **transcrito** (expresso). Gene \"desligado\" está no DNA, mas não gera RNA.\n\nA RT-PCR parte justamente do **RNA** da célula: a transcriptase reversa copia esse RNA em DNA (cDNA), e a PCR multiplica a cópia. Se aparece produto, é porque havia RNA daquele gene, ou seja, o gene estava sendo **expresso**. Resposta **A**.\n\nÉ o mesmo princípio usado nos testes de covid-19 por RT-PCR, que procuram o RNA do vírus.",
        {"B": "Genes de plasmídeos são DNA. A RT-PCR não é específica para eles; ela detecta qualquer gene que esteja sendo transcrito, esteja no plasmídeo ou no cromossomo.",
         "C": "A técnica funciona com RNA de qualquer organismo (bactérias, plantas, humanos, vírus). Ser bacteriano não é o critério.",
         "D": "Dominância é um conceito da herança mendeliana (relação entre alelos no fenótipo). Não tem relação com detectar RNA.",
         "E": "Autossômico indica a localização do gene num cromossomo não sexual. A RT-PCR não distingue genes por cromossomo."},
        "Siga o caminho da informação: **DNA → RNA → proteína**. Se uma técnica começa pelo **RNA**, ela só \"enxerga\" genes que já foram transcritos, isto é, **expressos**.",
        [rec("rt_pcr", "correta"), rec("qpcr", "dica"), rec("ass95", "analise", "Plataforma Assaad"), rec("pol95", "correta", "Poliedro"), rec("desc95", "B", "Descomplica")],
        [cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "RT-PCR: transcriptase reversa converte RNA em cDNA"),
         cl(BIO, "Moléculas, células e tecidos", "Codificação da informação genética", "Expressão gênica: só genes transcritos produzem RNA")],
        "**Objetivo:** relacionar o uso de RNA como molde na RT-PCR com a detecção de genes em expressão.\n\n**O que facilita:** o texto informa que a técnica parte de fitas de RNA.\n\n**O que dificulta:** as alternativas D e E trazem termos de genética mendeliana que soam técnicos; B e C aproveitam a menção a procariotos no início do texto.\n\n**Dados do INEP:** H11 (reconhecer benefícios, limitações e aspectos éticos da biotecnologia); dificuldade muito alta (nota 731).",
        "Use a analogia da biblioteca: o DNA é o acervo inteiro; o RNA são os livros emprestados hoje. Quem quer saber o que está sendo **lido** olha os empréstimos (RNA), não o acervo. Depois mostre o caminho RNA → cDNA → PCR num esquema.",
        "A RT-PCR ficou conhecida durante a pandemia de covid-19 como o exame de referência para detectar o RNA do coronavírus em amostras de secreção.",
        recp("rt_pcr", "qpcr"),
        (ASS.format(n=95), POL.format(n=95), DESC.format(s=DS[95]), VST.format(n=95))),
    "96": mc(
        "Numa roda bem balanceada, o **centro de massa (CM)** fica exatamente no centro da roda. A figura mostra uma roda com o CM deslocado **para cima e para a direita** do centro, e cinco pontos possíveis para prender uma pecinha de chumbo.\n\nA pergunta: em que ponto prender o chumbo para trazer o CM de volta ao centro?",
        "O centro de massa \"se aproxima\" de onde há mais massa. Se o CM está deslocado para cima e para a direita, é porque sobra massa daquele lado. Para compensar, acrescenta-se massa no lado **diametralmente oposto**: **embaixo e à esquerda**.\n\nNa figura, o ponto que fica do lado oposto ao CM, passando pelo centro, é o **ponto 3**. Resposta **C**.\n\nÉ exatamente o que faz o borracheiro na máquina de balanceamento: prende o contrapeso do lado contrário ao excesso de massa.",
        {"A": "O ponto 1 fica em cima, no eixo vertical. Puxaria o CM ainda mais para cima e não corrigiria o desvio para a direita.",
         "B": "O ponto 2 fica à esquerda, na horizontal. Corrigiria só o desvio para a direita e deixaria o CM acima do centro.",
         "D": "O ponto 4 fica embaixo, na vertical. Corrigiria só o desvio para cima e deixaria o CM à direita do centro.",
         "E": "O ponto 5 fica do **mesmo lado** do CM. Colocar chumbo ali aumentaria o desbalanceamento."},
        "Para \"puxar\" o centro de massa de volta, ponha massa do **lado oposto** ao deslocamento, na reta que passa pelo CM e pelo centro.",
        [rec("centro_massa", "correta"), rec("ass96", "analise", "Plataforma Assaad"), rec("pol96", "E", "Poliedro"), rec("desc96", "correta", "Descomplica")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Centro de massa e a ideia de ponto material", "Balanceamento de roda: massa adicionada no lado oposto ao deslocamento do centro de massa")],
        "**Objetivo:** usar a ideia de centro de massa como \"média ponderada\" das posições das massas.\n\n**O que facilita:** a figura mostra claramente o CM fora do centro e a resposta é visual.\n\n**O que dificulta:** quem pensa que o chumbo deve ir \"onde está o problema\" escolhe o ponto 5. Os pontos 2 e 4 corrigem só uma das direções do desvio.\n\n**Dados do INEP:** H1 (reconhecer características ou propriedades de fenômenos ondulatórios ou oscilatórios, relacionando-os a seus usos em diferentes contextos); dificuldade mediana (nota 564). A habilidade indicada é a de oscilações, ligada à vibração da roda desbalanceada citada no texto.",
        "Prenda uma moeda com fita na borda de um prato descartável e tente equilibrá-lo na ponta de um lápis. Os alunos descobrem que precisam colar outra moeda do lado oposto para que o ponto de equilíbrio volte ao centro.",
        "O balanceamento de rodas é recomendado sempre que se trocam pneus; roda desbalanceada faz o volante vibrar e desgasta pneus e suspensão.",
        recp("centro_massa"),
        (ASS.format(n=96), POL.format(n=96), DESC.format(s=DS[96]), VST.format(n=96))),
    "97": mc(
        "Receita do soro caseiro: **duas colheres pequenas de sal** (NaCl) em **2 L** de água (mais o açúcar). A solução final tem **1,4 mg de íon sódio por mL**. Massas molares: NaCl = 58,5 g/mol; Na = 23 g/mol.\n\nA pergunta: qual a massa de NaCl em **uma** colher pequena?",
        "**1. Sódio total no soro:** 1,4 mg/mL × 2.000 mL = 2.800 mg = **2,8 g de Na**.\n\n**2. Converter sódio em NaCl:** em 58,5 g de NaCl há 23 g de Na. Então\nm(NaCl) = 2,8 × 58,5 ÷ 23 ≈ **7,1 g** de NaCl no total.\n\n**3. Dividir pelas duas colheres:** 7,1 ÷ 2 ≈ **3,6 g** por colher. Resposta **D**.",
        {"A": "0,7 g aparece quando se usa **1 L** em vez de 2 L (1,4 g de Na) e se divide pelas duas colheres **sem converter** sódio em NaCl: 1,4 ÷ 2 = 0,7. São dois erros somados.",
         "B": "1,8 g é o resultado de fazer a conversão para NaCl certo, mas com **1 L** em vez de 2 L: 1,4 × 58,5 ÷ 23 ÷ 2 ≈ 1,78 g.",
         "C": "2,8 g é a massa de **sódio** em todo o soro. Faltou converter para NaCl e dividir pelas duas colheres.",
         "E": "7,0 g é (arredondando) a massa de NaCl das **duas** colheres juntas (≈ 7,1 g). Faltou dividir por 2."},
        "A concentração dada é do **íon sódio**, não do sal. Calcule o sódio total, converta para NaCl pela proporção das massas molares (23 g de Na em 58,5 g de NaCl) e só no fim divida pelo número de colheres.",
        [rec("colera", "enunciado"), rec("ass97", "analise", "Plataforma Assaad"), rec("pol97", "correta", "Poliedro"), rec("desc97", "E", "Descomplica"), rec("vst97", "correta", "Vstiba")],
        [cl(QUI, "Água", "Concentração das soluções", "Concentração de íon sódio em mg/mL no soro caseiro"),
         cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Conversão de massa de Na em massa de NaCl pela proporção das massas molares")],
        "**Objetivo:** usar concentração e proporção de massas molares para chegar à massa de um sal.\n\n**O que facilita:** os números são simples e a receita está toda no texto.\n\n**O que dificulta:** são três etapas, e cada etapa esquecida leva a uma alternativa: sem converter Na em NaCl e sem dividir (C), sem dividir pelas colheres (E), usando 1 L (B), ou 1 L sem converter (A).\n\n**Dados do INEP:** H25 (caracterizar materiais ou substâncias, identificando etapas, rendimentos ou implicações biológicas, sociais, econômicas ou ambientais de sua obtenção ou produção); dificuldade muito alta (nota 721).",
        "Leve uma colher de café e uma balança de cozinha: os alunos medem quanto sal cabe numa colher rasa e comparam com os 3,6 g do cálculo. Discuta por que a receita precisa de medida certa (sal demais piora a desidratação).",
        "A terapia de reidratação oral é recomendada pela OMS e pelo Ministério da Saúde para diarreias; sachês prontos são distribuídos na rede pública, e o soro caseiro é a alternativa quando eles não estão disponíveis.",
        recp("colera"),
        (ASS.format(n=97), POL.format(n=97), DESC.format(s=DS[97]), VST.format(n=97))),
    "98": mc(
        "O cladograma mostra os três grandes grupos de mamíferos e o ancestral comum: **monotremados** (ornitorrinco, que põe ovos), **marsupiais** (canguru, cujo filhote nasce muito pequeno e termina de se desenvolver na bolsa) e **placentários** (elefante, com placenta).\n\nA pergunta: que mudança nos padrões de reprodução e nutrição do embrião aparece ao longo dessa evolução?",
        "Compare **de onde o embrião tira alimento** em cada grupo:\n- **Monotremados:** o ovo tem bastante **vitelo** (\"gema\"), que nutre o embrião até a eclosão; depois o filhote mama.\n- **Marsupiais:** o embrião usa pouco vitelo e por pouco tempo; nasce cedo e passa a maior parte do desenvolvimento **mamando** na bolsa.\n- **Placentários:** a nutrição vem da mãe pela **placenta**, e depois pela lactação.\n\nAo longo do cladograma, a **vesícula vitelínica perde importância** (perda), enquanto a nutrição pela mãe, com destaque para a **lactação**, ganha papel central (ganho). Resposta **E**.",
        {"A": "O cladograma não indica aumento de filhotes por ninhada. Ornitorrinco põe 1 a 3 ovos, cangurus costumam ter um filhote por vez e elefantes, um filhote. Não há essa tendência.",
         "B": "Todos os mamíferos têm **fecundação interna**, inclusive os monotremados. A passagem de externa para interna aconteceu muito antes, em ancestrais dos amniotas.",
         "C": "Todos os mamíferos já têm reprodução **exclusivamente sexuada**; não houve perda de reprodução assexuada dentro do grupo.",
         "D": "Os três grupos têm desenvolvimento **terrestre** (ovo com âmnio ou útero). A conquista do ambiente terrestre pelo embrião ocorreu antes do surgimento dos mamíferos."},
        "Em cladograma, compare o que muda **entre os ramos**. Se uma característica é igual em todos (fecundação interna, reprodução sexuada), ela não pode ser a \"perda ou ganho\" do grupo.",
        [rec("monotremata", "correta"), rec("marsupiais", "correta"), rec("placentarios", "D"), rec("mamiferos", "B"), rec("ass98", "analise", "Plataforma Assaad"), rec("desc98", "A", "Descomplica")],
        [cl(BIO, "Identidade dos seres vivos", "Evolução e padrões anatômicos e fisiológicos observados nos seres vivos", "Nutrição embrionária em mamíferos: vitelo, bolsa marsupial, placenta e lactação"),
         cl(BIO, "Identidade dos seres vivos", "Sistemática e as grandes linhas da evolução dos seres vivos", "Leitura de cladograma: Prototheria, Metatheria e Eutheria")],
        "**Objetivo:** ler um cladograma e reconhecer tendências evolutivas na reprodução dos mamíferos.\n\n**O que facilita:** os três animais desenhados são exemplos clássicos dos três grupos.\n\n**O que dificulta:** as alternativas B e D descrevem transições evolutivas reais, mas que ocorreram **antes** dos mamíferos; o aluno precisa notar que elas não diferenciam os ramos do cladograma.\n\n**Dados do INEP:** H16 (compreender o papel da evolução na produção de padrões, processos biológicos ou na organização taxonômica dos seres vivos); dificuldade muito alta (nota 702).",
        "Monte uma tabela com três colunas (ornitorrinco, canguru, elefante) e linhas: põe ovo? tem placenta? mama? fecundação? Os alunos preenchem e marcam as linhas que **mudam** entre colunas. Só essas podem responder a uma pergunta de \"perdas e ganhos\".",
        "O ornitorrinco, que põe ovos e amamenta sem ter mamilos (o leite escorre por poros da pele), é um dos animais mais estudados para entender a origem da lactação.",
        recp("monotremata", "marsupiais", "placentarios", "mamiferos"),
        (ASS.format(n=98), DESC.format(s=DS[98]), POL.format(n=98), VST.format(n=98))),
    "99": mc(
        "Uma ambulância com a sirene ligada vem **em direção** a um radar operado por uma pessoa. O radar emite ondas de rádio com frequência f₀, que batem na frente da ambulância e voltam com frequência fᵣ.\n\nA pergunta tem duas partes: (1) como o operador ouve a sirene durante a **aproximação**? (2) fᵣ é maior, menor ou igual a f₀?",
        "As duas partes são **efeito Doppler**: quando fonte e observador **se aproximam**, a frequência percebida **aumenta**.\n\n**1. Sirene:** a ambulância (fonte do som) se aproxima do operador. Ele percebe frequência maior, ou seja, som **mais agudo** do que o emitido.\n\n**2. Radar:** a onda de rádio chega à ambulância, que está vindo ao encontro dela (a ambulância \"recebe\" frequência maior). Ao refletir, a ambulância funciona como uma fonte em movimento na direção do radar, o que aumenta a frequência outra vez. Logo, **fᵣ > f₀**.\n\nResposta **D**.\n\nÉ exatamente assim que funcionam os radares de velocidade: medem a diferença entre fᵣ e f₀.",
        {"A": "Som mais grave é o que se ouve quando a ambulância **se afasta**. E fᵣ < f₀ também corresponderia a afastamento.",
         "B": "Acerta o som (mais agudo), mas erra o radar: com a ambulância vindo na direção do radar, a onda refletida volta com frequência **maior**, não menor.",
         "C": "Erra ao supor que a reflexão não muda a frequência. Isso só vale para um refletor **parado**; refletor em movimento altera a frequência (é o princípio do radar de velocidade).",
         "E": "Acerta o radar (fᵣ > f₀), mas erra o som: na aproximação o som fica **mais agudo**."},
        "Efeito Doppler em uma frase: **aproximação = frequência maior (som mais agudo)**; afastamento = frequência menor (mais grave). Vale para som e para ondas de rádio.",
        [rec("doppler", "correta"), rec("radar_doppler", "C"), rec("ass99", "analise", "Plataforma Assaad"), rec("desc99", "B", "Descomplica"), rec("vst99", "correta", "Vstiba")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Efeito Doppler do som da sirene e da onda de rádio refletida no radar"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Frequência percebida maior na aproximação entre fonte e observador")],
        "**Objetivo:** aplicar o efeito Doppler a dois tipos de onda (som e rádio) na mesma situação.\n\n**O que facilita:** a experiência cotidiana da sirene resolve a primeira parte.\n\n**O que dificulta:** a segunda parte envolve reflexão num objeto em movimento (Doppler \"duplo\"); quem acha que reflexão preserva a frequência marca C.\n\n**Dados do INEP:** H7 (selecionar testes de controle, parâmetros ou critérios para a comparação de materiais e produtos, tendo em vista a defesa do consumidor, a saúde do trabalhador ou a qualidade de vida); dificuldade alta (nota 645).",
        "Grave no celular o som de um carro ou moto passando na rua e toque devagar: a mudança de agudo para grave no instante da passagem fica clara. Depois explique que o radar de trânsito usa a mesma ideia com ondas de rádio.",
        "Radares meteorológicos Doppler medem a velocidade do vento dentro de nuvens de chuva e ajudam a prever tempestades; os radares de velocidade das estradas usam o mesmo princípio.",
        recp("doppler", "radar_doppler"),
        (ASS.format(n=99), DESC.format(s=DS[99]), VST.format(n=99))),
    "100": mc(
        "O **mirascópio** é formado por dois espelhos côncavos iguais encaixados um sobre o outro: o vértice de um coincide com o foco do outro. Um objeto (a raposinha) fica no fundo, sobre o vértice de E₁, e aparece uma imagem 3D \"flutuando\" na abertura de cima, em E₂. O esquema dá as medidas: **3,8 cm** do fundo até a borda e **3,8 cm** da borda até a abertura; a abertura tem **5 cm** de diâmetro.\n\nA pergunta: a imagem é real ou virtual, e qual a distância vertical entre o objeto e sua imagem?",
        "**1. Natureza:** pelo esquema, os raios que saem do objeto refletem em E₂, depois em E₁, e **se cruzam de verdade** na abertura de cima. Imagem formada pelo cruzamento dos próprios raios refletidos é **real** (por isso ela parece um objeto \"sólido\" ali).\n\n**2. Distância:** o objeto está no fundo (vértice de E₁) e a imagem na abertura (vértice de E₂). Somando as alturas do esquema: 3,8 + 3,8 = **7,6 cm**.\n\nImagem **real** a **7,6 cm** do objeto. Resposta **C**.\n\nPor que funciona: o objeto está no foco de E₂, então os raios saem de E₂ paralelos; E₁ recebe raios paralelos e os concentra no seu foco, que é o vértice de E₂, a abertura.",
        {"A": "5 cm é o **diâmetro da abertura** (medida horizontal), não a distância vertical entre objeto e imagem.",
         "B": "3,8 cm é a altura de **um** espelho só (a distância focal). Objeto e imagem estão nos dois vértices, separados pelos dois espelhos.",
         "D": "A distância está certa, mas a imagem não é virtual: os raios refletidos se cruzam de fato na abertura.",
         "E": "Erra as duas coisas: a imagem é real e a distância entre os vértices é 7,6 cm, não 3,8 cm."},
        "Imagem **real**: os raios refletidos se cruzam de verdade (dá para projetar num papel). Imagem **virtual**: só os prolongamentos dos raios se cruzam, \"atrás\" do espelho.",
        [rec("espelho_concavo", "correta"), rec("espelho_esferico", "D"), rec("ass100", "analise", "Plataforma Assaad"), rec("pol100", "correta", "Poliedro"), rec("desc100", "B", "Descomplica")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Óptica geométrica: lentes e espelhos", "Associação de dois espelhos côncavos com foco de um no vértice do outro (mirascópio)"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Formação de imagens", "Imagem real formada pelo cruzamento dos raios refletidos")],
        "**Objetivo:** identificar a natureza de uma imagem e localizar objeto e imagem num sistema de dois espelhos.\n\n**O que facilita:** o esquema já traz o caminho dos raios e as medidas.\n\n**O que dificulta:** o efeito de \"ilusão\" sugere imagem virtual (D, E). Na distância, o aluno pode pegar uma medida só (3,8 cm) ou a medida horizontal (5 cm).\n\n**Dados do INEP:** H6 (relacionar informações para compreender manuais de instalação ou utilização de aparelhos, ou sistemas tecnológicos de uso comum); dificuldade muito alta (nota 702).",
        "Se a escola tiver um mirascópio (é um brinquedo científico barato), deixe os alunos tentarem \"pegar\" a imagem. Depois use uma lupa ou espelho de maquiagem côncavo para projetar a imagem de uma janela num papel: imagem real é a que aparece na tela.",
        "O mirascópio é vendido como brinquedo de ilusão de óptica; o mesmo princípio de espelhos côncavos aparece em telescópios refletores e em fornos solares.",
        recp("espelho_concavo", "espelho_esferico"),
        (ASS.format(n=100), POL.format(n=100), DESC.format(s=DS[100]))),
}

if __name__ == "__main__":
    salvar(PROVA, F)

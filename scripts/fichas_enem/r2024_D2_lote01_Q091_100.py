#!/usr/bin/env python3
"""ENEM 2024, reaplicação (PPL), 2º dia (caderno 7, azul): fichas das questões 91 a 100."""
import base
from base import cl, mc, novo, rec, recp, salvar

base.DATA = "2026-12-07"
PROVA = "2024_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024-ppl-dia-2/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2024-2/2dia/enem2024-2_2dia.pdf"
WP = "https://pt.wikipedia.org/wiki/"

novo("objetivo", "Resolução comentada da 2ª aplicação do ENEM 2024, 2º dia (Curso Objetivo, PDF)", OBJ, "comentario")
for n in range(91, 101):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("breno91", "Questão 91: climatizador evaporativo (Salinha do Breno)", "https://salinhadobreno.com.br/questoes-enem-fisica/2024-ppl/questao-91-climatizador-evaporativo/", "comentario")
novo("breno98", "Questão 98: fusível de 1000 A (Salinha do Breno)", "https://salinhadobreno.com.br/questoes-enem-fisica/2024-ppl/questao-98-fusivel-temperatura-fusao/", "comentario")
novo("breno100", "Questão 100: poluição azul e LED (Salinha do Breno)", "https://salinhadobreno.com.br/questoes-enem-fisica/2024-ppl/questao-100-poluicao-azul-led/", "comentario")
novo("mem96", "Questão 96 resolvida passo a passo (Memorize Vestibular)", "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-2-questao-96", "comentario")
novo("rafael96", "Questão 96 resolvida em etapas (Prof. Rafael Teixeira)", "https://profrafaelteixeira.com.br/banco-de-questoes/enem-ppl-natureza/2024/questao-96/", "comentario")
novo("dudow93", "Enem PP 2024, questão 93 (Dudow)", "https://dudow.com.br/q/Enem-PP/2024/93", "comentario")
novo("griffith", "Experimento de Griffith", WP + "Experimento_de_Griffith", "wikipedia")
novo("hidrolise", "Hidrólise", WP + "Hidr%C3%B3lise", "wikipedia")
novo("fusivel", "Fusível", WP + "Fus%C3%ADvel", "wikipedia")
novo("poluicao_luminosa", "Poluição luminosa", WP + "Polui%C3%A7%C3%A3o_luminosa", "wikipedia")
novo("igm", "Imunoglobulina M", WP + "Imunoglobulina_M", "wikipedia")
novo("umidade_relativa", "Umidade relativa", WP + "Umidade_relativa", "wikipedia")
novo("nanotecnologia", "Nanotecnologia", WP + "Nanotecnologia", "wikipedia")
novo("competicao", "Competição (biologia)", WP + "Competi%C3%A7%C3%A3o_(biologia)", "wikipedia")
novo("fluorescencia", "Fluorescência", WP + "Fluoresc%C3%AAncia", "wikipedia")

F = {
    "91": mc(
        "Um **climatizador evaporativo** esfria o ar fazendo-o passar por um painel molhado: parte da água evapora e, para evaporar, **retira calor do ar**. Quanto maior a queda de temperatura, mais eficiente o aparelho.\n\nA Tabela 1 dá a redução de temperatura conforme a **temperatura de entrada** (colunas) e a **umidade relativa** (linhas). A Tabela 2 dá a temperatura média e a umidade de cinco cidades em setembro.\n\nA pergunta: em qual cidade o climatizador é mais eficiente?",
        "Basta cruzar cada cidade com a Tabela 1 (linha = faixa de umidade; coluna = temperatura):\n- Barbalha: 26,0 °C e 58% → **5,7 °C**\n- Belém: 27,5 °C e 75% → **2,6 °C**\n- Cáceres: 28,5 °C e 51% → **6,2 °C**\n- Corumbá: 27,0 °C e 52% → **5,9 °C**\n- Janaúba: 25,5 °C e 40% → **7,1 °C**\n\nA maior redução é a de **Janaúba**. Resposta **E**.\n\nO motivo físico: ar seco (umidade baixa) aceita mais vapor, então mais água evapora e mais calor é retirado. A umidade pesa muito mais que a temperatura: de uma faixa de umidade para outra a redução muda 1,5 °C ou mais; de uma coluna para a vizinha, só 0,1 a 0,2 °C.",
        {"A": "Barbalha tem umidade de 58% (faixa 50-59): a redução é 5,7 °C, menor que a de Janaúba (7,1 °C).",
         "B": "Belém é a cidade mais úmida (75%). O ar quase saturado aceita pouco vapor: a redução é só 2,6 °C, a **pior** das cinco.",
         "C": "Cáceres é a cidade **mais quente** (28,5 °C), e é a armadilha: a redução lá é 6,2 °C. Ela perde para Janaúba porque está numa faixa de umidade mais alta (51%).",
         "D": "Corumbá (27,0 °C e 52%) fica na faixa 50-59%: redução de 5,9 °C, menor que a de Janaúba."},
        "Em tabela de dupla entrada, ache **linha e coluna** de cada opção e compare os números. Não escolha pela intuição (\"mais quente = mais eficiente\").",
        [rec("umidade_relativa", "correta"), rec("breno91", "C", "Salinha do Breno"), rec("ass91", "analise", "Plataforma Assaad")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Mudanças de estado físico e calor latente de transformação", "Resfriamento por evaporação em climatizadores"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Observações e mensurações: representação de grandezas físicas como grandezas mensuráveis", "Leitura de tabela de dupla entrada (temperatura × umidade)")],
        "**Objetivo:** ler uma tabela de dupla entrada e relacionar umidade do ar com a eficiência do resfriamento evaporativo.\n\n**O que facilita:** a resposta sai só da leitura das tabelas; nenhuma conta é necessária.\n\n**O que dificulta:** a intuição de que a cidade mais quente (Cáceres, alternativa C) teria o maior resfriamento. Seguindo a tabela, Cáceres dá 6,2 °C, abaixo dos 7,1 °C de Janaúba.\n\n**Dados do INEP:** habilidade H21; dificuldade mediana.",
        "Molhe um pano e prenda na frente de um ventilador; meça a temperatura do ar com e sem o pano num dia seco e num dia úmido (ou compare com a previsão de umidade). Ligue ao suor: por que sentimos mais calor em dias abafados?",
        "Climatizadores evaporativos são vendidos como alternativa barata ao ar-condicionado. A questão mostra o limite deles: funcionam bem no interior seco (como o norte de Minas) e mal em cidades muito úmidas, como Belém.",
        recp("umidade_relativa", "breno91"),
        ("https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_reaplicacao_PPL_D2_CD7.pdf", ASS.format(n=91), "https://salinhadobreno.com.br/questoes-enem-fisica/2024-ppl/questao-91-climatizador-evaporativo/")),
    "92": mc(
        "A tirinha e o texto falam da **impermeabilização do solo** nas cidades: com asfalto e concreto, a chuva não infiltra. Ela escorre pela superfície e leva lixo e sujeira direto para rios e córregos.\n\nA pergunta: que ação reduziria a contaminação dos cursos de água causada por esse escoamento?",
        "O problema nasce da **falta de áreas onde a água infiltre**. **Parques e espaços arborizados** devolvem solo permeável à cidade: a chuva infiltra, o escoamento superficial diminui e menos sujeira é arrastada para os rios. O solo e a vegetação ainda retêm parte das partículas e poluentes. Resposta **D**.",
        {"A": "Reciclar o lixo seco reduz o lixo nas ruas, mas não devolve ao solo a capacidade de absorver água. A enxurrada continua carregando o que estiver no asfalto.",
         "B": "Fossas sépticas tratam o **esgoto das casas**. O problema do texto é a água da **chuva** que escorre pelas vias.",
         "C": "Vasos ocupam uma área minúscula e isolada do solo. Não mudam o escoamento de uma rua inteira.",
         "E": "Canalizar rios acelera o escoamento e leva a sujeira mais depressa para os cursos de água. Não ataca a impermeabilização."},
        "Ache **a causa** descrita no texto (aqui, o solo que não absorve água) e escolha a ação que age sobre ela.",
        [rec("ass92", "correta", "Plataforma Assaad"), rec("objetivo", "analise", "Curso Objetivo")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Impermeabilização do solo urbano e poluição difusa dos rios"),
         cl(BIO, "Ecologia e ciências ambientais", "Conservação e recuperação de ecossistemas", "Áreas verdes urbanas e infiltração da água da chuva")],
        "**Objetivo:** propor uma intervenção que mitigue um impacto ambiental urbano.\n\n**O que facilita:** a tirinha já fala em ciclo hidrológico; a ideia de \"devolver área permeável\" é direta.\n\n**O que dificulta:** A, B e E são ações ambientalmente positivas ou comuns em cidades, mas não atacam a causa apontada no texto.\n\n**Dados do INEP:** habilidade H12; dificuldade classificada como difícil.",
        "Em grupos, os alunos mapeiam (por imagem de satélite gratuita) um bairro da cidade e estimam a fração de área permeável. Depois propõem onde colocar jardins de chuva, calçadas verdes ou praças.",
        "Cidades brasileiras sofrem com alagamentos cada vez mais frequentes. Soluções baseadas na natureza, como parques lineares e \"jardins de chuva\", são discutidas como forma de aumentar a infiltração e reduzir enchentes.",
        recp("ass92", "objetivo"),
        (ASS.format(n=92),)),
    "93": mc(
        "A figura mostra o experimento de **Griffith (1928)** com pneumococos injetados em camundongos:\n1. bactérias **não virulentas** vivas → camundongo **vive**;\n2. bactérias **virulentas** vivas → camundongo **morre**;\n3. virulentas **mortas pelo calor** → camundongo **vive**;\n4. não virulentas vivas **+** virulentas mortas pelo calor → camundongo **morre**.\n\nA pergunta: qual hipótese esse experimento testou?",
        "O resultado-chave é o 4º: nenhuma das duas injeções sozinha matava, mas a **mistura** matou. A explicação é que algo das bactérias virulentas mortas (depois se descobriu que era o **DNA**) passou para as não virulentas vivas e as tornou virulentas. Esse fenômeno é a **transformação bacteriana**. A hipótese testada é que **a virulência pode ser transferida de uma bactéria para outra**. Resposta **D**.",
        {"A": "Nada no experimento mede mutações causadas pelo calor. O calor só foi usado para matar as bactérias virulentas.",
         "B": "Que o calor mata bactérias já era sabido e serve apenas como preparação do grupo 3. Não é a pergunta do experimento.",
         "C": "O grupo 3 mostra o contrário: depois do aquecimento, as virulentas **deixaram** de matar.",
         "E": "Em nenhum grupo a quantidade de bactérias varia. O que muda é o tipo de bactéria e se ela está viva ou morta."},
        "Em experimento com vários grupos, procure **o grupo que dá um resultado surpreendente**. A hipótese testada costuma ser a que explica esse resultado.",
        [rec("griffith", "correta"), rec("ass93", "analise", "Plataforma Assaad"), rec("dudow93", "E", "Dudow")],
        [cl(BIO, "Origem e evolução da vida", "A biologia como ciência: história, métodos, técnicas e experimentação", "Experimento de Griffith: hipótese e grupos experimentais"),
         cl(BIO, "Moléculas, células e tecidos", "Codificação da informação genética", "Transformação bacteriana: princípio transformante (DNA)")],
        "**Objetivo:** identificar a hipótese de um experimento histórico a partir do desenho experimental.\n\n**O que facilita:** a figura é clara e o resultado do 4º grupo chama atenção.\n\n**O que dificulta:** A, B e C falam de calor, que aparece em dois grupos; quem lê só a parte de cima da figura pode achar que o experimento era sobre o efeito do calor.\n\n**Dados do INEP:** habilidade H29; dificuldade mediana.",
        "Apresente só os grupos 1 a 3 e peça uma previsão para o grupo 4. A surpresa ajuda a fixar o conceito. Depois conecte com Avery, MacLeod e McCarty (1944), que identificaram o DNA como o \"princípio transformante\".",
        "A transformação bacteriana é um dos caminhos pelos quais genes de resistência a antibióticos se espalham entre bactérias, um problema de saúde pública atual.",
        recp("griffith", "transf_horizontal"),
        (ASS.format(n=93), "https://dudow.com.br/q/Enem-PP/2024/93")),
    "94": mc(
        "Um anestésico em creme usa **nanocápsulas**: um núcleo oleoso com os princípios ativos (prilocaína e lidocaína) envolvido por uma parede de **polímero biodegradável e semipermeável**. A figura compara o produto normal, que fica na superfície da pele, com o nanoencapsulado: as cápsulas atravessam a **epiderme** e os princípios ativos aparecem soltos na **derme**.\n\nA pergunta: o que o uso dessas nanocápsulas implica?",
        "As cápsulas são tão pequenas que **penetram** a epiderme, levando os princípios ativos protegidos dentro delas. Como a parede é biodegradável, ela vai se desfazendo no caminho e **libera** o anestésico na derme, onde estão as terminações nervosas. Resultado: **mais transporte e mais absorção** do princípio ativo. Resposta **E**.",
        {"A": "O encapsulamento protege o fármaco, e a figura mostra a liberação na derme, não uma migração para a hipoderme que encurtaria a ação.",
         "B": "A camada de gordura (tecido adiposo) fica na **hipoderme**, abaixo da derme. A figura mostra as cápsulas atravessando a epiderme, não ficando presas nela.",
         "C": "Na figura, o princípio ativo aparece solto na **derme**. A epiderme é só o caminho das cápsulas.",
         "D": "A nanotecnologia torna a entrega **mais** eficiente; a ideia de precisar de mais creme vai contra o que o texto descreve."},
        "Em questões com figura de \"antes e depois\", compare **onde** o princípio ativo aparece em cada caso. A figura costuma responder sozinha.",
        [rec("nanotecnologia", "correta"), rec("ass94", "analise", "Plataforma Assaad")],
        [cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Nanocápsulas biodegradáveis para entrega de anestésico na pele"),
         cl(BIO, "Moléculas, células e tecidos", "Principais tecidos animais e vegetais", "Camadas da pele: epiderme, derme e hipoderme")],
        "**Objetivo:** interpretar a função de uma nanotecnologia de liberação de fármacos a partir de texto e figura.\n\n**O que facilita:** a figura mostra claramente as cápsulas atravessando a epiderme e o princípio ativo na derme.\n\n**O que dificulta:** é preciso saber a ordem das camadas da pele (a gordura está na hipoderme) para descartar B.\n\n**Dados do INEP:** habilidade H2; dificuldade mediana.",
        "Desenhe as três camadas da pele no quadro e peça que os alunos marquem onde ficam terminações nervosas, vasos e gordura. Depois discuta por que um anestésico precisa chegar à derme.",
        "A nanotecnologia em cosméticos e remédios é uma área de pesquisa forte no Brasil. O texto vem de uma reportagem da revista Pesquisa Fapesp sobre inovações de laboratórios brasileiros.",
        recp("nanotecnologia", "ass94"),
        (ASS.format(n=94),)),
    "95": mc(
        "O PET é um **poliéster**: suas unidades estão ligadas por grupos **éster** (–COO–). O esquema mostra a reciclagem química: um pedaço do PET reage com **água** (H₂O), com catalisador, e a ligação éster se parte. De um lado sai um **ácido carboxílico** (–COOH); do outro, um **álcool** (–OH ligado ao CH₂).\n\nA pergunta: que reação é essa?",
        "Uma molécula de **água** quebrou uma ligação, e cada parte ficou com um pedaço dela (H de um lado, OH do outro). Isso é **hidrólise** (do grego: \"quebra pela água\"). Aqui é uma hidrólise de éster: éster + água → ácido carboxílico + álcool. Resposta **A**.",
        {"B": "Eterificação forma **éteres** (C–O–C entre dois carbonos sem carbonila). No esquema não se forma éter; se desfaz um éster.",
         "C": "Esterificação é o **contrário**: ácido + álcool → éster + água. O esquema vai no sentido inverso.",
         "D": "Neutralização é ácido + base → sal + água. Não há base no esquema, e o produto é um ácido, não um sal.",
         "E": "Na transesterificação o éster reage com um **álcool** e forma outro éster. Aqui o reagente é água e o produto é um ácido carboxílico."},
        "Viu **H₂O como reagente** quebrando uma molécula em duas? Pense em **hidrólise**. Esterificação e hidrólise de éster são a mesma reação em sentidos opostos.",
        [rec("hidrolise", "correta"), rec("polimero", "dica"), rec("ass95", "analise", "Plataforma Assaad")],
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Hidrólise de éster: ácido carboxílico + álcool"),
         cl(QUI, "Compostos de Carbono", "Noções básicas sobre polímeros", "Reciclagem química do PET (poliéster)")],
        "**Objetivo:** reconhecer o tipo de reação orgânica pelo esquema reagentes → produtos.\n\n**O que facilita:** a água aparece explicitamente como reagente.\n\n**O que dificulta:** as palavras parecidas (esterificação, transesterificação). Quem só reconhece \"tem éster\" no PET pode marcar C ou E.\n\n**Dados do INEP:** habilidade H26; dificuldade mediana.",
        "Monte no quadro a reação ácido acético + etanol ⇌ acetato de etila + água. Leia da esquerda para a direita (esterificação) e da direita para a esquerda (hidrólise). Depois mostre a transesterificação do biodiesel para comparar.",
        "A reciclagem química do PET (despolimerização) recupera os monômeros e permite fazer plástico novo com qualidade de material virgem, ao contrário da reciclagem mecânica, que degrada o polímero a cada ciclo.",
        recp("hidrolise", "polimero"),
        (ASS.format(n=95),)),
    "96": mc(
        "Uma compradora descobriu, dias depois da compra, que o cavalo tinha uma doença viral. Na Justiça, quer provar que o animal **já chegou doente**. O texto dá as regras para \"datar\" a infecção:\n- **IgM** positivo = infecção **recente**;\n- **IgG** = infecção **mais antiga**;\n- **avidez** alta = infecção inicial mais antiga.\n\nA pergunta: que resultado favorece a compradora?",
        "Ela precisa mostrar que a infecção é **anterior** à compra, ou seja, nada recente.\n- **IgM negativo**: não há sinal de infecção recente (dos últimos dias).\n- **IgG positivo**: o animal já teve contato com o vírus há mais tempo.\n\nCom esse par, a avidez nem precisa ser analisada: a infecção já é antiga o bastante para ter passado a fase do IgM. Resposta **C**.",
        {"A": "IgM positivo e IgG de **baixa avidez** é o retrato de uma infecção **recente** e primária. Isso favorece a vendedora: o cavalo pode ter se infectado na nova propriedade.",
         "B": "Sem IgM e sem IgG não há sinal de infecção, e falar em avidez sem IgG não faz sentido. Esse resultado não prova que o cavalo chegou doente.",
         "D": "Com **IgM positivo** existe indício de infecção recente (primária ou recorrente), então o resultado não descarta que a infecção tenha ocorrido depois da compra.",
         "E": "IgM positivo e IgG negativo indica infecção **bem recente**, tão nova que o IgG ainda não apareceu. Favorece a vendedora."},
        "Guarde a ordem: **IgM chega primeiro e vai embora; IgG chega depois e fica**. IgM = agora; IgG = já faz tempo.",
        [rec("igm", "correta"), rec("sistema_imune", "dica"), rec("mem96", "analise", "Memorize Vestibular"), rec("rafael96", "D", "Prof. Rafael Teixeira")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Antígenos e anticorpos", "IgM, IgG e avidez na datação de infecções"),
         cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Cinética da resposta imune humoral primária")],
        "**Objetivo:** aplicar a cinética dos anticorpos (IgM antes, IgG depois) a um caso concreto.\n\n**O que facilita:** o próprio texto dá o significado de IgM, IgG e avidez.\n\n**O que dificulta:** é preciso se colocar no lugar da compradora (quer provar infecção **antiga**). Quem perde esse foco marca A ou E, que descrevem infecção recente.\n\n**Dados do INEP:** habilidade H14; dificuldade fácil.",
        "Desenhe no quadro o gráfico clássico de concentração de anticorpos × tempo (pico de IgM e depois IgG). Dê resultados fictícios de exames e peça que os alunos \"datem\" a infecção. O mesmo raciocínio é usado no pré-natal para toxoplasmose e rubéola.",
        "Testes de IgM, IgG e avidez são usados no acompanhamento de gestantes para saber se uma infecção (como a toxoplasmose) aconteceu antes ou durante a gravidez, o que muda o risco para o bebê.",
        recp("igm", "sistema_imune", "mem96"),
        (ASS.format(n=96), "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-2-questao-96", "https://profrafaelteixeira.com.br/banco-de-questoes/enem-ppl-natureza/2024/questao-96/", OBJ)),
    "97": mc(
        "Plásticos comuns demoram muito para se degradar. O texto diz que os novos polímeros biodegradáveis têm **grupos ésteres hidrolisáveis**, que os microrganismos conseguem quebrar.\n\nAs alternativas trazem cinco unidades que se repetem (monômeros) de polímeros diferentes. A pergunta: qual delas representa o polímero melhor assimilado pelos microrganismos?",
        "O texto já entrega o critério: procure o grupo **éster**, um carbono com **duplo O** (C=O) ligado a **outro O** que continua a cadeia (–CO–O–). Só a alternativa **B** tem esse grupo: é a unidade de um **poliéster**. Resposta **B**.",
        {"A": "Só carbonos e hidrogênios: é um hidrocarboneto do tipo do polietileno, sem grupo que a água consiga quebrar facilmente. Por isso esses plásticos duram tanto no ambiente.",
         "C": "Tem C=O ligado a **N**: é um grupo **amida**, como no náilon. Amidas também podem ser hidrolisadas, mas o texto pede éster.",
         "D": "Tem um O entre dois carbonos **sem** C=O: é um **éter** (poliéter). Éteres são bem resistentes à hidrólise.",
         "E": "Hidrocarboneto com cloro: é a unidade do **PVC**, também muito persistente."},
        "Éster: **C=O com O do lado** (–COO–). Amida: **C=O com N do lado** (–CON–). Éter: **O sozinho entre carbonos** (C–O–C).",
        [rec("polimero", "correta"), rec("ass97", "analise", "Plataforma Assaad")],
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Reconhecimento dos grupos éster, amida e éter em polímeros"),
         cl(QUI, "Compostos de Carbono", "Polietileno, poliestireno, PVC, Teflon, náilon", "Poliésteres biodegradáveis × polímeros persistentes")],
        "**Objetivo:** reconhecer a função éster numa unidade de polímero.\n\n**O que facilita:** o enunciado diz qual grupo procurar.\n\n**O que dificulta:** confundir éster com amida (C) ou éter (D), que também têm heteroátomos na cadeia.\n\n**Dados do INEP:** habilidade H19; dificuldade classificada como difícil, o que mostra que reconhecer funções orgânicas em estruturas desenhadas ainda é um ponto fraco.",
        "Faça um \"jogo de cartas\" com estruturas de funções oxigenadas e nitrogenadas; os alunos agrupam por função. Depois relacione cada função a um polímero do dia a dia (PET, náilon, PVC, polietileno).",
        "Plásticos biodegradáveis, como o PLA (um poliéster feito a partir do amido de milho), aparecem em copos e embalagens. Mas muitos só se degradam bem em compostagem industrial, não no lixo comum.",
        recp("polimero", "ass97"),
        (ASS.format(n=97),)),
    "98": mc(
        "Um fusível tem um fio que esquenta com a corrente (efeito Joule). O texto dá um modelo simplificado: **a cada 4 A de corrente, a temperatura sobe 1 °C**. O fio deve **derreter** quando a corrente chega a 1.000 A, para proteger um equipamento que opera abaixo disso. A tabela dá a temperatura de fusão de cinco materiais (Fr 27 °C; Sn 232 °C; Zn 420 °C; Ag 960 °C; Si 1.400 °C).\n\nA pergunta: qual material serve para o fusível?",
        "Com 1.000 A, a temperatura sobe 1.000 ÷ 4 = **250 °C**. O fio precisa derreter **antes** de chegar a esse ponto, mas não pode derreter com correntes pequenas. O material com ponto de fusão logo abaixo de 250 °C é o **estanho (232 °C)**: pelo modelo do texto, ele funde com cerca de 232 × 4 ≈ 928 A, pouco antes do limite. Resposta **A**.",
        {"B": "O frâncio funde a 27 °C, praticamente a temperatura ambiente. Pelo modelo, bastariam cerca de 27 × 4 = 108 A para derreter: o fusível queimaria com o equipamento funcionando normalmente.",
         "C": "A prata só funde a 960 °C, o que exigiria cerca de 960 × 4 = 3.840 A. O fusível não abriria em 1.000 A e o equipamento ficaria desprotegido.",
         "D": "O silício funde a 1.400 °C (cerca de 5.600 A pelo modelo). Além de não proteger, é um semicondutor, não um bom condutor para o fio.",
         "E": "O zinco funde a 420 °C, o que exigiria cerca de 420 × 4 = 1.680 A. Em 1.000 A o fio ainda estaria inteiro."},
        "Transforme a corrente-limite em **temperatura** (aqui, ÷ 4) e escolha o material que derrete **logo abaixo** dela: nem cedo demais, nem tarde demais.",
        [rec("fusivel", "correta"), rec("breno98", "B", "Salinha do Breno"), rec("ass98", "analise", "Plataforma Assaad")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Efeito Joule", "Fusível: temperatura do fio proporcional à corrente"),
         cl(FIS, "O calor e os fenômenos térmicos", "Mudanças de estado físico e calor latente de transformação", "Escolha do material pela temperatura de fusão")],
        "**Objetivo:** usar uma relação de proporcionalidade (4 A por 1 °C) para escolher o material de um fusível.\n\n**O que facilita:** a conta é uma única divisão.\n\n**O que dificulta:** entender que o fusível deve fundir **perto** do limite, nem muito antes (frâncio) nem depois (zinco, prata, silício).\n\n**Observação para o professor:** o modelo do texto é simplificado e conta a temperatura a partir de 0 °C. Se o aluno somar uma temperatura ambiente de 25 °C, o estanho fundiria por volta de (232 − 25) × 4 ≈ 828 A; a escolha continua sendo o estanho, mas vale comentar que fusíveis reais são calibrados por ensaio, não por essa regra.\n\n**Dados do INEP:** habilidade H18; dificuldade classificada como muito difícil (dificílima).",
        "Mostre um fusível de vidro queimado e um inteiro. Discuta por que o fio é fino e feito de liga de baixo ponto de fusão, e compare fusível com disjuntor (que desarma e pode ser religado).",
        "Ligas de estanho também são usadas em solda eletrônica justamente pelo ponto de fusão baixo. Fusíveis e disjuntores são exigidos pelas normas de instalação elétrica para evitar incêndios por sobrecarga.",
        recp("fusivel", "breno98"),
        (ASS.format(n=98), "https://salinhadobreno.com.br/questoes-enem-fisica/2024-ppl/questao-98-fusivel-temperatura-fusao/")),
    "99": mc(
        "No maracujá, a **mamangava** (abelha grande) é a melhor polinizadora. A **abelha europeia** (*Apis mellifera*), pequena, **coleta o pólen** da flor, mas não alcança o estigma e por isso não poliniza.\n\nA pergunta: qual é a relação ecológica **entre os dois insetos**?",
        "As duas abelhas usam o **mesmo recurso**: o pólen da flor do maracujá. Quando uma espécie consome um recurso que a outra também precisa, as duas saem prejudicadas: é **competição** (aqui, interespecífica). Para o produtor, a europeia ainda atrapalha, porque retira pólen sem fazer a polinização. Resposta **C**.",
        {"A": "Predação é um animal matar e comer outro. Nenhuma abelha come a outra.",
         "B": "Mutualismo existe entre a **mamangava e o maracujá** (ela ganha alimento, a planta é polinizada). A pergunta é sobre a relação **entre os dois insetos**.",
         "D": "Inquilinismo é uma espécie usar outra como abrigo, sem prejudicá-la. Não é o caso.",
         "E": "Comensalismo é aproveitar restos de alimento de outra espécie sem prejudicá-la. Aqui as duas disputam o mesmo pólen."},
        "Leia **entre quem** é a relação pedida. O texto fala de abelha-planta e de abelha-abelha; a pergunta é só sobre abelha-abelha.",
        [rec("competicao", "correta"), rec("mutualismo", "B"), rec("ass99", "analise", "Plataforma Assaad")],
        [cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Competição interespecífica por pólen entre abelhas")],
        "**Objetivo:** identificar a relação ecológica entre duas espécies que usam o mesmo recurso.\n\n**O que facilita:** as alternativas são conceitos clássicos de relações ecológicas.\n\n**O que dificulta:** o texto fala muito de polinização, e mutualismo (B) atrai quem não percebe que a pergunta é sobre os dois insetos, não sobre inseto e planta.\n\n**Dados do INEP:** habilidade H14; dificuldade classificada como difícil.",
        "Desenhe um triângulo com mamangava, abelha europeia e maracujá nos vértices. Em cada lado, os alunos escrevem a relação (mutualismo, competição, e a europeia como \"ladra de pólen\" em relação à planta).",
        "Produtores de maracujá muitas vezes precisam polinizar as flores à mão quando faltam mamangavas, o que encarece a produção. Preservar os locais de ninho dessas abelhas (madeira morta) ajuda a lavoura.",
        recp("competicao", "polinizador", "mutualismo"),
        (ASS.format(n=99),)),
    "100": mc(
        "LEDs brancos de iluminação pública emitem bastante **luz azul**, que atrapalha a observação do céu e afeta animais (\"poluição azul\"). Pesquisadores cobriram a lâmpada com um material. Os gráficos mostram o espectro:\n- (A) LED comum: um pico forte no **azul** (≈ 450 nm) e uma banda larga do verde ao vermelho;\n- (B) LED coberto: **nenhuma emissão no azul** e um pico forte no **amarelo-laranja** (≈ 610 nm). O texto diz que a intensidade total foi mantida.\n\nA pergunta: o que o material faz?",
        "O azul **desapareceu** e surgiu um pico novo e intenso no **amarelo-alaranjado**, com a mesma intensidade total. O material **absorve** a energia da luz azul e **reemite** luz de comprimento de onda maior (menos energética), amarelo-alaranjada. É o mesmo princípio da fluorescência. Resposta **C**.",
        {"A": "Se o material só refletisse o azul, essa luz voltaria para dentro e a intensidade transmitida cairia. Além disso, a reflexão não criaria um pico novo no laranja.",
         "B": "Difração desvia a luz ao passar por fendas ou bordas, mas não troca a cor (o comprimento de onda) da luz.",
         "D": "Emitir ultravioleta não explicaria o pico novo no laranja que aparece no gráfico B. E, na fluorescência comum, a luz reemitida tem energia **menor** que a absorvida; o UV seria mais energético que o azul.",
         "E": "Polarização muda a direção de vibração da onda, não o seu comprimento de onda. O espectro B mostra cores diferentes, não a mesma luz polarizada."},
        "Compare os dois espectros: o que **sumiu** e o que **apareceu**. Sumiu uma cor e surgiu outra? O material absorve uma e emite outra.",
        [rec("fluorescencia", "correta"), rec("poluicao_luminosa", "dica"), rec("breno100", "A", "Salinha do Breno"), rec("ass100", "analise", "Plataforma Assaad")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Absorção e reemissão de luz: conversão do azul em amarelo-alaranjado"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e comprimento de onda", "Leitura de espectro de emissão por comprimento de onda")],
        "**Objetivo:** interpretar espectros de emissão e identificar o fenômeno que troca a cor da luz.\n\n**O que facilita:** os gráficos têm as faixas de cor marcadas; a mudança é visível.\n\n**O que dificulta:** os nomes de fenômenos ópticos (reflexão, difração, polarização) que os alunos associam vagamente a \"filtrar luz\".\n\n**Dados do INEP:** habilidade H10; dificuldade muito fácil (facílima).\n\n**Observação:** no banco, o texto da alternativa E aparece seguido do fim da referência bibliográfica (\"J. Exp. Zool., n. 329, 2018 (adaptado)\"), que pertence ao texto-base, não à alternativa.",
        "Use uma lanterna de luz UV e objetos fluorescentes (marca-texto, água tônica): eles absorvem a radiação e emitem luz visível. Compare com o que o material da questão faz com o azul.",
        "Várias cidades vêm trocando a iluminação pública por LEDs. A escolha da cor (\"temperatura de cor\") do LED tem sido discutida por astrônomos e biólogos por causa do impacto da luz azul sobre animais noturnos e sobre o sono humano.",
        recp("fluorescencia", "poluicao_luminosa", "breno100"),
        (ASS.format(n=100), "https://salinhadobreno.com.br/questoes-enem-fisica/2024-ppl/questao-100-poluicao-azul-led/")),
}

salvar(PROVA, F)

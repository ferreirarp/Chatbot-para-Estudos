#!/usr/bin/env python3
"""ENEM 2020, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão
ASS = {
    101: "https://plataformaassaad.com.br/questao-101-caderno-azul-do-enem-2020-ppl-dia-2/",
    102: "https://plataformaassaad.com.br/?p=21748",
    103: "https://plataformaassaad.com.br/?p=21747",
    104: "https://plataformaassaad.com.br/questao-104-caderno-azul-do-enem-2020-ppl-dia-2/",
    105: "https://plataformaassaad.com.br/?p=21745",
    106: "https://plataformaassaad.com.br/?p=21744",
    107: "https://plataformaassaad.com.br/?p=21757",
    108: "https://plataformaassaad.com.br/questao-108-caderno-azul-do-enem-2020-ppl-dia-2/",
    109: "https://plataformaassaad.com.br/?p=21755",
    110: "https://plataformaassaad.com.br/questao-110-caderno-azul-do-enem-2020-ppl-dia-2/",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2020 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

AG = {
    102: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-2/11-enem-2020-ppl-algumas-especies-de-bacterias-do-genero-pseudomonas-desenvolvem-se-em-ambientes-contaminados-com.php",
    105: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/dinamica/01-enem-ppl-2020-um-caminhao-de-massa-5-toneladas-carregado-com-carga-de-3-toneladas-tem-eixos-articulados-que.php",
    106: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-2/12-enem-2020-ppl-as-leis-brasileiras-de-regulamentacao-das-atividades-pesqueiras-destacam-a-importancia-da.php",
    107: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-1/10-enem-ppl-2020-o-protocolo-de-montreal-e-um-tratado-internacional-que-diz-respeito-a-defesa-do.php",
    109: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/programas-de-saude-1/09-enem-2020-ppl-devido-a-sua-ampla-incidencia-e-aos-seus-efeitos-debilitantes-a-malaria-e-a-doenca-que-mais.php",
}
for n, u in AG.items():
    novo(f"ag{n}", f"ENEM PPL 2020, questão {n} (caderno azul): resolução (Projeto Agatha)", u, "comentario")
novo("ag_biorrem", "Poluição, biorremediação e fitorremediação: questões do ENEM (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/biologia/ecologia/poluicao-biorremediacao-e-fitorremediacao.php", "apostila")
novo("desc_forcas", "Forças intermoleculares para prever solubilidade (Blog Descomplica)", "https://descomplica.com.br/blog/forcas-intermoleculares-prever-solubilidade-enem-2/", "artigo")
novo("desc_cfc", "Camada de ozônio: identifique os CFCs (Blog Descomplica)", "https://descomplica.com.br/blog/camada-de-ozonio-identifique-cfcs-enem-2/", "artigo")
novo("tm_ozonio", "Exercícios sobre camada de ozônio (Toda Matéria)", "https://www.todamateria.com.br/exercicios-sobre-camada-de-ozonio-com-respostas-comentadas/", "artigo")
novo("ms_malaria2020", "Boletim epidemiológico especial: malária 2020 (Ministério da Saúde)", "https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/m/malaria/situacao-epidemiologica-da-malaria/boletins-epidemiologicos-de-malaria/boletim-especial-malaria-2020", "dados")
novo("pe_plancton", "Plâncton (Prepara Enem)", "https://www.preparaenem.com/amp/biologia/plancton.htm", "artigo")
novo("ag_cadeias", "Cadeias e teias alimentares: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/ecologia/cadeias-teias-alimentares.php", "apostila")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG) if n in d) + extra


F = {
    "101": mc(
        "Pilhas descartadas no lixo podem liberar **metais pesados** no solo. O metal fica retido por três processos: (1) reação com moléculas orgânicas com O ou N; (2) adsorção em argilas e minerais; (3) reação com grupos **hidroxila (OH⁻), sulfeto (S²⁻) ou metil (CH₃)**, formando **precipitado insolúvel**.\n\nA pergunta: que par de compostos pode se formar no solo?",
        "Procure **metal pesado** ligado a **OH⁻, S²⁻ ou CH₃**, formando composto **insolúvel**:\n\n- **CdS**: cádmio (metal pesado) + sulfeto; o CdS é muito pouco solúvel.\n- **Zn(OH)₂**: zinco (presente nas pilhas) + hidroxila; hidróxido insolúvel.\n\nOs dois cumprem a regra. Resposta **A**.",
        {"B": "Pb(OH)₂ serve, mas Na₂S tem **sódio**, que não é metal pesado, e é um sal solúvel.",
         "C": "Ni(OH)₂ serve, mas Cr(C₂H₅)₂ tem grupo **etil**, não metil, que é o grupo citado no texto.",
         "D": "Sulfato e acetato não estão entre os grupos citados, e CdSO₄ e acetato de chumbo são solúveis em água.",
         "E": "Hg(CH₃)₂ (dimetilmercúrio) até se encaixa no grupo metil, mas o **cálcio** não é metal pesado e o acetato de cálcio é solúvel."},
        "Os dois compostos precisam ter **metal pesado** e um dos três grupos: **OH, S ou CH₃**.",
        [rec("ass101", "correta", "Plataforma Assaad")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Retenção de metais pesados de pilhas no solo"),
         cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Sulfetos e hidróxidos de metais pesados insolúveis")],
        "**Objetivo:** aplicar uma regra dada no texto para identificar compostos formados no solo.\n\n**O que facilita:** o texto dá exatamente os três grupos.\n\n**O que dificulta:** cada distrator tem um composto certo e outro errado; é preciso checar **os dois** de cada par e saber o que é metal pesado (Na e Ca não são).\n\n**Dados do INEP:** H10 (analisar perturbações ambientais, identificando fontes, transporte e destino dos poluentes); difícil (nota 722).",
        "Faça uma \"caça ao par\": a turma marca em cada alternativa o metal (pesado ou não) e o ânion/grupo (permitido ou não). Só uma linha fica toda verde.",
        "A Política Nacional de Resíduos Sólidos obriga fabricantes e comerciantes a recolher pilhas e baterias usadas (logística reversa), justamente para evitar a contaminação descrita.",
        recp("ass101"),
        fontes(101)),
    "102": mc(
        "Bactérias do gênero *Pseudomonas* crescem em ambientes contaminados com **hidrocarbonetos**, usando-os como fonte de energia, e transformam o **octano** em moléculas menos tóxicas.\n\nA pergunta: elas poderiam recuperar áreas contaminadas com o quê?",
        "O octano é um **hidrocarboneto** (C₈H₁₈), componente da gasolina. O **petróleo** é justamente uma mistura de hidrocarbonetos. Bactérias que degradam hidrocarbonetos servem para limpar áreas com **derramamento de petróleo** e derivados. Essa técnica se chama **biorremediação**. Resposta **A**.",
        {"B": "Pesticidas são compostos variados (muitos com cloro, fósforo, nitrogênio); o texto só garante que as bactérias degradam hidrocarbonetos.",
         "C": "Lixo nuclear é perigoso pela radiação do núcleo atômico; nenhum microrganismo elimina a radioatividade.",
         "D": "Gases tóxicos estão na atmosfera; o texto trata de ambientes contaminados com hidrocarbonetos.",
         "E": "Metais pesados são elementos químicos: não podem ser \"decompostos\" em moléculas menos tóxicas como o octano."},
        "O **octano** é um hidrocarboneto. Qual das alternativas é uma mistura de hidrocarbonetos?",
        [rec("ass102", "correta", "Plataforma Assaad"), rec("ag102", "B", "Projeto Agatha"), rec("ag_biorrem", "dica", "Projeto Agatha")],
        [cl(BIO, "Ecologia e ciências ambientais", "Tecnologias ambientais", "Biorremediação de petróleo por bactérias Pseudomonas"),
         cl(QUI, "Energias Químicas no Cotidiano", "Petróleo, gás natural e carvão", "Petróleo como mistura de hidrocarbonetos")],
        "**Objetivo:** associar biorremediação de hidrocarbonetos à recuperação de áreas com petróleo.\n\n**O que facilita:** saber que o octano está na gasolina, derivada do petróleo.\n\n**O que dificulta:** pouca coisa; metais pesados (E) atraem quem pensa em \"contaminação\" em geral.\n\n**Dados do INEP:** H29 (interpretar experimentos ou técnicas que utilizam seres vivos); fácil (nota 590).",
        "Mostre imagens do derramamento de petróleo no litoral do Nordeste (2019) e discuta quais técnicas de limpeza existem (mecânica, química e biológica).",
        "Após o derramamento de óleo de 2019 no litoral brasileiro, pesquisadores testaram microrganismos degradadores de hidrocarbonetos para acelerar a recuperação de praias e manguezais.",
        recp("ass102", "ag102", "ag_biorrem"),
        fontes(102)),
    "103": mc(
        "\"Semelhante dissolve semelhante\": o açúcar se dissolve bem na água, o óleo não. A figura mostra a água (H–O–H) e a molécula de **açúcar (sacarose)**, cheia de grupos **–OH**.\n\nA pergunta: a dissolução do açúcar na água ocorre principalmente pela formação de quê?",
        "A sacarose é uma substância **molecular** (não forma íons na água) e tem **vários grupos –OH**. A água também tem O–H. Entre um H ligado a O e o par de elétrons de outro O formam-se **ligações (pontes) de hidrogênio**. São essas interações entre os –OH do açúcar e as moléculas de água que permitem a dissolução. Resposta **D**.",
        {"A": "Ligação iônica existe entre íons; o açúcar é molecular e não se dissocia em íons na água.",
         "B": "Ligações covalentes são as que unem os átomos **dentro** da molécula; dissolver não cria ligações covalentes novas entre açúcar e água.",
         "C": "Íon-dipolo ocorre quando um **sal** (como NaCl) se dissolve; o açúcar não forma íons.",
         "E": "Interações hidrofóbicas são entre partes apolares; o açúcar é polar e \"gosta\" de água (é hidrofílico)."},
        "Conte os **–OH** da molécula de açúcar. Que interação o H ligado a O faz com a água?",
        [rec("ass103", "correta", "Plataforma Assaad"), rec("desc_forcas", "dica", "Descomplica")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Ligações de hidrogênio entre sacarose e água"),
         cl(QUI, "Água", "Solubilidade", "Semelhante dissolve semelhante: soluto polar em solvente polar")],
        "**Objetivo:** identificar a interação intermolecular responsável pela dissolução de um soluto polar molecular.\n\n**O que facilita:** os vários –OH na estrutura.\n\n**O que dificulta:** quem associa \"dissolver\" sempre a íons marca A ou C.\n\n**Dados do INEP:** H24 (utilizar códigos e nomenclatura da química para caracterizar materiais, substâncias ou transformações químicas); fácil (nota 591).",
        "Compare na prática: sal e açúcar dissolvem em água, mas só a água com sal conduz eletricidade (teste com LED e pilhas). Isso mostra que o açúcar não forma íons.",
        "A alta solubilidade da sacarose permite xaropes muito concentrados, usados na indústria de alimentos e na conservação de frutas em calda.",
        recp("ass103", "desc_forcas"),
        fontes(103)),
    "104": mc(
        "Uma lagarta comendo milho induz a planta a produzir **óleos voláteis**, cujas estruturas são mostradas: três moléculas formadas **só por carbono e hidrogênio** (hidrocarbonetos, do tipo terpeno), com ligações duplas e cadeias carbônicas.\n\nA pergunta: a volatilidade desses óleos decorre do quê?",
        "**Volátil** = evapora com facilidade = moléculas **se soltam umas das outras** com pouca energia.\n\nAs três moléculas são **hidrocarbonetos**, praticamente **apolares**. Entre elas só atuam **forças de dispersão de London** (dipolo induzido), as mais fracas das interações intermoleculares. Com atração fraca entre as moléculas, elas passam facilmente para o estado gasoso. Resposta **E**.",
        {"A": "O caráter covalente se refere às ligações **dentro** da molécula; evaporar não quebra essas ligações, só afasta as moléculas.",
         "B": "Hidrocarbonetos são apolares e **imiscíveis** em água; e miscibilidade em água não explica volatilidade.",
         "C": "Volatilidade é propriedade física (mudança de estado), não química; as moléculas não se decompõem ao evaporar.",
         "D": "Superfície de contato influencia a velocidade de reações e de evaporação de uma amostra, mas não é propriedade das moléculas que explique por que esses óleos são voláteis."},
        "Evaporar é separar **molécula de molécula**. O que segura uma molécula na outra?",
        [rec("ass104", "correta", "Plataforma Assaad"), rec("desc_forcas", "dica", "Descomplica")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Volatilidade de terpenos apolares (dispersão de London)"),
         cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de Hidrocarbonetos", "Hidrocarbonetos como óleos voláteis de plantas")],
        "**Objetivo:** relacionar volatilidade com a intensidade das interações intermoleculares.\n\n**O que facilita:** as estruturas só têm C e H.\n\n**O que dificulta:** confundir ligação covalente (intramolecular) com interação intermolecular (A).\n\n**Dados do INEP:** H18 (relacionar propriedades físicas, químicas ou biológicas de produtos, sistemas ou procedimentos tecnológicos às finalidades a que se destinam); mediana (nota 661).",
        "Abra um frasco de óleo essencial (eucalipto, laranja) e um de óleo de cozinha: o cheiro do primeiro se espalha logo. Discuta o tamanho e a polaridade das moléculas de cada um.",
        "Plantas atacadas liberam compostos voláteis que atraem vespas predadoras das lagartas; essa \"comunicação química\" é estudada para o controle biológico de pragas.",
        recp("ass104", "desc_forcas"),
        fontes(104)),
    "105": mc(
        "Um caminhão de **5 t** leva **3 t** de carga e pode usar de 4 a 12 pneus (em pares). A pressão de cada pneu no solo não pode passar do **dobro da pressão atmosférica** (2 × 10⁵ Pa). Cada pneu toca o asfalto numa área de **20 cm × 30 cm**. g = 10 m/s².\n\nA pergunta: qual o **menor** número de pneus?",
        "**1. Peso total:** (5 + 3) t = 8 000 kg → P = 8 000 × 10 = **80 000 N**.\n\n**2. Área de um pneu:** 0,20 m × 0,30 m = **0,06 m²**.\n\n**3. Força máxima por pneu:** F = p·A = 2 × 10⁵ × 0,06 = **12 000 N**.\n\n**4. Número de pneus:** 80 000 ÷ 12 000 ≈ **6,67** → precisa de pelo menos 7; como os pneus vão aos **pares**, o mínimo é **8**. (Com 8 pneus: 80 000 ÷ (8 × 0,06) ≈ 1,67 × 10⁵ Pa, abaixo do limite.) Resposta **C**.",
        {"A": "Com 4 pneus a pressão seria 80 000 ÷ 0,24 ≈ 3,3 × 10⁵ Pa, acima do limite. O valor 4 aparece se se usar só a massa da carga (3 t → 2,5 pneus, arredondado para o mínimo do caminhão), conta conferida.",
         "B": "6 sai de arredondar 6,67 **para baixo**, ou de usar só a massa do caminhão (5 t → 4,17, próximo par 6). Com 6 pneus a pressão seria ≈ 2,2 × 10⁵ Pa, acima do limite.",
         "D": "10 aparece se se usar só a massa do caminhão (5 t) e o limite de **uma** atmosfera: 50 000 ÷ 6 000 ≈ 8,3 → próximo par 10 (conferido).",
         "E": "12 aparece se se usar o limite de **uma** atmosfera com a massa total: 80 000 ÷ 6 000 ≈ 13,3, que passaria do máximo de 12 pneus (conferido)."},
        "Calcule a **força máxima** que um pneu aguenta (p × A) e divida o peso total por ela. Depois, arredonde **para cima**, em pares.",
        [rec("ass105", "correta", "Plataforma Assaad"), rec("ag105", "analise", "Projeto Agatha")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Princípios de Pascal, Arquimedes e Stevin: condições de flutuação, relação entre diferença de nível e pressão hidrostática", "Pressão = força/área nos pneus de um caminhão"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força de atrito, força peso, força normal de contato e tração", "Peso total distribuído entre os pneus")],
        "**Objetivo:** usar p = F/A para dimensionar o número de apoios.\n\n**O que facilita:** números redondos.\n\n**O que dificulta:** somar caminhão + carga, converter cm² para m² e arredondar **para cima** respeitando os pares. Conferi em Python os valores dos distratores (2,5; 4,17; 8,3; 13,3 pneus) para as combinações de erro descritas.\n\n**Dados do INEP:** H2 (associar a solução de problemas de comunicação, transporte, saúde ou outro com o correspondente desenvolvimento científico e tecnológico); difícil (nota 722).",
        "Peça que a turma calcule a pressão de um tênis no chão (peso ÷ área da sola) e compare com a de um salto agulha.",
        "Rodovias brasileiras têm limites de peso por eixo justamente para que a pressão no pavimento não o destrua; balanças nas estradas fiscalizam isso.",
        recp("ass105", "ag105"),
        fontes(105)),
    "106": mc(
        "As leis brasileiras de pesca destacam a importância de preservar os **vegetais hidróbios do fitoplâncton** (algas microscópicas que vivem na água).\n\nA pergunta: por que esses organismos devem ser preservados?",
        "O fitoplâncton faz **fotossíntese**: transforma luz, CO₂ e nutrientes em matéria orgânica. Ele é o **produtor** dos ambientes aquáticos, alimento do zooplâncton, que alimenta pequenos peixes, que alimentam peixes maiores. Sem fitoplâncton, a cadeia alimentar aquática (e a pesca) entra em colapso. Resposta **E**.",
        {"A": "O fitoplâncton **produz** O₂ pela fotossíntese dentro da água; não \"transfere\" O₂ do ar para a água.",
         "B": "A estabilidade da temperatura da água se deve ao alto calor específico da água, não ao fitoplâncton.",
         "C": "Muitas algas tóxicas **fazem parte** do fitoplâncton; competir com elas não é o papel ecológico central.",
         "D": "Quem decompõe matéria orgânica são bactérias e fungos (decompositores), não produtores."},
        "Fitoplâncton faz fotossíntese. Então ele ocupa qual posição na cadeia alimentar?",
        [rec("ass106", "correta", "Plataforma Assaad"), rec("ag106", "analise", "Projeto Agatha"), rec("pe_plancton", "dica", "Prepara Enem")],
        [cl(BIO, "Ecologia e ciências ambientais", "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Fitoplâncton como produtor na base da cadeia aquática"),
         cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Preservação do fitoplâncton e atividade pesqueira")],
        "**Objetivo:** reconhecer o papel do fitoplâncton como produtor.\n\n**O que facilita:** a ideia de que algas fazem fotossíntese.\n\n**O que dificulta:** a alternativa A mistura um fato real (o fitoplâncton oxigena a água) com um mecanismo errado.\n\n**Dados do INEP:** H4 (avaliar propostas de intervenção no ambiente); mediana (nota 628).",
        "Monte com a turma uma teia alimentar marinha começando pelo fitoplâncton e retire-o: o que acontece com cada nível?",
        "Aquecimento e acidificação dos oceanos afetam o fitoplâncton, com consequências para a pesca e para o oxigênio produzido no planeta.",
        recp("ass106", "ag106", "plancton", "ag_cadeias"),
        fontes(106)),
    "107": mc(
        "O **Protocolo de Montreal** recomenda reduzir o uso de **CFCs** (clorofluorcarbonetos), usados como propelentes em aerossóis e em aparelhos de refrigeração.\n\nA pergunta: o que essa recomendação visa?",
        "Os CFCs sobem até a **estratosfera**, onde a radiação ultravioleta os quebra e libera **átomos de cloro**. Cada átomo de cloro destrói milhares de moléculas de **ozônio (O₃)** num ciclo em cadeia. A camada de ozônio filtra a radiação UV que causa câncer de pele e catarata. O Protocolo de Montreal (1987) foi feito para **preservar a camada de ozônio**. Resposta **C**.",
        {"A": "Chuva ácida vem de óxidos de enxofre e de nitrogênio (queima de combustíveis), não dos CFCs.",
         "B": "Inversão térmica é um fenômeno meteorológico local, ligado à poluição urbana, não aos CFCs.",
         "D": "Os CFCs também são gases de efeito estufa, mas o foco do Protocolo de Montreal é a camada de ozônio; o aquecimento global é tema do Acordo de Paris e do Protocolo de Kyoto.",
         "E": "Ilhas de calor resultam da urbanização (asfalto, concreto, pouca vegetação)."},
        "Protocolo de **Montreal** ↔ **ozônio**; Kyoto e Paris ↔ aquecimento global.",
        [rec("ass107", "correta", "Plataforma Assaad"), rec("ag107", "D", "Projeto Agatha"), rec("cfc", "analise"), rec("desc_cfc", "dica", "Descomplica")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica", "CFCs e destruição da camada de ozônio"),
         cl(BIO, "Ecologia e ciências ambientais", "Noções de legislação ambiental: água, florestas, unidades de conservação; biodiversidade", "Protocolo de Montreal")],
        "**Objetivo:** associar os CFCs e o Protocolo de Montreal à camada de ozônio.\n\n**O que facilita:** é um tema clássico.\n\n**O que dificulta:** confundir camada de ozônio com efeito estufa (D).\n\n**Dados do INEP:** H9 (compreender a importância dos ciclos biogeoquímicos ou do fluxo de energia para a vida, ou da ação de agentes ou fenômenos que podem causar alterações nesses processos); fácil (nota 516).",
        "Monte um quadro comparando os problemas atmosféricos (camada de ozônio, efeito estufa, chuva ácida, inversão térmica, ilha de calor): causa, gás principal e acordo internacional.",
        "Segundo avaliações científicas da ONU, a camada de ozônio está se recuperando graças ao Protocolo de Montreal, considerado o acordo ambiental mais bem-sucedido.",
        recp("ass107", "cfc", "desc_cfc", "tm_ozonio"),
        fontes(107)),
    "108": mc(
        "Um esgoto com **0,085 mg/L** de tripolifosfato (P₃O₁₀⁵⁻, 253 g/mol) chega a um lago de **8 000 m³** à taxa de **16 m³ por dia**. Cada tripolifosfato vira **3 fosfatos** (PO₄³⁻, 95 g/mol):\nP₃O₁₀⁵⁻ + 2 H₂O → 3 PO₄³⁻ + 4 H⁺\nO limite para água de consumo é **0,030 mg/L** de fosfato.\n\nA pergunta: em quantos dias, aproximadamente, o lago chega a esse limite?",
        "**1. Tripolifosfato que entra por dia:** 16 m³ = 16 000 L → 16 000 × 0,085 = **1 360 mg/dia**.\n\n**2. Em mol:** 1 360 ÷ 253 ≈ 5,38 mmol de P₃O₁₀⁵⁻ → ×3 = 16,1 mmol de PO₄³⁻.\n\n**3. Em massa de fosfato:** 16,1 × 95 ≈ **1 532 mg de fosfato por dia**.\n\n**4. Fosfato que o lago comporta:** 8 000 m³ = 8 000 000 L × 0,030 = **240 000 mg**.\n\n**5. Dias:** 240 000 ÷ 1 532 ≈ **157 dias** (desprezando o aumento de volume do lago). O valor mais próximo é **158**. Resposta **A**.",
        {"B": "177 dias sai de usar a massa de **tripolifosfato** como se fosse de fosfato: 240 000 ÷ 1 360 ≈ 176,5 (conta conferida). Falta a conversão pela equação (×3 e pelas massas molares).",
         "C": "Não encontrei um erro comum que dê 444; esquecer o fator 3 da equação daria ≈ 470 dias. Em 444 dias o lago teria ≈ 0,085 mg/L de fosfato, quase o triplo do limite.",
         "D": "Não reproduzi a origem de 1 258. Em 1 258 dias a concentração de fosfato chegaria a ≈ 0,24 mg/L, cerca de 8 vezes o limite: valor muito acima do pedido.",
         "E": "Não reproduzi a origem de 1 596. Em 1 596 dias o lago teria ≈ 0,31 mg/L de fosfato, mais de 10 vezes o limite."},
        "Siga a ordem: **mg de tripolifosfato por dia → mol → ×3 → mg de fosfato por dia**, e compare com o total que o lago comporta.",
        [rec("ass108", "correta", "Plataforma Assaad"), rec("eutrofizacao", "analise")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Conversão de tripolifosfato em fosfato (proporção 1:3)"),
         cl(QUI, "Água", "Concentração das soluções", "Concentração em mg/L e acúmulo de fosfato num lago")],
        "**Objetivo:** combinar estequiometria, concentração e taxa diária.\n\n**O que facilita:** os dados estão todos no enunciado.\n\n**O que dificulta:** muitas etapas e conversões (m³ → L, massa → mol → massa). Conferi em Python: o cálculo dá 156,7 dias (A, \"mais próximo\"); 177 é o erro de não converter; 444, 1 258 e 1 596 não saem de nenhum erro que eu tenha reproduzido. Foi a questão mais difícil do bloco.\n\n**Dados do INEP:** H25 (caracterizar materiais ou substâncias, identificando etapas, rendimentos ou implicações biológicas, sociais, econômicas ou ambientais de sua obtenção ou produção); dificílima (nota 802).",
        "Resolva por análise dimensional no quadro, carregando as unidades em cada passo; peça que a turma identifique em que passo erraria se pulasse a equação química.",
        "Detergentes com fosfato contribuem para a eutrofização de rios e lagos; o CONAMA limitou o teor de fósforo em detergentes em pó no Brasil.",
        recp("ass108", "eutrofizacao"),
        fontes(108)),
    "109": mc(
        "A **malária** é a doença que mais contribui para o sofrimento da população da Região Amazônica; além de prejudicar a saúde, reduz a capacidade produtiva e o desenvolvimento socioeconômico.\n\nA pergunta: por que a doença é um sério problema socioeconômico?",
        "A malária é causada por protozoários do gênero *Plasmodium*, transmitidos pela picada da fêmea do mosquito *Anopheles*. Os parasitas destroem hemácias em ciclos, causando **febres intermitentes** (que vão e voltam), calafrios, **fadiga** e dor de cabeça. Isso **afasta o doente do trabalho e dos estudos** por dias, e as reinfecções são comuns. Resposta **C**.",
        {"A": "Crises epilépticas não são o quadro típico da malária; a forma grave cerebral existe, mas não é a causa do impacto socioeconômico descrito.",
         "B": "Diarreia aguda é típica de doenças de veiculação hídrica, como cólera, não da malária.",
         "D": "A malária não causa imunossupressão que obrigue a usar máscara e luvas.",
         "E": "A malária é causada por **protozoário**, não por vírus, e não passa de pessoa para pessoa: depende do mosquito. Isolamento não é a medida."},
        "Lembre o sintoma clássico da malária: febre que **vai e volta** em ciclos.",
        [rec("ass109", "correta", "Plataforma Assaad"), rec("ag109", "E", "Projeto Agatha"), rec("ms_malaria2020", "analise", "Ministério da Saúde")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Malária: febres intermitentes e impacto socioeconômico na Amazônia")],
        "**Objetivo:** relacionar os sintomas da malária ao impacto social.\n\n**O que facilita:** a febre intermitente é o sintoma mais conhecido.\n\n**O que dificulta:** E pode atrair quem acha que toda doença infecciosa é viral e contagiosa.\n\n**Dados do INEP:** H30 (avaliar propostas para a preservação da saúde individual ou coletiva); facílima (nota 443).",
        "Compare malária, dengue e febre amarela num quadro: agente, vetor, sintomas e prevenção.",
        "Segundo o Ministério da Saúde, quase todos os casos de malária no Brasil ocorrem na Amazônia Legal; garimpos ilegais em terras indígenas aumentaram os casos nos últimos anos.",
        recp("ass109", "ag109", "ms_malaria2020"),
        fontes(109, "https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/m/malaria/situacao-epidemiologica-da-malaria/boletins-epidemiologicos-de-malaria/boletim-especial-malaria-2020")),
    "110": mc(
        "Nitrogênio líquido é obtido pela **expansão adiabática** do gás N₂ (num recipiente com êmbolo), que resfria o gás até −196 °C. O gráfico P × V mostra que a curva adiabática cai mais que a isoterma. A 1ª lei da termodinâmica: **ΔU = Q − W**.\n\nA pergunta: por que a expansão adiabática resfria o N₂?",
        "**Adiabático** = **sem troca de calor** com o ambiente (Q = 0). Pela 1ª lei: ΔU = 0 − W = **−W**.\n\nNa expansão o gás empurra o êmbolo e **realiza trabalho** (W > 0). Esse trabalho sai da **energia interna** do próprio gás, que diminui. Energia interna menor = **temperatura menor**. Ou seja, o trabalho está associado diretamente à variação da energia interna, sem troca de calor. Resposta **E**.",
        {"A": "Num processo adiabático **não há entrada de calor** (Q = 0); além disso, entrada de calor aqueceria o gás.",
         "B": "Também não há saída de calor: Q = 0. O resfriamento vem do trabalho, não de perda de calor.",
         "C": "Energia interna nula (ΔU = 0) é o caso **isotérmico**, em que a temperatura não muda; na adiabática ΔU < 0.",
         "D": "Além de ΔU não ser nula, \"frio\" não é uma forma de energia que entra; o que existe é calor, que vai do quente para o frio."},
        "Adiabático: **Q = 0**. Então ΔU = −W. Se o gás faz trabalho, o que acontece com sua energia interna?",
        [rec("ass110", "correta", "Plataforma Assaad")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Leis da Termodinâmica", "Expansão adiabática: ΔU = −W e resfriamento do gás"),
         cl(FIS, "O calor e os fenômenos térmicos", "Comportamento de Gases ideais", "Curvas isoterma e adiabática no diagrama P × V")],
        "**Objetivo:** aplicar a 1ª lei a uma expansão adiabática.\n\n**O que facilita:** a fórmula vem explicada no texto.\n\n**O que dificulta:** muitos alunos acham que \"resfriar\" exige perda de calor (B) ou confundem adiabático com isotérmico (C).\n\n**Dados do INEP:** H2 (associar a solução de problemas com o desenvolvimento científico e tecnológico); difícil (nota 710).",
        "Mostre o spray de ar comprimido (ou desodorante aerossol) que esfria a lata ao ser usado: o gás se expande rapidamente, quase sem trocar calor.",
        "O mesmo princípio (expansão de gases) é usado em geladeiras, aparelhos de ar-condicionado e na liquefação de gases industriais.",
        recp("ass110"),
        fontes(110)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 121 a 130."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/2dia/enem2023_2dia.pdf"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/segundo-dia/{s}/"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2023-dia-2/"

novo("obj23", "Resolução comentada do 2º dia do ENEM 2023 (Curso Objetivo, PDF; numeração de outro caderno)", OBJ, "comentario")
SLUG = {
    121: "o-cation-que-resultara-em-uma-interacao-de-maior-carater-ionico-com-o-anion-carboxilato-sera-aquele",
    122: "no-processo-de-concentracao-produto-e-utilizada-energia-proveniente",
    123: "o-principio-ativo-que-apresenta-o-mesmo-tipo-de-isomeria-espacial-que-o-ibuprofeno-e-oa",
    124: "comparado-ao-caminhao-quantos-minutos-menos-o-carro-leva-para-percorrer-toda-rodovia",
    125: "sindrome-de-e-uma-alteracao-genetica-associada-trissomia-cromossomo-21-ou-seja",
    126: "para-que-uma-molecula-de-origem-um-medicamento-de-administracao-oral-alem-de-apresentar-atividade",
    127: "producao-de-atp-depende-gradiente-de-protons-gerado-pela-cadeia-respiratoria-nessas-reacoes",
    128: "essa-interferencia-podera-ocorrer-somente-se-ondas-emitidas-pelo-celular-e-recebidas-pelo-radi",
    129: "em-qual-dos-fluidos-o-pesquisador-provavelmente-encontrou-maior-concentracao-dessa-substancia",
    130: "quais-duas-vantagens-esse-copo-apresenta-em-comparacao-ao-copo-descartavel",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} comentada (Descomplica)", DESC.format(s=s), "comentario")
    novo(f"ass{n}", f"Questão {n} do ENEM 2023: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("blog122", "Questão resolvida envolvendo transferência de calor, ENEM (Blog do Vestibular)", "https://www.blogdovestibular.com/questoes/questao-resolvida-envolvendo-transferencia-de-calor-do-enem.html", "comentario")
novo("blog128", "Questão resolvida sobre ondas de celular e de rádio, ENEM (Blog do Vestibular)", "https://www.blogdovestibular.com/enem/questao-resolvida-sobre-ondas-de-celular-e-de-radio-do-enem.html", "comentario")
# leitura de apoio
novo("eletroneg", "Eletronegatividade", "https://pt.wikipedia.org/wiki/Eletronegatividade", "wikipedia")
novo("lig_ionica", "Ligação iônica", "https://pt.wikipedia.org/wiki/Liga%C3%A7%C3%A3o_i%C3%B4nica", "wikipedia")
novo("calor_latente", "Calor latente", "https://pt.wikipedia.org/wiki/Calor_latente", "wikipedia")
novo("isomeria_espacial", "Isomeria espacial (isomeria óptica)", "https://pt.wikipedia.org/wiki/Isomeria_espacial", "wikipedia")
novo("enantiomero", "Enantiômero", "https://pt.wikipedia.org/wiki/Enanti%C3%B4mero", "wikipedia")
novo("mru", "Movimento retilíneo uniforme", "https://pt.wikipedia.org/wiki/Movimento_retil%C3%ADneo_uniforme", "wikipedia")
novo("cloridrato", "Cloridrato", "https://pt.wikipedia.org/wiki/Cloridrato", "wikipedia")
novo("base_livre", "Base livre (forma não salificada de aminas)", "https://pt.wikipedia.org/wiki/Base_livre", "wikipedia")
novo("cadeia_resp", "Cadeia respiratória", "https://pt.wikipedia.org/wiki/Cadeia_respirat%C3%B3ria", "wikipedia")
novo("citocromo_oxidase", "Citocromo c oxidase", "https://pt.wikipedia.org/wiki/Citocromo_c_oxidase", "wikipedia")
novo("onda_radio", "Onda de rádio", "https://pt.wikipedia.org/wiki/Onda_de_r%C3%A1dio", "wikipedia")
novo("lipofilicidade", "Lipofilicidade", "https://pt.wikipedia.org/wiki/Lipofilicidade", "wikipedia")
novo("isolante", "Isolante térmico", "https://pt.wikipedia.org/wiki/Isolante_t%C3%A9rmico", "wikipedia")
novo("condutividade", "Condutividade térmica", "https://pt.wikipedia.org/wiki/Condutividade_t%C3%A9rmica", "wikipedia")


def fontes(n, *extra):
    return (ASS.format(n=n), DESC.format(s=SLUG[n])) + extra + (OBJ,)


F = {
    "121": mc(
        "Os solos da Amazônia retêm mal os nutrientes, mas povos antigos criaram a **terra preta**, com **biocarvão**. Na superfície do biocarvão há grupos **carboxilato (–COO⁻)**, que atraem **cátions** de nutrientes (K, Ca, Mg, Zn, Fe) por ligação **predominantemente iônica**. Dados: eletronegatividade do O = 3,44; K = 0,82; Ca = 1,00; Mg = 1,31; Zn = 1,65; Fe = 1,83.\n\nA pergunta: qual cátion forma a ligação de **maior caráter iônico** com o carboxilato?",
        "O caráter iônico de uma ligação cresce com a **diferença de eletronegatividade** entre os átomos: quanto maior a diferença, mais um átomo \"toma\" o elétron do outro.\n\nDiferenças com o oxigênio (3,44):\n- K: 3,44 − 0,82 = **2,62**\n- Ca: 2,44\n- Mg: 2,13\n- Zn: 1,79\n- Fe: 1,61\n\nA maior diferença é a do **potássio**. Resposta **A**.",
        {"B": "O cálcio tem a segunda maior diferença (2,44), menor que a do potássio.",
         "C": "Magnésio: diferença de 2,13. É maior a carga do íon (Mg²⁺), mas a questão pede o caráter iônico pela eletronegatividade.",
         "D": "Zinco: diferença de 1,79, uma das menores.",
         "E": "Ferro tem a **maior** eletronegatividade da tabela e, portanto, a **menor** diferença (1,61): é o de menor caráter iônico. Quem marca E inverteu o critério."},
        "Caráter iônico ↔ **diferença** de eletronegatividade. Com um parceiro fixo (o oxigênio), basta escolher o metal **menos** eletronegativo.",
        [rec("eletroneg", "correta"), rec("lig_ionica", "dica"), rec("ass121", "analise", "Plataforma Assaad"), rec("desc121", "analise", "Descomplica")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Ligação iônica", "Caráter iônico pela diferença de eletronegatividade (K × Ca × Mg × Zn × Fe com O)"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Terra preta e biocarvão: retenção de cátions nutrientes no solo")],
        "**Objetivo:** usar a eletronegatividade para comparar o caráter iônico de ligações.\n\n**O que facilita:** os dados estão todos na tabela; é só subtrair.\n\n**O que dificulta:** o texto longo (arqueologia, solo) pode esconder que a pergunta é só sobre eletronegatividade. Quem acha que \"mais eletronegativo = mais iônico\" marca E.\n\n**Dados do INEP:** H4 (avaliar propostas de intervenção no ambiente, considerando conservação ou utilização sustentável); difícil.",
        "Monte com a turma uma \"régua\" de eletronegatividade no quadro (de 0,8 a 4,0) e marque os elementos da questão e o oxigênio. A distância visual entre os pontos ajuda a ver o caráter iônico. Depois, conecte ao tema: por que reter cátions é importante num solo tropical muito lavado pela chuva?",
        "A terra preta de índio é estudada por arqueólogos e agrônomos; o biocarvão (biochar) é pesquisado hoje como forma de melhorar solos e de armazenar carbono no longo prazo.",
        recp("eletroneg", "lig_ionica"),
        fontes(121)),
    "122": mc(
        "Para fazer doce de leite, a indústria usa um **tacho de parede oca**. Entra **vapor a 120 °C** na parede e sai **água líquida a 100 °C** (em equilíbrio com o vapor). Ao passar pela parede, o vapor vira líquido e **libera energia**, que aquece o doce e evapora parte da água dele.\n\nA pergunta: de onde vem a energia usada para concentrar o produto?",
        "Siga o vapor dentro da parede:\n1. **120 °C → 100 °C, ainda vapor:** a temperatura cai sem mudar de estado → libera **calor sensível**.\n2. **A 100 °C, vapor → líquido:** muda de estado com temperatura constante → libera **calor latente de condensação**.\n\nEssas duas energias atravessam a parede e vão para o doce. Resposta **D**.\n\n(A evaporação da água **do doce** é onde a energia é **usada**, não de onde ela vem.)",
        {"A": "Vaporização é o que acontece **dentro do tacho** (a água do doce evaporando): ela **consome** energia, não fornece.",
         "B": "Esquece a primeira etapa: o vapor também esfria de 120 °C para 100 °C, liberando calor sensível.",
         "C": "Acerta o calor sensível, mas troca a condensação (que libera energia) pela vaporização (que absorve).",
         "E": "Mistura a fonte (condensação) com o uso (vaporização da água do doce); e deixa de fora o calor sensível."},
        "Mudou a **temperatura** sem mudar de estado? Calor **sensível**. Mudou de **estado** com temperatura constante? Calor **latente**. Vapor → líquido = condensação (libera).",
        [rec("calor_latente", "correta"), rec("ass122", "analise", "Plataforma Assaad"), rec("blog122", "analise", "Blog do Vestibular"), rec("desc122", "analise", "Descomplica")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Mudanças de estado físico e calor latente de transformação", "Calor sensível e calor latente de condensação no aquecimento a vapor"),
         cl(FIS, "O calor e os fenômenos térmicos", "Aplicações e fenômenos térmicos de uso cotidiano", "Tacho de parede oca na indústria de alimentos")],
        "**Objetivo:** identificar as formas de calor liberadas por um vapor que esfria e condensa.\n\n**O que facilita:** os dois números (120 °C e 100 °C) indicam as duas etapas.\n\n**O que dificulta:** o texto fala em \"evaporação\" do doce, o que puxa para \"vaporização\" (A, C, E). É preciso separar a fonte da energia do lugar onde ela é usada.\n\n**Dados do INEP:** H6 (relacionar informações para compreender sistemas tecnológicos de uso comum); classificada como \"dificílima\".",
        "Desenhe a curva de aquecimento/resfriamento da água (temperatura × energia) e marque o trecho do vapor de 120 a 100 °C (rampa = sensível) e o patamar a 100 °C (latente). Depois faça a pergunta: por que uma queimadura com vapor é pior que com água fervente?",
        "Aquecimento por vapor (camisas de vapor, serpentinas) é comum em indústrias de alimentos porque o calor latente de condensação transfere muita energia a temperatura controlada.",
        recp("calor_latente"),
        fontes(122, "https://www.blogdovestibular.com/questoes/questao-resolvida-envolvendo-transferencia-de-calor-do-enem.html")),
    "123": mc(
        "O **ibuprofeno** é um composto **quiral**, vendido como fármaco **opticamente puro** (um só isômero óptico). O texto mostra a fórmula dele e a de outros analgésicos: fenacetina, paracetamol, dipirona sódica, diclofenaco sódico e butilbrometo de escopolamina.\n\nA pergunta: qual deles tem o mesmo tipo de isomeria espacial que o ibuprofeno?",
        "Isomeria **óptica** exige (nesses casos) um **carbono quiral**: carbono com **quatro ligantes diferentes**.\n\n- **Ibuprofeno:** o carbono ligado ao COOH tem H, CH₃, COOH e o anel → quiral.\n- **Escopolamina (butilbrometo):** tem vários carbonos com quatro ligantes diferentes; na figura, inclusive, o carbono ligado ao anel, ao CH₂OH, à carbonila do éster e ao H aparece com cunhas (indicando a posição espacial). → quiral.\n- Os outros não têm carbono com quatro ligantes diferentes.\n\nResposta **E**.",
        {"A": "Na fenacetina, os carbonos são do anel (com dupla), do CH₃, do CH₂ do grupo etoxi e da carbonila: nenhum tem quatro ligantes diferentes.",
         "B": "O paracetamol tem estrutura parecida com a fenacetina (OH no lugar do etoxi) e também não tem carbono quiral.",
         "C": "Na dipirona, os carbonos sp³ são CH₃ ou CH₂ (com dois H iguais); os demais fazem parte de anéis com dupla. Não há carbono quiral.",
         "D": "No diclofenaco, o carbono entre o anel e a carboxila é um **CH₂** (dois hidrogênios iguais): não é quiral."},
        "Procure carbono **sp³** com **quatro grupos diferentes**. CH₃, CH₂ e carbonos com dupla ligação nunca são quirais.",
        [rec("isomeria_espacial", "correta"), rec("enantiomero", "dica"), rec("ass123", "analise", "Plataforma Assaad"), rec("desc123", "analise", "Descomplica")],
        [cl(QUI, "Compostos de Carbono", "Características gerais dos compostos orgânicos", "Isomeria óptica: carbono quiral no ibuprofeno e na escopolamina"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Fármacos opticamente puros")],
        "**Objetivo:** reconhecer carbono quiral em estruturas de fármacos.\n\n**O que facilita:** a escopolamina já vem desenhada com cunhas, o que sugere estereoquímica.\n\n**O que dificulta:** analisar várias estruturas grandes no tempo da prova. Segundo os resultados de busca desta pesquisa, um gabarito extraoficial chegou a indicar D; o gabarito oficial é E.\n\n**Dados do INEP:** H24 (utilizar códigos e nomenclatura da química para caracterizar substâncias); difícil.",
        "Use modelos moleculares (ou bolinhas de massinha e palitos) para montar um carbono com quatro cores diferentes e sua imagem no espelho. Os alunos tentam sobrepor e não conseguem. Depois, peça que marquem os carbonos quirais nas estruturas da questão.",
        "A indústria farmacêutica busca cada vez mais vender o enantiômero ativo isolado; um caso histórico que motivou esse cuidado foi o da talidomida, cujos isômeros têm efeitos diferentes.",
        recp("isomeria_espacial", "enantiomero"),
        fontes(123)),
    "124": mc(
        "Uma rodovia de **480 km** tem **10 praças de pedágio**. Na cabine, gasta-se em média **3 min** por praça; no serviço automático, a passagem é sem parar. Velocidade máxima: **100 km/h** para carros, **80 km/h** para caminhões. Um carro e um caminhão viajam na máxima permitida; **só o caminhão** tem o serviço automático.\n\nA pergunta: quantos minutos a menos o carro leva para percorrer toda a rodovia?",
        "**Caminhão:** 480 ÷ 80 = 6 h = **360 min** (não para nos pedágios).\n\n**Carro:** na estrada, 480 ÷ 100 = 4,8 h = **288 min**; nos pedágios, 10 × 3 = **30 min**. Total: **318 min**.\n\n**Diferença:** 360 − 318 = **42 min**. Resposta **B**.",
        {"A": "30 min é só o tempo que o carro perde nos pedágios, não a diferença entre os dois veículos.",
         "C": "72 min é a diferença só do tempo de estrada (360 − 288), esquecendo os 30 min de pedágio do carro.",
         "D": "288 min é o tempo de estrada do carro sozinho.",
         "E": "360 min é o tempo total do caminhão."},
        "Monte uma tabela com duas colunas (carro e caminhão) e duas linhas (estrada e pedágio). Some cada coluna e só então subtraia.",
        [rec("mru", "correta"), rec("ass124", "analise", "Plataforma Assaad"), rec("desc124", "analise", "Descomplica")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Descrições do movimento e sua interpretação: quantificação do movimento e sua descrição matemática e gráfica", "Movimento uniforme: tempo de viagem com paradas em pedágios"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Sistema Internacional de Unidades", "Conversão de horas para minutos")],
        "**Objetivo:** calcular tempos de viagem em movimento uniforme e somar paradas.\n\n**O que facilita:** contas diretas.\n\n**O que dificulta:** organizar as parcelas. Todas as alternativas erradas são resultados parciais da própria conta (30, 72, 288, 360), conferidos.\n\n**Dados do INEP:** H20 (caracterizar causas ou efeitos dos movimentos de objetos); dificuldade mediana.",
        "Peça que os alunos refaçam o problema com o carro também tendo serviço automático, e depois com 20 praças. Com quantas praças os dois empatam? (Resposta: 24 praças, pois 288 + 3 × 24 = 360.)",
        "A cobrança automática de pedágio (por etiqueta eletrônica) e o sistema de livre passagem sem cancelas vêm sendo adotados em rodovias brasileiras para reduzir filas.",
        recp("mru"),
        fontes(124)),
    "125": mc(
        "A síndrome de Down é a **trissomia do cromossomo 21** (três cópias em vez de duas). Em geral, mulheres com Down são estéreis, mas há casos de gravidez. Um **casal em que os dois têm Down** procura aconselhamento genético.\n\nA pergunta: quanto ao cromossomo 21, como serão os zigotos?",
        "Uma pessoa com três cromossomos 21, na meiose, separa esses cromossomos de forma desigual: os gametas ficam com **um** ou com **dois** cromossomos 21.\n\nCombinando os gametas do pai e da mãe:\n- 1 + 1 = 2 → **normal**\n- 1 + 2 = 3 → **trissômico**\n- 2 + 2 = 4 → **tetrassômico**\n\nTodas as três situações são possíveis. Resposta **E**.",
        {"A": "Ignora que cada pai pode formar gametas com dois cromossomos 21.",
         "B": "Só aconteceria se **todos** os gametas tivessem dois cromossomos 21, o que não ocorre.",
         "C": "Esquece a combinação de um gameta com 1 e outro com 2 (trissômico), que é justamente a mais provável.",
         "D": "Esquece a combinação 1 + 1. O próprio texto cita uma mãe com Down que teve uma filha **sem** a síndrome."},
        "Liste os gametas possíveis de cada pai (aqui: 1 ou 2 cromossomos) e combine todos com todos, como num quadro de Punnett.",
        [rec("aneuploidia", "correta"), rec("down", "dica"), rec("ass125", "analise", "Plataforma Assaad"), rec("desc125", "analise", "Descomplica")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Mutações gênicas e cromossômicas", "Trissomia do 21: gametas com 1 ou 2 cromossomos e zigotos normais, trissômicos ou tetrassômicos"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Aconselhamento genético", "Aconselhamento genético para casal com síndrome de Down")],
        "**Objetivo:** prever os tipos de zigoto a partir de gametas com número variável de cromossomos.\n\n**O que facilita:** o texto explica a origem da trissomia (gameta com dois cromossomos 21).\n\n**O que dificulta:** o termo \"tetrassômico\" e a ideia de que um trissômico forma dois tipos de gameta. A pergunta é sobre **zigotos** formados, não sobre bebês nascidos (zigotos tetrassômicos dificilmente se desenvolvem).\n\n**Dados do INEP:** H13 (reconhecer mecanismos de transmissão da vida, prevendo a manifestação de características); difícil.",
        "Faça um quadro 2 × 2 com os gametas (1 e 2) de cada genitor e peça as proporções esperadas (1/4 normais, 1/2 trissômicos, 1/4 tetrassômicos, supondo os dois tipos de gameta igualmente prováveis). Aproveite para tratar com respeito o tema da autonomia reprodutiva de pessoas com deficiência.",
        "A síndrome de Down foi citada por cursinhos entre os temas do 2º dia do ENEM 2023. O texto-base relata o caso de uma mãe com síndrome de Down no interior de São Paulo.",
        recp("aneuploidia", "down"),
        fontes(125)),
    "126": mc(
        "Para virar remédio de tomar por via oral, a molécula precisa resistir ao estômago, atravessar membranas e **dissolver-se no plasma** (meio aquoso). Fármacos com cadeia carbônica longa e um grupo **amino** costumam ser convertidos em **cloridrato**: R₃N + HCl → (R₃NH)⁺Cl⁻.\n\nA pergunta: a conversão melhora a circulação no sangue porque aumenta o quê?",
        "A amina (R₃N) reage com HCl e vira um **sal**: o nitrogênio recebe um H⁺ e fica com carga positiva, e o Cl⁻ é o contra-íon. Um sal é formado por **íons**, que interagem bem com a água (polar). Com mais **caráter iônico**, o fármaco fica **mais solúvel em água** e circula melhor no plasma. Resposta **C**.",
        {"A": "A amina **perde** basicidade ao reagir com o ácido: ela já \"gastou\" seu par de elétrons recebendo o H⁺.",
         "B": "Lipofilicidade (afinidade por gordura) **diminui** quando a molécula vira um sal iônico; o objetivo é justamente aumentar a afinidade pela água.",
         "D": "A cadeia carbônica não muda na reação; só o nitrogênio é protonado.",
         "E": "Não há oxidação nem redução: é uma reação ácido-base (transferência de H⁺)."},
        "Amina + ácido → **sal** (íons) → **mais solúvel em água**. Por isso tantos remédios se chamam \"cloridrato de ...\".",
        [rec("cloridrato", "correta"), rec("base_livre", "B"), rec("ass126", "A", "Plataforma Assaad"), rec("desc126", "analise", "Descomplica")],
        [cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos nitrogenados", "Aminas convertidas em cloridratos: sal iônico mais solúvel em água"),
         cl(QUI, "Água", "Solubilidade", "Caráter iônico e solubilidade de fármacos no plasma")],
        "**Objetivo:** relacionar a formação de um sal à solubilidade em meio aquoso.\n\n**O que facilita:** a equação mostra a formação de íons.\n\n**O que dificulta:** o texto cita também \"atravessar membranas\", o que puxa para lipofilicidade (B); e \"amina + ácido\" puxa para basicidade (A).\n\n**Dados do INEP:** H2 (associar a solução de problemas de saúde ao desenvolvimento científico e tecnológico); difícil.",
        "Peça que os alunos tragam bulas ou caixas de remédio e procurem nomes com \"cloridrato\". Discuta o equilíbrio que o fármaco precisa ter: solúvel o bastante para circular, mas apolar o bastante para atravessar membranas.",
        "Mais de duzentos cloridratos aparecem como princípios ativos em farmacopeias; exemplos comuns em farmácias brasileiras são cloridrato de metformina e cloridrato de sertralina.",
        recp("cloridrato", "base_livre"),
        fontes(126)),
    "127": mc(
        "A **cadeia respiratória** usa os elétrons do **NADH** (que vira NAD⁺). Os elétrons passam por transportadores até a **citocromo c oxidase**, que reduz Fe³⁺ a Fe²⁺; o **oxigênio** recebe os elétrons no fim e forma **água**. O **cianeto** se liga ao Fe³⁺ da citocromo c oxidase e **bloqueia** a cadeia.\n\nA pergunta: o bloqueio aumenta a concentração de quê na célula?",
        "Pense numa fila travada no fim: se o último transportador não passa os elétrons adiante, **todos os anteriores ficam \"cheios\"** (reduzidos) e param de receber elétrons. No começo da fila está o **NADH**: ele não consegue mais entregar seus elétrons e virar NAD⁺. Resultado: o NADH se **acumula** e o NAD⁺ some. Resposta **C**.",
        {"A": "O ATP **diminui**: sem fluxo de elétrons, não há gradiente de prótons e a ATP sintase para.",
         "B": "A água é formada no **fim** da cadeia, quando o O₂ recebe os elétrons. Bloqueada a cadeia, forma-se **menos** água.",
         "D": "O CO₂ vem do ciclo de Krebs, que depende de NAD⁺. Sem NAD⁺ disponível, o ciclo desacelera e a produção de CO₂ **cai**.",
         "E": "O cianeto inibe a enzima, mas não faz a célula produzir mais dela; a quantidade de citocromo c oxidase não aumenta."},
        "Bloqueio numa via = acúmulo **antes** do bloqueio e falta **depois**. O que vem antes da citocromo c oxidase, lá no começo? O NADH.",
        [rec("cadeia_resp", "correta"), rec("citocromo_oxidase", "E"), rec("ass127", "analise", "Plataforma Assaad"), rec("desc127", "analise", "Descomplica")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Cadeia respiratória bloqueada pelo cianeto: acúmulo de NADH"),
         cl(BIO, "Moléculas, células e tecidos", "Aspectos gerais do metabolismo celular", "Inibição enzimática e acúmulo de substratos")],
        "**Objetivo:** interpretar um esquema de reações acopladas e prever o efeito de um bloqueio.\n\n**O que facilita:** o esquema mostra o NADH no início e a água no fim.\n\n**O que dificulta:** raciocinar \"de trás para frente\" num esquema longo; muitos marcam CO₂ ou ATP por associação com respiração.\n\n**Dados do INEP:** H15 (interpretar modelos e experimentos para explicar processos biológicos); classificada como \"dificílima\".",
        "Faça uma \"fila de baldes\": alunos passam bolinhas (elétrons) do primeiro ao último, que joga num cesto (O₂). Peça ao último para parar e veja onde as bolinhas se acumulam. Depois, ligue ao cianeto e à respiração celular.",
        "Intoxicações por cianeto podem ocorrer em incêndios (queima de plásticos) e pelo consumo de mandioca-brava mal processada, que contém compostos que liberam cianeto.",
        recp("cadeia_resp", "citocromo_oxidase"),
        fontes(127)),
    "128": mc(
        "Em aviões, pede-se para desligar celulares para evitar **interferência** nas comunicações por rádio entre pilotos e torre de controle.\n\nA pergunta: a interferência só pode ocorrer se as ondas do celular e as do rádio do avião tiverem o quê em comum?",
        "Um receptor de rádio é \"sintonizado\" numa **frequência**: ele capta e amplifica sinais nessa frequência e ignora os outros. Uma onda de outra frequência passa \"despercebida\". Para o sinal do celular atrapalhar o rádio, ele precisa estar na **mesma frequência** (ou muito perto) daquela que o rádio está recebendo. Resposta **C**.",
        {"A": "Ondas de rádio e de celular são **eletromagnéticas**, não sonoras; nenhuma delas é \"audível\".",
         "B": "Potência diferente não impede a interferência; um sinal fraco na frequência sintonizada ainda atrapalha, e um forte em outra frequência não.",
         "D": "Intensidade é a mesma ideia de potência por área; não é a condição para a interferência.",
         "E": "No ar, todas as ondas eletromagnéticas se propagam praticamente à mesma velocidade (a da luz); velocidades diferentes não fazem sentido aqui."},
        "Rádio = **sintonia** = frequência. Interferência numa comunicação acontece quando dois sinais disputam a **mesma frequência**.",
        [rec("onda_radio", "correta"), rec("blog128", "B", "Blog do Vestibular"), rec("ass128", "analise", "Plataforma Assaad"), rec("desc128", "analise", "Descomplica")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Interferência entre sinais de rádio na mesma frequência"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Sintonia de receptores de rádio")],
        "**Objetivo:** reconhecer a frequência como condição para interferência entre sinais de comunicação.\n\n**O que facilita:** o tema é cotidiano e as alternativas erradas têm problemas evidentes.\n\n**O que dificulta:** quase nada; foi a questão mais fácil desta prova de Natureza segundo a classificação do INEP.\n\n**Dados do INEP:** H2 (associar a solução de problemas de comunicação ao desenvolvimento científico e tecnológico); classificada como \"facílima\".",
        "Ligue um rádio AM/FM e mostre que, girando o dial, se troca de estação: cada estação é uma frequência. Depois explique por que a Anatel distribui faixas de frequência entre rádio, TV, celulares e aviação.",
        "Hoje muitas companhias permitem celulares em \"modo avião\" durante o voo; o modo avião desliga a transmissão do celular justamente para evitar sinais nas frequências de comunicação.",
        recp("onda_radio"),
        fontes(128, "https://www.blogdovestibular.com/enem/questao-resolvida-sobre-ondas-de-celular-e-de-radio-do-enem.html")),
    "129": mc(
        "O **Aldrin** é um inseticida organoclorado de **baixa polaridade**, muito persistente no ambiente e que se **acumula nos organismos**. Um pesquisador analisou saliva, sangue, lágrima, urina e leite de pessoas contaminadas.\n\nA pergunta: em qual fluido provavelmente encontrou a maior concentração?",
        "\"Semelhante dissolve semelhante\": uma substância **apolar** (pouco polar) se dissolve melhor em meios **apolares**, como **gorduras**. Saliva, sangue, lágrima e urina são principalmente **água** (polar). O **leite** tem um teor de **gordura** bem maior, por isso acumula mais Aldrin. Resposta **E**.",
        {"A": "Saliva é quase toda água; enzimas não \"atraem\" uma substância apolar.",
         "B": "O sangue transporta o Aldrin, mas é majoritariamente aquoso (plasma); hemácias e leucócitos não explicam acúmulo de uma substância apolar.",
         "C": "Sais deixam a lágrima ainda mais polar, o que **dificulta** a dissolução do Aldrin.",
         "D": "Ureia é polar e a urina é aquosa: é justamente por isso que substâncias apolares são mal eliminadas pela urina."},
        "Apolar → gordura. Procure o fluido mais **gorduroso** da lista.",
        [rec("lipofilicidade", "correta"), rec("bioacumulacao", "dica"), rec("ass129", "analise", "Plataforma Assaad"), rec("desc129", "analise", "Descomplica")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Inseticida apolar se concentra na gordura do leite"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Organoclorados persistentes e bioacumulação")],
        "**Objetivo:** prever a distribuição de uma substância pela polaridade.\n\n**O que facilita:** o texto informa a baixa polaridade e a alternativa E menciona gordura.\n\n**O que dificulta:** as justificativas das alternativas parecem científicas; quem não usa o critério de polaridade se perde.\n\n**Dados do INEP:** H10 (analisar perturbações ambientais, identificando fontes, transporte e destino dos poluentes); difícil.",
        "Misture água, óleo e uma gota de corante solúvel em óleo (ou urucum): o corante fica no óleo. Compare com sal (vai para a água). Depois discuta por que organoclorados aparecem no leite materno e foram banidos em muitos países.",
        "O Aldrin e outros organoclorados tiveram uso proibido ou restrito no Brasil e em vários países por causa da persistência e da bioacumulação; ainda assim, resíduos podem permanecer no ambiente por décadas.",
        recp("lipofilicidade", "bioacumulacao"),
        fontes(129)),
    "130": mc(
        "Uma cafeteria adotou copos feitos de **50% plástico reciclado não biodegradável + 50% casca de café**. O copo é **reutilizável** (aguenta lavagem, parece cerâmica) e **não esquenta por fora**.\n\nA pergunta: quais as duas vantagens desse copo em relação ao descartável?",
        "Duas pistas do texto:\n- **\"Não esquenta na parte externa\"** → o calor do café passa devagar pela parede → **baixa condutividade térmica** (é um bom isolante).\n- **Reutilizável** → substitui muitos copos descartáveis de plástico → **reduz o resíduo não biodegradável**.\n\nResposta **D**.",
        {"A": "O copo tem 50% de plástico **não biodegradável**; ele não é \"totalmente biodegradável\".",
         "B": "Alta condutividade faria o copo **esquentar** por fora, o contrário do que o texto diz.",
         "C": "Acerta a baixa condutividade, mas a vantagem ambiental é **reduzir** resíduo, não aumentar.",
         "E": "Erra as duas: o copo não tem alta condutividade e não é totalmente degradável."},
        "\"Não esquenta por fora\" = **mau condutor de calor** (baixa condutividade). Reutilizar = **menos lixo**.",
        [rec("condutividade", "correta"), rec("isolante", "dica"), rec("ass130", "analise", "Plataforma Assaad"), rec("desc130", "analise", "Descomplica")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Condução do calor", "Baixa condutividade térmica de um copo de casca de café"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Redução de resíduos plásticos com copos reutilizáveis")],
        "**Objetivo:** extrair do texto duas propriedades (térmica e ambiental) e julgar alternativas compostas.\n\n**O que facilita:** as pistas são explícitas.\n\n**O que dificulta:** alternativas com metade certa (C) exigem ler as duas partes.\n\n**Observação:** a transcrição do enunciado na resolução do Curso Objetivo traz \"plástico reciclado biodegradável\"; o caderno usado neste banco traz \"não biodegradável\", que é a leitura coerente com a alternativa D.\n\n**Dados do INEP:** H12 (avaliar impactos em ambientes naturais decorrentes de atividades sociais ou econômicas); fácil.",
        "Compare a mão em volta de um copo de vidro, de um de plástico fino e de uma caneca de cerâmica com água quente. Classifique os materiais por condutividade. Depois calcule com a turma quantos copos descartáveis um copo reutilizável evita em um ano.",
        "Copos e embalagens reutilizáveis e retornáveis vêm sendo adotados por cafeterias e eventos para reduzir o lixo plástico; algumas cidades brasileiras aprovaram leis restringindo descartáveis.",
        recp("condutividade", "isolante"),
        fontes(130)),
}

salvar(PROVA, F)

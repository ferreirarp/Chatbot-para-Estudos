#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar
from r2019rea_D2_comum import inep

PROVA = "2019_reaplicacao_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão para cada questão (ENEM 2019 PPL)
ASS = {
    101: "https://plataformaassaad.com.br/?p=21496",
    102: "https://plataformaassaad.com.br/?p=21500",
    103: "https://plataformaassaad.com.br/?p=21504",
    104: "https://plataformaassaad.com.br/?p=21507",
    105: "https://plataformaassaad.com.br/?p=21509",
    106: "https://plataformaassaad.com.br/?p=21515",
    107: "https://plataformaassaad.com.br/?p=21555",
    108: "https://plataformaassaad.com.br/?p=21564",
    109: "https://plataformaassaad.com.br/?p=21568",
    110: "https://plataformaassaad.com.br/?p=21570",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2019 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

# Qconcursos: páginas da questão que apareceram nas buscas (comentários de estudantes)
QC = {101: "https://www.qconcursos.com/questoes-do-enem/questoes/9fde0848-b7",
      102: "https://www.qconcursos.com/questoes-do-enem/questoes/9fe38aaa-b7",
      104: "https://www.qconcursos.com/questoes-do-enem/questoes/9f8ab9a2-b7",
      106: "https://www.qconcursos.com/questoes-do-enem/questoes/9f7631b7-b7",
      110: "https://www.qconcursos.com/questoes-do-enem/questoes/9f9618a8-b7"}
for n, u in QC.items():
    novo(f"qc{n}", f"Questão {n} do ENEM 2019 PPL com comentários de estudantes (Qconcursos)", u, "comentario")
novo("ag_qui19ppl", "Química: questões do ENEM PPL 2019 resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2019-2.php", "apostila")
novo("ag_nitrogenio", "Ciclo do nitrogênio: questões resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-vestibular/resolucao-biologia/ecologia/ciclos-biogeoquimico-do-nitrogenio.php", "apostila")
novo("tm_nitrogenio", "Exercícios sobre o ciclo do nitrogênio, com gabarito (Toda Matéria)",
     "https://www.todamateria.com.br/exercicios-sobre-o-ciclo-do-nitrogenio-com-gabarito/", "artigo")
novo("prep_osmose", "Dessalinização da água do mar por osmose reversa (Prepara Enem)",
     "https://www.preparaenem.com/amp/quimica/dessalinizacao-agua-mar-por-osmose-reversa.htm", "artigo")
novo("fapesp_nano", "Nanopartícula aumenta em até 10 vezes a eficiência de antibiótico (Agência FAPESP)",
     "https://agencia.fapesp.br/nanoparticula-aumenta-em-ate-10-vezes-a-eficiencia-de-antibiotico/32486", "artigo")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, QC) if n in d) + extra


F = {
    "101": mc(
        "O gráfico mostra a **saturação** com O₂ em função da pressão parcial de O₂: a curva da **mioglobina** sobe muito rápido (quase 100% já em pressões baixas), e a da **hemoglobina** é em forma de S e só satura em pressões altas. A hemoglobina leva O₂ dos pulmões aos tecidos; a mioglobina segura O₂ dentro das células musculares.\n\nA pergunta: como fica a oxigenação dos tecidos em quem **não tem o gene da mioglobina**?",
        "Nos músculos, a pressão de O₂ é baixa. Nessa faixa, a hemoglobina já está soltando O₂ (baixa saturação) e a mioglobina ainda o captura com força (alta afinidade). É essa diferença de afinidade que \"puxa\" o O₂ do sangue para dentro da fibra muscular.\n\nSem mioglobina, falta quem receba e armazene esse O₂ no músculo: a **transferência do oxigênio do sangue para o tecido muscular fica prejudicada**. Resposta **D**.",
        {"A": "A concentração de O₂ no sangue depende dos pulmões e da hemoglobina, que estão normais.",
         "B": "O gene ausente é o da mioglobina; a produção de hemoglobina não é afetada.",
         "C": "Ao contrário: sem a mioglobina, o músculo recebe menos O₂ que o normal, e a distribuição fica **menos** eficiente.",
         "E": "A hemoglobina fica no sangue (nas hemácias), não no tecido muscular, e sua afinidade não muda por falta de mioglobina."},
        "Compare as curvas em **pressão baixa** (como no músculo): quem segura mais O₂ ali?",
        [rec("ass101", "correta", "Plataforma Assaad"), rec("qc101", "B", "Qconcursos")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Hemoglobina e mioglobina: afinidade pelo O₂ e transporte para o músculo"),
         cl(BIO, "Moléculas, células e tecidos", "Aspectos bioquímicos das estruturas celulares", "Curvas de saturação de proteínas transportadoras de O₂")],
        "**Objetivo:** interpretar curvas de saturação e relacionar afinidade ao fluxo de O₂ do sangue para o músculo.\n\n**O que facilita:** o enunciado já diz onde cada proteína atua.\n\n**O que dificulta:** ler o gráfico como comparação de afinidades na faixa de pressão dos tecidos; quem não percebe isso tende a A ou B, que tratam do sangue.\n\n" + inep(101),
        "Desenhe as duas curvas no quadro e marque a pressão típica dos pulmões (~100 mmHg) e do músculo em exercício (~20 mmHg); peça que os alunos digam para onde o O₂ \"anda\".",
        "Mamíferos mergulhadores, como baleias e focas, têm muita mioglobina nos músculos, o que lhes permite ficar muito tempo sem respirar.",
        recp("ass101", "qc101"),
        fontes(101)),
    "102": mc(
        "Num reservatório de aquecimento central, a água fria entra, é aquecida por um elemento na **base** e sai para as torneiras. A figura mostra entradas possíveis 1, 2, 3 (de cima para baixo, à esquerda) e saídas 4, 5, 6 (de cima para baixo, à direita).\n\nA pergunta: qual par (entrada, saída) é o mais eficiente?",
        "Use a **convecção**: a água quente é **menos densa** e sobe; a fria é mais densa e desce.\n\n- A **entrada** de água fria deve ficar **embaixo** (posição **3**), perto do aquecedor, para não misturar água fria com a quente acumulada no alto.\n- A **saída** deve ficar **em cima** (posição **4**), onde se acumula a água mais quente.\n\nResposta **D** (3 e 4).",
        {"A": "Entrada no alto (1) joga água fria sobre a água quente acumulada, esfriando a saída e misturando tudo.",
         "B": "Entrada no alto e saída embaixo: é a pior combinação, porque a saída pega a água mais fria.",
         "C": "Entrada e saída na altura média desperdiçam a estratificação: a água sai menos quente que no topo.",
         "E": "A entrada está certa (3), mas a saída no meio (5) entrega água mais fria que a do topo."},
        "Água quente sobe, água fria desce. Onde está a água mais quente do tanque?",
        [rec("ass102", "correta", "Plataforma Assaad"), rec("qc102", "analise", "Qconcursos")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Transferência de calor e equilíbrio térmico", "Convecção e estratificação térmica num reservatório de água quente"),
         cl(FIS, "O calor e os fenômenos térmicos", "Aplicações e fenômenos térmicos de uso cotidiano", "Instalação de aquecedores (boiler)")],
        "**Objetivo:** aplicar convecção e densidade ao projeto de um reservatório.\n\n**O que facilita:** o desenho mostra o aquecedor na base.\n\n**O que dificulta:** pensar nas duas posições ao mesmo tempo; quem só acerta uma delas cai em E ou A.\n\n" + inep(102),
        "Coloque água quente com corante num aquário de água fria (ou o contrário) e observe a água quente subir e formar camadas.",
        "Aquecedores solares e boilers residenciais usam a mesma regra: água fria entra embaixo e a quente sai por cima.",
        recp("ass102", "qc102"),
        fontes(102)),
    "103": mc(
        "Platão (Timeu) descreve a água que, ao **congelar**, parece pedra ou terra; ao **derreter e se dispersar**, vira \"bafo e ar\"; o ar **comprimido** vira nuvem, névoa e água corrente, e assim por diante, num ciclo. Essa ideia de **quatro elementos** (terra, água, ar e fogo) durou até a Era Moderna.\n\nA pergunta: do ponto de vista da ciência moderna, esses \"elementos\" correspondem a que conceito?",
        "As transformações que Platão descreve (congelar, derreter, condensar, dispersar) são **mudanças de estado físico**. A mesma substância (a água) aparece como sólido (\"terra, pedra\"), líquido (\"água\") e gás (\"ar, bafo\"), e o \"fogo\" se liga ao aquecimento/estado mais agitado. Hoje chamamos isso de **fases da matéria**. Resposta **D**.",
        {"A": "Partículas elementares (elétrons, quarks) não se transformam umas nas outras por congelar ou derreter.",
         "B": "Forças fundamentais (gravitacional, eletromagnética, nuclear forte e fraca) são interações, não formas de a matéria se apresentar.",
         "C": "Armadilha da palavra \"elemento\": elementos químicos (H, O, Fe...) **não** se convertem uns nos outros por mudanças de estado; a água continua H₂O ao congelar ou evaporar.",
         "E": "Lei da natureza é uma regularidade (como a conservação da massa), não um estado da matéria."},
        "O que acontece com a água quando congela ou evapora: ela vira outra substância ou muda de **estado**?",
        [rec("ass103", "correta", "Plataforma Assaad")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Estados físicos de materiais", "Os quatro elementos de Platão e as fases da matéria"),
         cl(QUI, "Materiais, suas propriedades e usos", "Mudanças de estado", "Fusão, solidificação, condensação e vaporização")],
        "**Objetivo:** confrontar uma visão antiga com o conceito moderno de fase da matéria.\n\n**O que facilita:** o texto é cheio de exemplos de congelar, derreter e condensar.\n\n**O que dificulta:** a palavra \"elemento\" puxa para C (elemento químico), principal armadilha.\n\n" + inep(103),
        "Leia o trecho de Platão com a turma e peça que cada aluno reescreva as transformações usando os nomes modernos (fusão, solidificação, vaporização, condensação).",
        "A ideia dos quatro elementos aparece até hoje na cultura popular (signos, games, filmes), o que é um bom gancho para discutir história da ciência.",
        recp("ass103"),
        fontes(103)),
    "104": mc(
        "O vinagre deve ter no mínimo **4% (v/v)** de ácido acético. Um kit testa **1 mL** de vinagre com uma ampola de **Ca(OH)₂ 0,1 mol/L** e indicador (rosa se básico; incolor se neutro/ácido). Dados: densidade do ácido acético 1,10 g/cm³; M = 60 g/mol.\n\nA pergunta: qual volume de Ca(OH)₂ deve haver na ampola?",
        "A ampola deve ter base **exatamente** para neutralizar o mínimo legal: se o vinagre tiver mais ácido, a solução fica incolor (aprovado); se tiver menos, fica rosa (reprovado).\n\n**1. Ácido em 1 mL a 4%:** 0,04 mL × 1,10 g/mL = 0,044 g → 0,044 ÷ 60 = **7,33 × 10⁻⁴ mol**.\n\n**2. Proporção:** 2 CH₃COOH + Ca(OH)₂ → (CH₃COO)₂Ca + 2 H₂O. Base = 7,33 × 10⁻⁴ ÷ 2 = **3,67 × 10⁻⁴ mol**.\n\n**3. Volume:** 3,67 × 10⁻⁴ ÷ 0,1 = 3,67 × 10⁻³ L ≈ **3,7 mL**. Resposta **A**.",
        {"B": "6,6 ≈ 6,67 mL: esquecer a densidade (0,04 g em vez de 0,044 g) **e** a proporção 2:1 (conferido: 0,04 ÷ 60 ÷ 0,1 = 6,67 mL).",
         "C": "7,3 mL: esquecer que cada Ca(OH)₂ neutraliza **dois** ácidos (proporção 1:1) (conferido).",
         "D": "25 ≈ 24,7: é a **massa** de Ca(OH)₂ em miligramas, calculada sem a densidade (0,04 ÷ 60 ÷ 2 × 74 g = 0,0247 g); com a densidade daria 27 mg. Não é um volume (conferido).",
         "E": "36 ≈ 36,7 mL: erro de fator 10 na porcentagem (usar 0,4 mL de ácido em vez de 0,04 mL) (conferido)."},
        "Quantos mol de ácido há em 1 mL a 4%? Quantos mol de Ca(OH)₂ neutralizam esse ácido? (Atenção à proporção.)",
        [rec("ass104", "correta", "Plataforma Assaad"), rec("qc104", "C", "Qconcursos"), rec("ag_qui19ppl", "dica", "Projeto Agatha")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Neutralização ácido acético + hidróxido de cálcio (2:1)"),
         cl(QUI, "Água", "Concentração das soluções", "Porcentagem v/v, densidade e concentração em mol/L")],
        "**Objetivo:** usar estequiometria de neutralização para dimensionar um teste de controle de qualidade.\n\n**O que facilita:** a reação é conhecida e os números são pequenos.\n\n**O que dificulta:** encadear quatro passos (v/v → massa → mol → proporção 2:1 → volume). Conferi em Python cada distrator: sem 2:1 dá 7,3 (C); sem densidade e sem 2:1 dá 6,67 (B); fator 10 na porcentagem dá 36,7 (E); 25 corresponde à massa de base em mg sem a densidade (D).\n\n" + inep(104),
        "Faça a titulação de vinagre comercial com solução de NaOH e fenolftaleína e compare o teor obtido com o do rótulo.",
        "Fiscalizações de alimentos usam testes rápidos semelhantes para detectar fraudes, como vinagre diluído ou leite adulterado.",
        recp("ass104", "qc104", "ag_qui19ppl"),
        fontes(104)),
    "105": mc(
        "O nitrogênio usado de forma inadequada na agricultura escoa para rios e lagos e causa **eutrofização**. Práticas sustentáveis podem **aprisionar** o nitrogênio no solo.\n\nA pergunta: que método incorpora nitrogênio à produção prevenindo esse dano?",
        "Na **fixação biológica**, bactérias como as do gênero *Rhizobium*, nos nódulos das raízes de leguminosas, transformam o N₂ do ar em compostos nitrogenados que a planta usa diretamente. O nitrogênio entra **dentro da planta**, sem sobra de adubo solúvel para escorrer. Isso reduz a necessidade de fertilizantes nitrogenados sintéticos. Resposta **E**.",
        {"A": "Minhocas arejam e misturam o solo, mas não incorporam nitrogênio do ar nem o \"prendem\" contra o escoamento.",
         "B": "Irrigar antes do plantio pode até **aumentar** a lixiviação de nitrogênio para os cursos-d'água.",
         "C": "Esterco fresco é rico em nitrogênio solúvel que pode escoar com a chuva; sem compostagem, pode até contribuir para a eutrofização.",
         "D": "Deixar o solo descansar sem plantas não fixa nitrogênio e deixa o solo exposto à erosão."},
        "Qual alternativa coloca o nitrogênio **direto na planta**, sem passar por adubo solúvel?",
        [rec("ass105", "correta", "Plataforma Assaad"), rec("ag_nitrogenio", "dica", "Projeto Agatha"), rec("eutrofizacao", "analise")],
        [cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Fixação biológica do nitrogênio por Rhizobium"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Eutrofização causada por excesso de fertilizante nitrogenado")],
        "**Objetivo:** reconhecer a fixação biológica como alternativa sustentável à adubação nitrogenada.\n\n**O que facilita:** é a única alternativa que envolve diretamente o ciclo do nitrogênio.\n\n**O que dificulta:** o esterco (C) parece \"natural\" e sustentável, mas não resolve o escoamento.\n\n" + inep(105),
        "Arranque com cuidado um pé de feijão ou amendoim e mostre os nódulos nas raízes; compare com a raiz de milho.",
        "O Brasil é referência mundial em fixação biológica na soja: a inoculação com bactérias dispensa grande parte do adubo nitrogenado nessa cultura.",
        recp("ass105", "ag_nitrogenio", "tm_nitrogenio", "eutrofizacao"),
        fontes(105)),
    "106": mc(
        "Pela **Lei de Hubble**, v = H₀·d, com **H₀ = 72 (km/s)/Mpc**. Uma galáxia se afasta a **1 440 km/s**. Dado: **1 pc ≈ 3 × 10¹⁶ m**.\n\nA pergunta: qual é a distância até a galáxia, **em km**?",
        "**1. Distância em Mpc:** d = v/H₀ = 1 440 ÷ 72 = **20 Mpc**.\n\n**2. Em parsec:** 20 Mpc = 20 × 10⁶ pc = 2 × 10⁷ pc.\n\n**3. Em metro:** 2 × 10⁷ × 3 × 10¹⁶ m = 6 × 10²³ m.\n\n**4. Em km:** 6 × 10²³ ÷ 10³ = **6 × 10²⁰ km**. Resposta **C**.",
        {"A": "20 × 10⁰ = 20 é a distância em **Mpc**, sem nenhuma conversão.",
         "B": "20 × 10⁶ é a distância em **parsec**; faltou converter para km.",
         "D": "6 × 10²³ é a distância em **metros**; faltou dividir por 1 000.",
         "E": "6 × 10²⁶ sai de **multiplicar** por 1 000 em vez de dividir ao passar de metro para km (conferido)."},
        "Calcule em Mpc e depois converta passo a passo: Mpc → pc → m → km.",
        [rec("ass106", "correta", "Plataforma Assaad"), rec("qc106", "analise", "Qconcursos")],
        [cl(FIS, "A Mecânica e o funcionamento do Universo", "Concepções históricas sobre a origem do universo e sua evolução", "Lei de Hubble e expansão do Universo"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Notação Científica", "Conversão megaparsec → km com potências de 10")],
        "**Objetivo:** aplicar uma lei de proporcionalidade e converter unidades astronômicas.\n\n**O que facilita:** 1 440 ÷ 72 = 20 é conta exata.\n\n**O que dificulta:** o prefixo mega (10⁶) e a passagem de metro para km; cada distrator para numa etapa diferente da conversão (todos conferidos).\n\n" + inep(106),
        "Peça que a turma calcule quanto tempo a luz leva para vir dessa galáxia (d/c) e discuta o que significa \"ver o passado\".",
        "O valor de H₀ ainda é debatido: medições diferentes dão cerca de 67 ou 73 (km/s)/Mpc, a chamada \"tensão de Hubble\", um dos grandes problemas da cosmologia atual.",
        recp("ass106", "qc106"),
        fontes(106)),
    "107": mc(
        "Um dos \"preceitos ecológicos do Padre Cícero\": **\"Não plante em serra acima, nem faça roçado em ladeira muito em pé: deixe o mato protegendo a terra para que a água não a arraste e não se perca a sua riqueza.\"**\n\nA pergunta: essa prática ajuda **primariamente** a evitar o quê?",
        "O preceito fala de **encostas íngremes**, de manter a **vegetação** e de impedir que a **água arraste a terra**. O arraste do solo pela água da chuva é a **erosão** hídrica. A vegetação segura o solo com as raízes e amortece o impacto da chuva; nas encostas sem mata, a enxurrada leva a camada fértil (\"a sua riqueza\"). Resposta **A**.",
        {"B": "Salinização é o acúmulo de sais no solo, comum com irrigação mal manejada em regiões secas; não tem relação com encostas.",
         "C": "Eutrofização é o excesso de nutrientes em corpos-d'água; pode até ser consequência distante da erosão, mas não é o efeito primário citado.",
         "D": "Assoreamento é o acúmulo de sedimentos no fundo dos rios: é **consequência** da erosão, não o que a prática evita primeiro.",
         "E": "A desertificação envolve vários fatores (clima, uso do solo) e é um processo mais amplo; o preceito descreve diretamente a perda de solo pela água."},
        "\"Para que a água não a arraste\": como se chama a terra arrastada pela água?",
        [rec("ass107", "correta", "Plataforma Assaad")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Erosão em encostas desmatadas"),
         cl(BIO, "Ecologia e ciências ambientais", "Conservação e recuperação de ecossistemas", "Saber popular e conservação do solo")],
        "**Objetivo:** relacionar uma prática tradicional ao conceito científico de erosão.\n\n**O que facilita:** o texto praticamente define erosão.\n\n**O que dificulta:** a palavra \"primariamente\": assoreamento (D) e desertificação (E) também têm relação, mas são consequências ou processos mais amplos.\n\n" + inep(107),
        "Monte duas bandejas inclinadas com terra, uma nua e outra com grama ou serapilheira, e regue com a mesma quantidade de água; compare a água barrenta recolhida.",
        "O Código Florestal protege topos de morro e encostas com mais de 45° como Áreas de Preservação Permanente, a mesma lógica do preceito.",
        recp("ass107", "app", "codigo_florestal"),
        fontes(107)),
    "108": mc(
        "Nanopartículas de **sílica** matam bactérias *E. coli*. Os autores sugerem que os **grupos hidroxil (—OH)** da superfície da nanopartícula interagem com os **lipopolissacarídeos** da parede bacteriana (moléculas com muitos açúcares, cheias de —OH), desestabilizando-a.\n\nA pergunta: que tipo de ligação ocorre nessa interação?",
        "Os grupos —OH da sílica (silanóis, Si—OH) e os —OH dos açúcares do lipopolissacarídeo são **polares**, com H ligado a oxigênio. Entre um H ligado a O e um par de elétrons de outro O se forma a **ligação de hidrogênio**, uma interação intermolecular forte. Resposta **A**.",
        {"B": "Interação hidrofóbica ocorre entre partes **apolares** (cadeias de carbono); os grupos —OH são polares.",
         "C": "Ponte dissulfeto (—S—S—) é uma ligação covalente entre enxofres de cisteínas em proteínas; não há enxofre envolvido.",
         "D": "Ligação metálica ocorre entre átomos de metais; sílica (SiO₂) e açúcares não são metais.",
         "E": "Ligação iônica exige íons de cargas opostas; o texto fala de grupos —OH neutros."},
        "O texto cita **—OH** dos dois lados. Que interação acontece entre grupos —OH?",
        [rec("ass108", "correta", "Plataforma Assaad"), rec("fapesp_nano", "analise", "Agência FAPESP")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Ligação de hidrogênio entre silanóis e lipopolissacarídeos"),
         cl(BIO, "Identidade dos seres vivos", "Vírus, procariontes e eucariontes", "Parede de bactérias Gram-negativas (lipopolissacarídeo)")],
        "**Objetivo:** identificar a interação intermolecular a partir dos grupos funcionais envolvidos.\n\n**O que facilita:** o texto nomeia os grupos hidroxil.\n\n**O que dificulta:** o contexto biológico (parede, lipopolissacarídeo) pode distrair; quem pensa em \"lipídio\" marca hidrofóbica (B).\n\n" + inep(108),
        "Mostre como gotas de água grudam em vidro limpo (sílica com —OH) e não em superfícies engorduradas; relacione com ligação de hidrogênio.",
        "Nanopartículas carregadoras de antibióticos são estudadas no Brasil (por exemplo, no CNPEM) como estratégia contra bactérias resistentes.",
        recp("ass108", "fapesp_nano", "antibiotico"),
        fontes(108, "https://agencia.fapesp.br/nanoparticula-aumenta-em-ate-10-vezes-a-eficiencia-de-antibiotico/32486")),
    "109": mc(
        "Na dessalinização, duas câmaras (água doce e água salgada) são separadas por uma **membrana semipermeável**. **Aplicando pressão** na câmara de água salgada, a água pura é forçada a passar para a câmara de água doce.\n\nA pergunta: como se chama o processo?",
        "Na **osmose** natural, a água atravessa a membrana do meio **menos** concentrado para o **mais** concentrado. Aqui ocorre o contrário: a pressão aplicada (maior que a pressão osmótica) empurra a água da solução salgada para a doce, e a membrana retém o sal. É a **osmose reversa**. Resposta **E**.",
        {"A": "Filtração retém partículas sólidas em suspensão; não remove sal dissolvido.",
         "B": "Adsorção é a retenção de substâncias na superfície de um sólido (como no carvão ativado); não usa membrana semipermeável sob pressão.",
         "C": "Destilação separa por evaporação e condensação, com aquecimento; o texto descreve pressão e membrana.",
         "D": "Troca iônica substitui íons da água por outros numa resina; não há membrana semipermeável."},
        "Osmose natural: água vai para o lado **mais** salgado. E quando a pressão a força para o lado oposto?",
        [rec("ass109", "correta", "Plataforma Assaad"), rec("prep_osmose", "dica", "Prepara Enem"), rec("ag_qui19ppl", "analise", "Projeto Agatha")],
        [cl(QUI, "Água", "Aspectos qualitativos das propriedades coligativas das soluções", "Osmose e pressão osmótica"),
         cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Dessalinização por osmose reversa")],
        "**Objetivo:** reconhecer a osmose reversa pela descrição do processo.\n\n**O que facilita:** os termos \"membrana semipermeável\" e \"pressão\".\n\n**O que dificulta:** quem associa dessalinização só à destilação marca C.\n\n" + inep(109),
        "Coloque uma rodela de batata em água com sal e outra em água pura para mostrar a osmose; depois explique como a pressão inverte o sentido.",
        "Usinas de dessalinização por osmose reversa abastecem cidades no Oriente Médio e, no Brasil, comunidades do semiárido com poços de água salobra.",
        recp("ass109", "prep_osmose", "ag_qui19ppl"),
        fontes(109)),
    "110": mc(
        "Um laudo mostrou que amostras de leite tinham **sacarose acima do permitido** (adição de açúcar, uma fraude).\n\nA pergunta: qual teste detecta essa irregularidade? (A) turbidez; (B) cor; (C) pH; (D) densidade; (E) condutividade.",
        "A sacarose se **dissolve** totalmente no leite e aumenta a **massa** de soluto por volume quase sem mudar o volume: a **densidade** do leite sobe acima do padrão. Por isso a medida da densidade (com termolactodensímetro) é usada para detectar adição de açúcar e outras fraudes. Resposta **D**.",
        {"A": "A sacarose dissolvida não deixa o leite mais turvo; a turbidez não muda de forma detectável.",
         "B": "A sacarose é incolor; a cor do leite não muda.",
         "C": "A sacarose é neutra: não altera o pH.",
         "E": "A sacarose não é eletrólito (não forma íons), então não altera a condutividade."},
        "O açúcar dissolvido não muda cor nem pH. Mas aumenta a massa... de quê por volume?",
        [rec("ass110", "correta", "Plataforma Assaad"), rec("qc110", "analise", "Qconcursos"), rec("ag_qui19ppl", "dica", "Projeto Agatha")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Propriedades de materiais", "Densidade como critério de controle de qualidade do leite"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química nos alimentos", "Fraude por adição de sacarose ao leite")],
        "**Objetivo:** escolher a propriedade física sensível a um soluto molecular neutro.\n\n**O que facilita:** eliminar o que a sacarose não altera (cor, pH, condutividade).\n\n**O que dificulta:** lembrar que a sacarose não é eletrólito (E) e que a densidade é um teste de rotina em laticínios.\n\n" + inep(110),
        "Compare a flutuação de um ovo em água pura e em água com bastante açúcar; relacione ao aumento de densidade.",
        "Casos de fraude no leite (adição de água, açúcar, soda ou formol) já motivaram operações de fiscalização no Brasil, e a densidade é um dos primeiros testes feitos.",
        recp("ass110", "qc110", "ag_qui19ppl"),
        fontes(110)),
}

salvar(PROVA, F)

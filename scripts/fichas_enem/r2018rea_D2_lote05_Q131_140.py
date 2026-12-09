#!/usr/bin/env python3
"""ENEM 2018, reaplicação/PPL, 2º dia (caderno 19, azul): fichas das questões 131 a 140."""
from base import cl, mc, novo, rec, recp, salvar
from r2018rea_D2_comum import inep

PROVA = "2018_reaplicacao_D2_CD19"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas da Plataforma Assaad com título "Questão N, caderno azul do ENEM PPL 2018" nas buscas desta sessão
ASS = {131: 23700, 132: 23702, 133: 23705, 134: 23704, 135: 23703,
       136: 23714, 137: 23713, 138: 23712, 139: 23711, 140: 23710}
ASS = {n: f"https://plataformaassaad.com.br/?p={p}" for n, p in ASS.items()}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

# resoluções do Projeto Agatha cujo título traz "enem 2018 ppl" e o início do enunciado
AG = {
    131: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/cinematica/09-enem-2018-ppl-ao-soltar-um-martelo-e-uma-pena-na-lua-em-1973-o-astronauta-david-scott-confirmou-que-ambos-atingiram.php",
    132: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/dinamica/09-enem-2018-ppl-para-que-se-faca-a-reciclagem-das-latas-de-aluminio-sao-necessarias-algumas-acoes-dentre-elas.php",
    135: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletricidade-1/14-enem-2018-ppl-baterias-de-litio-utilizadas-em-dispositivos-eletronicos-portateis-sao-constituidas-de-celulas.php",
}
for n, u in AG.items():
    novo(f"ag{n}", f"ENEM 2018 PPL, questão {n} (caderno azul): resolução do Projeto Agatha", u, "comentario")

novo("bv133", "Questão resolvida: concentração de cloro ativo (ENEM PPL 2018), Blog do Vestibular",
     "https://www.blogdovestibular.com/questoes/questao-resolvida-concentracao-cloro-ativo-enem.html", "comentario")
novo("bv136", "Questão resolvida sobre mediana (ENEM 2018 PPL), Blog do Vestibular",
     "https://www.blogdovestibular.com/questoes/questao-resolvida-sobre-mediana-enem-2018-ppl.html", "comentario")
novo("conama269", "Resolução Conama 269/2000: uso de dispersantes químicos em derrames de petróleo no mar",
     "https://assiste.icmbio.gov.br/cepsul/images/stories/legislacao/Resolucao/2000/res_conama_269_2000_regulamentadispersantesquimicosparacombateaosderramespetroleo.pdf", "dados")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG) if n in d) + extra


F = {
    "131": mc(
        "Em 1973, na Lua, o astronauta David Scott soltou ao mesmo tempo e da mesma altura um **martelo de 1,32 kg** e uma **pena de 30 g**; os dois chegaram juntos ao solo, como Galileu previra para quedas sem resistência do ar.\n\nA pergunta: durante a queda no vácuo, o que esses objetos têm de igual?",
        "Sem ar, a única força é o **peso** (P = m·g). Pela 2ª lei de Newton, a = P/m = m·g/m = **g**: a massa se cancela.\n\nPor isso, os dois caem com a **mesma aceleração** (a gravidade da Lua, cerca de 1,6 m/s²) e, saindo juntos do repouso, chegam juntos. Resposta **D**.",
        {"A": "Inércia é medida pela massa; o martelo tem massa 44 vezes maior que a pena, então suas inércias são diferentes.",
         "B": "Impulso do peso = m·g·Δt; com o mesmo tempo de queda, o impulso é proporcional à massa, então é maior no martelo.",
         "C": "Trabalho do peso = m·g·h; mesma altura, massas diferentes: trabalhos diferentes.",
         "E": "Energia potencial = m·g·h; também é maior no martelo, por ter mais massa."},
        "Das grandezas listadas, qual **não** depende da massa do corpo em queda livre?",
        [rec("ass131", "correta", "Plataforma Assaad"), rec("ag131", "analise", "Projeto Agatha")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "Queda livre: aceleração independente da massa"),
         cl(FIS, "A Mecânica e o funcionamento do Universo", "Aceleração gravitacional", "Gravidade na Lua e experimento de David Scott")],
        "**Objetivo:** reconhecer que, na queda livre, a aceleração não depende da massa, enquanto grandezas como impulso, trabalho e energia dependem.\n\n**O que facilita:** o texto já diz que os corpos chegam juntos.\n\n**O que dificulta:** as outras alternativas são grandezas físicas reais; é preciso verificar que cada uma depende da massa.\n\n" + inep(131),
        "Solte ao mesmo tempo uma folha de papel aberta e uma bola; depois amasse a folha e repita, mostrando o papel da resistência do ar.",
        "O vídeo original do experimento da missão Apollo 15 está disponível no acervo da Nasa; em 2014, a BBC repetiu a demonstração numa enorme câmara de vácuo na Terra.",
        recp("ass131", "ag131"),
        fontes(131)),
    "132": mc(
        "Na reciclagem de latas de alumínio: (1) as latas são separadas de outros materiais por **catação**; (2) uma máquina separa as leves das pesadas com um **jato de ar**; (3) objetos com ferro são retirados por **ação magnética**.\n\nA pergunta: o que essas três ações têm em comum?",
        "Nas três etapas, objetos são **deslocados** por uma **força**:\n\n1. a mão aplica força e move as latas;\n2. o jato de ar empurra as latas leves;\n3. o ímã atrai e desloca os objetos de ferro.\n\nForça aplicada com deslocamento na direção da força significa **realização de trabalho** (W = F·d·cos θ). Resposta **E**.",
        {"A": "Nenhuma das três ações exige aquecimento; a fusão do alumínio vem depois, fora dessas etapas.",
         "B": "Não há uso de energia luminosa em nenhuma das etapas.",
         "C": "Só a catação envolve ação humana direta; o jato de ar e o ímã são processos de máquinas.",
         "D": "A catação não envolve corrente elétrica, e o ímã pode ser permanente (sem corrente)."},
        "Em cada etapa, alguma coisa empurra ou puxa os objetos e os faz mudar de lugar. Que grandeza física descreve isso?",
        [rec("ass132", "correta", "Plataforma Assaad"), rec("ag132", "analise", "Projeto Agatha")],
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Trabalho de uma força em processos de separação de recicláveis"),
         cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Catação, ventilação e separação magnética")],
        "**Objetivo:** reconhecer o conceito físico de trabalho em situações cotidianas.\n\n**O que facilita:** as três ações envolvem claramente movimento de objetos.\n\n**O que dificulta:** C parece verdadeira se o aluno não perceber que as etapas 2 e 3 são feitas por máquinas.\n\n" + inep(132),
        "Monte uma mistura de clipes, bolinhas de papel e tampinhas e peça aos alunos que a separem por catação, sopro e ímã, identificando a força em cada caso.",
        "O Brasil recicla quase todas as latas de alumínio que consome, segundo a Abal e a Abralatas; a reciclagem usa cerca de 5% da energia necessária para produzir alumínio novo.",
        recp("ass132", "ag132"),
        fontes(132)),
    "133": mc(
        "Dois fornecedores de hipoclorito:\n- **balde** de 10 kg, com **65%** de cloro ativo, por **R$ 65,00**;\n- **bombona** de 50 kg, com **10%** de cloro ativo, por **R$ 20,00**.\n\nA pergunta: considerando só o preço por kg de cloro ativo, quanto se economiza em cada bombona de 50 kg?",
        "**1. Cloro ativo em cada embalagem:** balde: 10 × 0,65 = **6,5 kg**; bombona: 50 × 0,10 = **5 kg**.\n\n**2. Preço por kg de cloro ativo:** balde: 65 ÷ 6,5 = **R$ 10,00/kg**; bombona: 20 ÷ 5 = **R$ 4,00/kg**.\n\n**3. Economia na bombona:** os 5 kg custariam 5 × 10 = R$ 50,00 no balde, mas custam R$ 20,00: economia de **R$ 30,00** (ou 5 × (10 − 4)). Resposta **D**. (Contas conferidas em Python.)",
        {"A": "R$ 4,00 é o preço do kg de cloro ativo na bombona, não a economia (conferido).",
         "B": "R$ 6,00 é a economia por **kg** de cloro (10 − 4); falta multiplicar pelos 5 kg da bombona (conferido).",
         "C": "R$ 10,00 é o preço do kg de cloro ativo no balde (conferido).",
         "E": "R$ 45,00 = 65 − 20: comparou os preços das embalagens, que têm quantidades de cloro diferentes (conferido)."},
        "Ache quantos kg de cloro ativo há em cada embalagem e o preço de cada kg. Depois compare para os 5 kg da bombona.",
        [rec("ass133", "correta", "Plataforma Assaad"), rec("bv133", "analise", "Blog do Vestibular")],
        [cl(QUI, "Água", "Concentração das soluções", "Teor de cloro ativo (porcentagem em massa) e custo"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Preço por unidade de princípio ativo")],
        "**Objetivo:** usar porcentagem em massa para comparar custos.\n\n**O que facilita:** os valores dão números redondos (R$ 10 e R$ 4 por kg).\n\n**O que dificulta:** a pergunta é a economia **por bombona**, não por kg; parar no meio dá B (R$ 6,00), conferido.\n\n" + inep(133),
        "Leve rótulos de água sanitária e cloro granulado de piscina e peça aos alunos que calculem o preço do kg de cloro ativo de cada um.",
        "A água sanitária vendida no Brasil deve ter entre 2,0% e 2,5% de cloro ativo, segundo a Anvisa; produtos mais concentrados são de uso profissional.",
        recp("ass133", "bv133"),
        fontes(133, "https://www.blogdovestibular.com/questoes/questao-resolvida-concentracao-cloro-ativo-enem.html")),
    "134": mc(
        "Em vazamentos de óleo no mar, **dispersantes** reduzem a tensão superficial do petróleo e permitem que a mancha se quebre em gotículas microscópicas. Um estudante quer reproduzir o efeito com água e gotas de óleo de soja, tendo à disposição: azeite, vinagre, detergente, água sanitária e sal.\n\nA pergunta: qual material provoca ação semelhante?",
        "O dispersante age como um **tensoativo** (surfactante): suas moléculas têm uma parte **apolar** (que interage com o óleo) e uma **polar** (que interage com a água). Elas envolvem o óleo e formam gotículas que se espalham na água.\n\nEntre os materiais da lista, o **detergente** é exatamente um tensoativo. Resposta **C**.",
        {"A": "O azeite é outro óleo; só aumentaria a quantidade de gordura.",
         "B": "O vinagre é uma solução diluída de ácido acético, polar; não tem a parte apolar para envolver o óleo.",
         "D": "A água sanitária (hipoclorito) é oxidante e desinfetante; não tem estrutura de tensoativo.",
         "E": "O sal se dissolve na água e não interage com o óleo; não reduz a tensão superficial entre eles."},
        "Qual produto da cozinha tira gordura do prato porque \"gosta\" ao mesmo tempo de água e de óleo?",
        [rec("ass134", "correta", "Plataforma Assaad"), rec("conama269", "analise", "Conama")],
        [cl(QUI, "Compostos de Carbono", "Óleos e gorduras, sabões e detergentes sintéticos", "Detergente como tensoativo: dispersão de óleo em água"),
         cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Moléculas anfifílicas e tensão superficial")],
        "**Objetivo:** reconhecer a ação de tensoativos e relacioná-la aos dispersantes de petróleo.\n\n**O que facilita:** detergente é o único produto de limpeza de gordura da lista.\n\n**O que dificulta:** água sanitária também é produto de limpeza; o aluno precisa diferenciar desinfetante de tensoativo.\n\n" + inep(134),
        "Ponha óleo num copo de água, agite e observe a separação; repita com gotas de detergente e compare.",
        "O uso de dispersantes no mar brasileiro é regulado pela Resolução Conama 269/2000: eles reduzem a mancha na superfície, mas o óleo disperso continua na água e pode atingir organismos marinhos.",
        recp("ass134", "conama269"),
        fontes(134, "https://assiste.icmbio.gov.br/cepsul/images/stories/legislacao/Resolucao/2000/res_conama_269_2000_regulamentadispersantesquimicosparacombateaosderramespetroleo.pdf")),
    "135": mc(
        "Baterias de notebook usam células de lítio de **3,6 V**. Com **12 células**, fabricam-se baterias de **10,8 V** ou **14,4 V**. A capacidade de carga é dada em mAh.\n\nA pergunta: qual das duas baterias tem maior capacidade de carga?",
        "- **Em série**, as tensões se somam: 10,8 V = **3** células em série; 14,4 V = **4** células em série.\n- **Em paralelo**, as capacidades (mAh) se somam.\n\nCom 12 células: a de 10,8 V forma 12 ÷ 3 = **4 conjuntos em paralelo** (capacidade de 4 células); a de 14,4 V forma 12 ÷ 4 = **3 conjuntos** (capacidade de 3 células).\n\nA de **10,8 V** tem maior capacidade, com 4 conjuntos de 3 células em série ligados em paralelo. Resposta **A**.",
        {"B": "A de 14,4 V tem só 3 conjuntos em paralelo; capacidade menor.",
         "C": "Além de escolher a bateria errada, descreve conjuntos em paralelo ligados em série: 3 conjuntos em série de 4 células em paralelo dariam 3 × 3,6 = 10,8 V, não 14,4 V.",
         "D": "Acerta a bateria, mas a montagem está invertida: 4 conjuntos em série dariam 14,4 V, não 10,8 V.",
         "E": "Tudo em série (12 células) daria 43,2 V e capacidade de uma célula só; a descrição não fecha."},
        "Série soma tensão; paralelo soma capacidade. Quantos conjuntos em paralelo cabem em cada bateria?",
        [rec("ass135", "correta", "Plataforma Assaad"), rec("ag135", "analise", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Associação de pilhas em série e em paralelo: tensão e capacidade"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Carga elétrica e corrente elétrica", "Capacidade de carga em mAh")],
        "**Objetivo:** aplicar as regras de associação de geradores (série soma tensão; paralelo soma capacidade).\n\n**O que facilita:** as tensões são múltiplos exatos de 3,6 V.\n\n**O que dificulta:** as alternativas misturam \"série\" e \"paralelo\" na descrição; D e A escolhem a mesma bateria, mas só A descreve a montagem certa.\n\n" + inep(135),
        "Use pilhas AA em suportes para montar associações em série e em paralelo, medir a tensão com multímetro e comparar quanto tempo um LED fica aceso.",
        "Os pacotes de bateria de carros elétricos usam centenas ou milhares de células combinadas em série (para alta tensão) e em paralelo (para grande capacidade).",
        recp("ass135", "ag135"),
        fontes(135)),
    "136": mc(
        "O IMC é massa ÷ altura². O gráfico mostra o IMC de uma pessoa mês a mês em 2011: jan 29,5; fev 27,7; mar 27,1; abr 27,4; mai 28,3; jun 28,6; jul 27,7; ago 27,4; set 26,5; out 26,2; nov 27,1; dez 27,4.\n\nA pergunta: qual é a **mediana** desses valores mensais?",
        "**1. Ordene os 12 valores:** 26,2; 26,5; 27,1; 27,1; 27,4; **27,4**; **27,4**; 27,7; 27,7; 28,3; 28,6; 29,5.\n\n**2. Com 12 valores (par), a mediana é a média dos dois centrais (6º e 7º):** (27,4 + 27,4) ÷ 2 = **27,40**. Resposta **A**. (Conferido em Python.)",
        {"B": "27,55 = (27,4 + 27,7) ÷ 2: é a mediana dos valores **sem repetição** (26,2; 26,5; 27,1; 27,4; 27,7; 28,3; 28,6; 29,5), como se cada IMC contasse uma vez só (conferido). A média dos 12 valores, 27,575, também fica perto, mas não é igual.",
         "C": "27,70 é a média do 8º e do 9º valores ordenados (ou o próprio valor que aparece em fevereiro e julho); não reproduzi um erro natural que leve a ele. Não é a posição central da lista ordenada.",
         "D": "28,15 = (28,6 + 27,7) ÷ 2: tomou os valores de junho e julho (6º e 7º meses) **sem ordenar** (conferido).",
         "E": "28,45 = (28,3 + 28,6) ÷ 2: valores de maio e junho, também sem ordenar e com a posição errada (conferido)."},
        "Leia os 12 valores, **coloque em ordem** e faça a média dos dois do meio.",
        [rec("ass136", "correta", "Plataforma Assaad"), rec("bv136", "analise", "Blog do Vestibular")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Mediana de 12 valores lidos em gráfico de linhas"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de linhas")],
        "**Objetivo:** ler valores num gráfico de linhas e calcular a mediana de um conjunto par.\n\n**O que facilita:** os valores caem exatamente nas linhas de grade.\n\n**O que dificulta:** é preciso ler 12 pontos e **ordenar** antes de achar o centro; usar os meses do meio sem ordenar dá D (28,15), conferido. A expressão \"variação mensal\" também pode confundir, levando a calcular diferenças entre meses (cuja mediana, −0,3, não está nas alternativas).\n\n" + inep(136),
        "Peça aos alunos que registrem a temperatura máxima de 12 dias, ordenem e calculem média, moda e mediana, discutindo qual representa melhor o período.",
        "Segundo o Ministério da Saúde (Vigitel), mais da metade dos adultos brasileiros tem excesso de peso pelo critério do IMC.",
        recp("ass136", "bv136"),
        fontes(136)),
    "137": mc(
        "Um carro com **50 L** no tanque roda até esgotar o combustível. O gráfico é uma reta que liga (0 km; 50 L) a (500 km; 0 L), passando por (100; 40), (200; 30)...\n\nA pergunta: qual expressão relaciona o combustível y (litros) e a distância x (km)?",
        "A reta tem a forma y = a·x + b.\n\n- **b** (valor de y quando x = 0) = **50**.\n- **a** (inclinação) = (0 − 50) ÷ (500 − 0) = **−1/10** (o carro gasta 1 L a cada 10 km).\n\nLogo, y = −x/10 + 50. Resposta **B**.",
        {"A": "y = −10x + 500 troca os papéis de x e y (é a reta com o combustível no eixo x); com x = 100 km daria y = −500 L.",
         "C": "Inclinação certa, mas o coeficiente linear 500 é o ponto onde a reta corta o eixo x, não o eixo y; em x = 0 daria 500 L.",
         "D": "Inclinação positiva: o combustível aumentaria com a distância, o oposto do gráfico.",
         "E": "Inclinação positiva e coeficiente linear trocado: em x = 0 daria 500 L e cresceria."},
        "Onde a reta corta o eixo y? Quanto y cai a cada 100 km?",
        [rec("ass137", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim a partir do gráfico: coeficientes angular e linear"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "retas", "Equação da reta por dois pontos")],
        "**Objetivo:** obter a lei de uma função afim a partir do gráfico.\n\n**O que facilita:** os pontos marcados têm valores redondos.\n\n**O que dificulta:** confundir os interceptos com os eixos (A e C) ou esquecer o sinal negativo (D e E). Teste rápido: substituir x = 0 e x = 500 em cada alternativa.\n\n" + inep(137),
        "Peça aos alunos que anotem o hodômetro e os litros abastecidos de um carro da família e montem a reta combustível × distância.",
        "O Programa Brasileiro de Etiquetagem Veicular (Inmetro) informa o consumo em km/L dos carros novos, justamente a inclinação dessa reta.",
        recp("ass137"),
        fontes(137)),
    "138": mc(
        "A resistência elétrica **R** de um condutor homogêneo é **inversamente proporcional** à área **S** da sua seção transversal. As alternativas mostram cinco gráficos de R × S: (A) reta decrescente que corta os dois eixos; (B) curva que cai e corta o eixo S; (C) curva decrescente que se aproxima dos dois eixos sem tocá-los; (D) reta crescente pela origem; (E) curva decrescente que parte de um valor finito no eixo R.\n\nA pergunta: qual gráfico representa R em função de S?",
        "Inversamente proporcional significa **R = k/S** (o produto R·S é constante). O gráfico é uma **hipérbole**:\n\n- quando S aumenta, R diminui, mas **nunca chega a zero**;\n- quando S tende a zero, R cresce sem limite.\n\nA curva que se aproxima dos dois eixos sem tocá-los é a **C**.",
        {"A": "Reta decrescente é uma relação afim, não inversa: R chegaria a zero para uma área finita, o que não ocorre com R = k/S.",
         "B": "A curva corta o eixo S: R seria zero para uma área finita, impossível em R = k/S.",
         "D": "Reta crescente pela origem é proporcionalidade **direta**; R aumentaria com a área.",
         "E": "Parece uma hipérbole, mas parte de um valor finito no eixo R (S = 0); em R = k/S, R cresce sem limite quando S tende a zero. É o formato de uma exponencial decrescente."},
        "Se R·S é constante, o que acontece com R quando S fica muito pequeno? E quando S fica muito grande?",
        [rec("ass138", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Gráfico de grandezas inversamente proporcionais (hipérbole)"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Resistência elétrica e resistividade", "Segunda lei de Ohm: R inversamente proporcional à área")],
        "**Objetivo:** reconhecer o gráfico de uma relação inversamente proporcional.\n\n**O que facilita:** A, B e D são claramente diferentes de uma hipérbole.\n\n**O que dificulta:** E é muito parecida com C; a diferença está no comportamento perto de S = 0 (E corta o eixo R).\n\n" + inep(138),
        "Monte uma tabela com R·S = 12 (S = 1, 2, 3, 4, 6, 12) e peça que os alunos marquem os pontos e liguem; depois testem S = 0,5 e S = 0,1.",
        "Por isso chuveiros potentes exigem fios mais grossos (maior área, menor resistência e menor aquecimento do fio).",
        recp("ass138"),
        fontes(138)),
    "139": mc(
        "As figuras de duração musical seguem a ordem semibreve, mínima, semínima, colcheia, semicolcheia, fusa e semifusa; cada uma dura **metade** da anterior. A semibreve vale **1 unidade**.\n\nA pergunta: qual é a sequência das durações de mínima, semínima, colcheia, semicolcheia, fusa e semifusa?",
        "Cada figura vale metade da anterior, a partir de 1:\n\n- mínima = 1/2\n- semínima = 1/4\n- colcheia = 1/8\n- semicolcheia = 1/16\n- fusa = 1/32\n- semifusa = 1/64\n\nÉ uma progressão geométrica de razão 1/2. Resposta **E**.",
        {"A": "2, 4, 8, ... dá a **quantidade** de cada figura que cabe numa semibreve, não a duração de cada uma.",
         "B": "Também conta quantidades (e ainda começa em 1, que é a semibreve), não durações.",
         "C": "Começa em 1, que é a duração da semibreve, e não da mínima: está deslocada uma posição.",
         "D": "1/2, 3/4, 7/8... são somas acumuladas (1/2 + 1/4, 1/2 + 1/4 + 1/8...), não a duração de cada figura."},
        "A semibreve vale 1. A mínima vale metade disso. E a seguinte?",
        [rec("ass139", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressão geométrica de razão 1/2 nas figuras musicais"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Frações e metades sucessivas")],
        "**Objetivo:** construir uma sequência (PG) a partir de uma regra verbal.\n\n**O que facilita:** a regra \"metade da anterior\" é direta.\n\n**O que dificulta:** confundir duração com quantidade (A e B) ou começar a sequência pela semibreve (C).\n\n" + inep(139),
        "Com um metrônomo ou palmas, faça a turma executar semibreve, mínimas e semínimas para \"ouvir\" a metade do tempo.",
        "Aplicativos de música e editores de partitura usam essas frações para sincronizar instrumentos digitais (MIDI).",
        recp("ass139"),
        fontes(139)),
    "140": mc(
        "Um coração está no plano com a ponta (ponto **A**) voltada para baixo, logo acima do eixo x, e o corpo do coração para cima. Ele sofre, nessa ordem: (1) reflexão no eixo x; (2) rotação de 90° anti-horária em torno de A; (3) reflexão no eixo y; (4) rotação de 45° horária em torno de A; (5) reflexão no eixo x. As alternativas mostram o coração em várias posições, com o rótulo \"A\" na ponta.\n\nA pergunta: qual é a posição final?",
        "Acompanhe a direção **de A para o corpo do coração** (no início, \"para cima\"):\n\n1. Reflexão no eixo x: para cima → **para baixo**.\n2. Rotação de 90° anti-horária: para baixo → **para a direita**.\n3. Reflexão no eixo y: para a direita → **para a esquerda**.\n4. Rotação de 45° horária: para a esquerda → **para cima e para a esquerda** (diagonal).\n5. Reflexão no eixo x: para cima e esquerda → **para baixo e para a esquerda**.\n\nNo fim, o ponto A fica no **alto, à direita**, e o coração se estende para baixo e para a esquerda. Houve três reflexões (número ímpar), por isso o rótulo \"A\" aparece espelhado. Essa é a figura **C**.",
        {"A": "O coração se estende para cima e para a direita de A: corresponde a errar o sentido de uma das reflexões ou rotações.",
         "B": "A fica no alto à esquerda e o coração vai para baixo e para a direita: é a imagem espelhada da resposta (sobra ou falta uma reflexão no eixo y).",
         "D": "A fica embaixo à direita e o coração vai para cima e para a esquerda: falta a última reflexão no eixo x.",
         "E": "O coração está na horizontal (ponta para a direita): ignora a rotação de 45°."},
        "Siga só uma seta: a direção que vai da ponta A até o meio do coração. Aplique cada transformação a essa seta.",
        [rec("ass140", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "simetrias de figuras planas ou espaciais", "Composição de reflexões e rotações (isometrias)"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Reflexão em relação aos eixos coordenados")],
        "**Objetivo:** compor isometrias (reflexões e rotações) e prever a posição final de uma figura.\n\n**O que facilita:** o coração é simétrico, então basta seguir a direção da ponta.\n\n**O que dificulta:** são cinco passos e os sentidos horário/anti-horário se confundem facilmente; um erro em qualquer etapa leva a outra alternativa. O detalhe do \"A\" espelhado confere o número ímpar de reflexões.\n\n" + inep(140),
        "Recorte um coração de papel com a ponta marcada e peça que os alunos executem as cinco transformações sobre um plano cartesiano desenhado no caderno.",
        "Programas de desenho e de jogos usam matrizes de rotação e reflexão para girar e espelhar objetos na tela.",
        recp("ass140"),
        fontes(140)),
}

salvar(PROVA, F)

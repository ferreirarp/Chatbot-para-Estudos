#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 131 a 141 (a 135 já estava feita)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D2_CD7"
QUI, FIS, MAT = "Química", "Física", "Matemática"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2025/enem-dia-2-16-11-2025-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2025"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2025/segundo-dia/{s}/"
W = "https://pt.wikipedia.org/wiki/"

for n in (131, 133, 134, 138, 139, 141):
    novo(f"pol{n}", f"Resolução da questão {n} (caderno azul, Poliedro)", POL.format(n=n), "comentario")
D = {
    131: "massa-de-aluminio-em-quilograma-estimada-pela-engenheira-e-mais-proxima-de",
    133: "na-utilizacao-desse-dispositivo-retencao-oleo-ocorre",
    134: "ponto-de-vista-das-interacoes-quimicas-qual-desses-hormonios-apresenta-maior-solubilidade-em",
    136: "uma-pessoa-pretende-instalar-um-kit-de-gas-natural-veicular",
    137: "segundo-os-dados-infografico-ao-se-escolher-aleatoriamente-um-internauta-brasileiro",
    138: "figura-que-apresenta-projecoes-ortogonais-desse-cubo-sobre-os-tres-planos-coordenados",
    139: "nessas-condicoes-quantidade-minima-necessaria-de-policiais-serem-alocados",
    140: "em-um-laboratorio-um-recipiente-contem-10-litros-de-uma-solucao",
    141: "utilizando-o-mesmo-caminhao-da-entrega-anterior-qual-e-o-volume-minimo-de-gasolina",
}
for n, s in D.items():
    novo(f"des{n}", f"Questão {n} comentada (Descomplica)", DES.format(s=s), "comentario")
novo("mem132", "Resolução passo a passo da questão 132 (caderno azul)", "https://www.memorizevestibular.com/blog/questoes/enem-2025/dia-2-questao-132", "comentario")
novo("apr132", "Questão 132 resolvida (Aprova Total)", "https://aprovatotal.com.br/?p=61293", "comentario")
novo("apr133", "Questão 133 resolvida, com análise das alternativas (Aprova Total)", "https://aprovatotal.com.br/?p=61123", "comentario")
novo("apr140", "Questão 140 resolvida (Aprova Total)", "https://aprovatotal.com.br/?p=61379", "comentario")
novo("assaad140", "Questão da solução 99,95% resolvida (Plataforma Assaad; nº 137 no caderno amarelo)", "https://plataformaassaad.com.br/questao-137-caderno-amarelo-enem-2025-dia-2/", "comentario")
novo("cnn_anuladas", "Saiba quais são as três questões anuladas no Enem 2025 (CNN Brasil)", "https://www.cnnbrasil.com.br/educacao/saiba-quais-sao-as-tres-questoes-anuladas-no-enem-2025/", "artigo")
novo("cnn_relembre", "Enem: relembre as três questões anuladas na prova de 2025 (CNN Brasil)", "https://www.cnnbrasil.com.br/educacao/enem-relembre-as-tres-questoes-anuladas-na-prova-de-2025/", "artigo")
novo("tm_projecao", "Exercícios sobre projeção ortogonal (Toda Matéria)", "https://www.todamateria.com.br/exercicios-sobre-projecao-ortogonal/", "artigo")
novo("niobio", "Nióbio", W + "Ni%C3%B3bio", "wikipedia")
novo("reagente_limitante", "Reagente limitante", W + "Reagente_limitante", "wikipedia")
novo("intensidade_ac", "Intensidade (acústica) e decibel", W + "Intensidade_(ac%C3%BAstica)", "wikipedia")
novo("poluicao_sonora", "Efeitos da poluição sonora na saúde", W + "Efeitos_da_polui%C3%A7%C3%A3o_sonora_na_sa%C3%BAde", "wikipedia")
novo("polaridade", "Polaridade (química)", W + "Mol%C3%A9cula_polar", "wikipedia")
novo("emulsao", "Emulsão (tensoativos na interface óleo-água)", W + "Emuls%C3%A3o", "wikipedia")
novo("hidrossolubilidade", "Hidrossolubilidade", W + "Hidrossolubilidade", "wikipedia")
novo("prob_cond", "Probabilidade condicionada", W + "Probabilidade_condicionada", "wikipedia")
novo("perimetro", "Perímetro (inclui o comprimento da circunferência)", W + "Per%C3%ADmetro", "wikipedia")

ANUL = ("**Questão anulada.** O INEP anulou este item. Segundo a CNN Brasil e o jornal O Povo, as anuladas do caderno azul do 2º dia "
        "foram a 123, a 132 e a 174; a imprensa relatou que o motivo informado foi a semelhança com itens que já tinham aparecido "
        "antes da prova. Questão anulada não conta na nota de ninguém, mas o conteúdo continua bom para estudo.")

F = {
    "131": mc(
        "O nióbio (93 g/mol) é produzido pela **redução aluminotérmica**:\n\n3 Nb₂O₅ + 10 Al → 6 Nb + 5 Al₂O₃\n\nUsa-se **10% de alumínio a mais** do que a quantidade estequiométrica. Al = 27 g/mol; rendimento de 100%.\n\nA pergunta: quanto alumínio é preciso para produzir **9,3 kg de nióbio**?",
        "**1. Mols de nióbio:** 9 300 g ÷ 93 g/mol = **100 mol**.\n\n**2. Proporção da equação:** 10 Al para 6 Nb → Al = 100 × 10/6 ≈ **166,7 mol**.\n\n**3. Massa estequiométrica:** 166,7 × 27 ≈ **4 500 g = 4,5 kg**.\n\n**4. Excesso de 10%:** 4,5 × 1,10 = **4,95 kg ≈ 5,0 kg**. Resposta **E**.",
        {"A": "2,7 kg corresponde a 100 mol de Al, como se a proporção fosse 1 : 1 com o nióbio.",
         "B": "3,0 kg corresponde a aplicar a proporção ao contrário (6 Al para 10 Nb) e somar o excesso.",
         "C": "4,1 kg vem de **descontar** 10% em vez de acrescentar (4,5 × 0,9).",
         "D": "4,5 kg é a quantidade estequiométrica exata, sem o **excesso de 10%** pedido."},
        "Faça a estequiometria normal e só **no fim** aplique o excesso: \"10% a mais\" = multiplicar por 1,10.",
        [rec("niobio", "dica"), rec("reagente_limitante", "correta"), rec("pol131", "analise", "Poliedro"), rec("des131", "D", "Descomplica")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Massa de alumínio com 10% de excesso na aluminotermia"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Mineração e Metalurgia", "Produção de nióbio por redução aluminotérmica")],
        "**Objetivo:** fazer um cálculo estequiométrico com reagente em excesso.\n\n**O que facilita:** 9,3 kg dá exatamente 100 mol de nióbio.\n\n**O que dificulta:** a proporção 10 : 6 (fácil de inverter) e o excesso aplicado no final; a alternativa D (sem o excesso) é a armadilha principal. Foi uma das mais difíceis da prova.\n\n**Dados do INEP:** habilidade H26; dificílima.",
        "Peça que os alunos montem uma tabela com três linhas (proporção, mols, massas) antes de qualquer conta. Discuta por que a indústria usa reagente em excesso: garantir que o mais caro ou mais importante (o óxido de nióbio) reaja por completo.",
        "O Brasil concentra a maior parte da produção mundial de nióbio, principalmente em Araxá (MG). O metal é usado em aços de alta resistência para carros, gasodutos e turbinas, e em ímãs supercondutores de aparelhos de ressonância magnética.",
        recp("niobio", "reagente_limitante"),
        (POL.format(n=131), DES.format(s=D[131]))),
    "132": mc(
        "O nível sonoro em decibel é dado por **β = 10 · log (I / I₀)**. Uma pessoa gritando \"gol\" produz, no centro do estádio, **100 dB** em média. A questão pede o nível estimado para **10 000 pessoas** gritando ao mesmo tempo.\n\nA pergunta: qual é esse nível?",
        ANUL + "\n\n**Raciocínio esperado:** 10 000 pessoas produzem uma intensidade **10 000 vezes** maior (as intensidades se somam, os decibéis não). Pela propriedade do logaritmo:\n\nβ = 10 · log(10 000 · I/I₀) = 10 · log(10⁴) + 10 · log(I/I₀) = 40 + 100 = **140 dB**.\n\nOs sites de resolução apontaram a alternativa **C**.",
        {"A": "60 dB seria menos que uma pessoa sozinha; não faz sentido somar fontes e obter som mais baixo.",
         "B": "104 dB vem de somar só o expoente (4) aos 100 dB, esquecendo o fator 10 da fórmula.",
         "C": "Esta é a resposta esperada: 100 dB + 10 · log(10 000) = 140 dB.",
         "D": "400 dB aparece quando se multiplica 100 por 4, como se o decibel fosse proporcional ao logaritmo do número de pessoas.",
         "E": "800 dB não corresponde a nenhuma conta coerente com a fórmula; decibéis de fontes diferentes não se multiplicam assim."},
        "Decibel é escala **logarítmica**: multiplicar a intensidade por 10 soma **10 dB**; por 100 soma 20 dB; por 10 000 soma **40 dB**.",
        [rec("intensidade_ac", "correta"), rec("poluicao_sonora", "dica"), rec("mem132", "analise", "Memorize Vestibular"), rec("cnn_relembre", "enunciado", "CNN Brasil"), rec("apr132", "B", "Aprova Total")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Nível sonoro em decibel: soma de intensidades de várias fontes"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Propriedade log(a·b) = log a + log b")],
        ANUL + "\n\n**Objetivo do item:** aplicar a definição logarítmica de nível sonoro a várias fontes iguais.\n\n**O que dificultaria:** a ideia de \"somar decibéis\" leva a valores absurdos (D, E).\n\n**Dados do INEP:** habilidade H1 informada; sem nível de dificuldade (item anulado).",
        "Mesmo anulada, a questão é ótima para trabalhar logaritmos: monte uma tabela \"número de pessoas × aumento em dB\" (1 → 0; 10 → 10; 100 → 20; 1 000 → 30; 10 000 → 40). Discuta por que um estádio não fica 10 000 vezes \"mais alto\" para o ouvido.",
        "Torcidas já registraram níveis acima de 130 dB em estádios. A exposição prolongada a sons acima de 85 dB pode causar perda auditiva; por isso trabalhadores de estádios e shows usam protetores.",
        recp("intensidade_ac", "poluicao_sonora"),
        ("https://www.memorizevestibular.com/blog/questoes/enem-2025/dia-2-questao-132", "https://aprovatotal.com.br/?p=61293", "https://www.cnnbrasil.com.br/educacao/enem-relembre-as-tres-questoes-anuladas-na-prova-de-2025/", "https://www.cnnbrasil.com.br/educacao/saiba-quais-sao-as-tres-questoes-anuladas-no-enem-2025/")),
    "133": mc(
        "Pesquisadores criaram um **filtro que separa óleo e água**, montado sobre uma malha de aço com camadas (de baixo para cima): polímero com carga positiva, nanopartículas de **sílica**, o mesmo polímero e, por cima, um **surfactante** cheio de átomos de **flúor** (cadeias C–F, como as do teflon), com uma ponta negativa presa ao polímero.\n\nA pergunta: onde o óleo fica retido?",
        "O óleo chega primeiro à camada de **cima**, o surfactante fluorado. Cadeias cheias de flúor **repelem o óleo** (o artigo citado fala em superfície \"superoleofóbica\"). A água, por outro lado, consegue atravessar as camadas e a malha. Assim, o óleo **não passa** do surfactante: é ali que ele fica barrado. Resposta **A**.",
        {"B": "A camada superior de polímero fica **abaixo** do surfactante; o óleo é barrado antes de chegar a ela.",
         "C": "A sílica é bem polar (hidrofílica); ela ajuda a deixar a superfície rugosa e a passar água, não a segurar óleo.",
         "D": "A camada inferior de polímero só serve para prender a sílica à malha; o óleo não chega até ela.",
         "E": "A malha de aço é o **suporte mecânico** do filtro; sozinha, deixaria passar óleo e água."},
        "Em filtros em camadas, pergunte: **qual camada o líquido encontra primeiro** e qual a afinidade dela com esse líquido?",
        [rec("emulsao", "dica"), rec("des133", "correta", "Descomplica"), rec("apr133", "C", "Aprova Total"), rec("pol133", "analise", "Poliedro")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Relação entre estruturas, propriedade e aplicação das substâncias", "Superfície superoleofóbica: surfactante fluorado repele óleo"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição e tratamento de água", "Separação óleo-água em derramamentos")],
        "**Objetivo:** relacionar a estrutura das camadas de um filtro à função de separar óleo e água.\n\n**O que facilita:** o esquema mostra claramente a ordem das camadas.\n\n**O que dificulta:** \"surfactante\" costuma ser associado a detergente (que **mistura** óleo e água), o que confunde; e o aluno precisa interpretar o papel do flúor sem que o texto explique. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H17; dificílima.",
        "Compare uma frigideira antiaderente (teflon, com flúor) e uma comum: pingue óleo e água nas duas e observe as gotas. Use a observação para explicar por que superfícies fluoradas repelem tanto água quanto óleo, e por que neste filtro a água ainda passa (poros + camadas polares embaixo).",
        "Derramamentos de óleo, como o que atingiu o litoral do Nordeste em 2019, mostraram a falta de métodos rápidos de limpeza. Filtros e esponjas que absorvem ou barram só o óleo são pesquisados para recolher o produto sem gerar tanto resíduo.",
        recp("emulsao", "polaridade"),
        (DES.format(s=D[133]), "https://aprovatotal.com.br/?p=61123", POL.format(n=133))),
    "134": mc(
        "Hormônios sexuais têm aparecido em concentrações crescentes na água e no solo, com riscos para pessoas e animais. Eles são de **baixa polaridade** e pouco solúveis em água, e a solubilidade **depende dos grupos** presentes. As estruturas mostram: **estradiol** (2 OH), **estriol** (3 OH), **estrona** (1 OH e uma cetona), **novestrol** (2 OH e uma tripla ligação) e **noretindrona** (1 OH e uma cetona).\n\nA pergunta: qual é o mais solúvel em água?",
        "A água dissolve bem substâncias com as quais faz **ligações de hidrogênio**. Os grupos **–OH** (hidroxila) fazem exatamente isso. O esqueleto de quatro anéis é igual (apolar) em todos; a diferença está nos grupos polares. O **estriol** tem **três –OH**, o maior número entre os cinco: mais pontos de ligação com a água, maior solubilidade. Resposta **B**.",
        {"A": "O estradiol tem dois –OH, um a menos que o estriol.",
         "C": "A estrona tem um –OH e uma carbonila (C=O); a carbonila só recebe ligação de hidrogênio, não doa. É menos solúvel que o estriol.",
         "D": "O novestrol tem dois –OH e ainda uma tripla ligação com hidrogênio terminal, que é apolar.",
         "E": "A noretindrona tem um –OH e uma cetona; é das menos polares do grupo."},
        "Mesmo esqueleto? Então ganha quem tem **mais grupos que fazem ligação de hidrogênio** (–OH, –NH, –COOH).",
        [rec("hidrossolubilidade", "correta"), rec("polaridade", "dica"), rec("des134", "analise", "Descomplica"), rec("pol134", "C", "Poliedro")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Ligações de hidrogênio e solubilidade de hormônios esteroides"),
         cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Álcool, fenol e cetona em estrogênios"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Hormônios como contaminantes da água")],
        "**Objetivo:** comparar solubilidade em água a partir dos grupos funcionais.\n\n**O que facilita:** basta contar as hidroxilas.\n\n**O que dificulta:** as estruturas são grandes e parecidas; o aluno precisa saber olhar só para as diferenças.\n\n**Dados do INEP:** H12; difícil.",
        "Peça que os alunos circulem com caneta colorida os grupos polares de cada estrutura e contem. Depois compare com álcoois simples: metanol, etanol e glicerol (três OH, muito solúvel) seguem a mesma lógica.",
        "Estrogênios de pílulas anticoncepcionais e de criações animais chegam aos rios pelo esgoto e não são totalmente removidos nas estações de tratamento convencionais. Estudos associam esses \"contaminantes emergentes\" à feminização de peixes.",
        recp("hidrossolubilidade", "polaridade"),
        (DES.format(s=D[134]), POL.format(n=134))),
    "136": mc(
        "Uma pessoa vai instalar **GNV** no carro. Há cilindros de **10, 14, 17, 21 e 25 m³**; o preço é proporcional à capacidade. O carro roda **30 km por dia, 7 dias por semana**, e gasta **1 m³ a cada 13 km**. Ela quer o cilindro **mais barato** que permita **um só abastecimento por semana**.\n\nA pergunta: qual capacidade ela vai escolher?",
        "**1. Distância por semana:** 30 × 7 = **210 km**.\n\n**2. Gás necessário:** 210 ÷ 13 ≈ **16,2 m³**.\n\n**3. Escolha:** o cilindro precisa ter **pelo menos** 16,2 m³. O menor que serve (e, portanto, o mais barato) é o de **17 m³**. Resposta **C**.",
        {"A": "10 m³ só daria para cerca de 130 km, menos de uma semana.",
         "B": "14 m³ é o mais próximo \"para baixo\" de 16,2, mas acabaria antes do fim da semana (cerca de 182 km).",
         "D": "21 m³ serve, mas é mais caro que o de 17 m³, que também atende.",
         "E": "25 m³ também serve, mas é o mais caro de todos."},
        "Quando a conta não dá exata e o objeto precisa **caber tudo**, arredonde **para cima** até a primeira opção que atende.",
        [rec("des136", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Consumo de GNV: km por m³ e escolha da capacidade mínima"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Menor valor que satisfaz uma condição")],
        "**Objetivo:** resolver um problema de proporção e escolher a opção mínima que atende a uma condição.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** quase nada; o erro mais comum é arredondar 16,2 para baixo (14).\n\n**Dados do INEP:** MT H4; fácil.",
        "Peça que os alunos refaçam a conta com o consumo do carro da família (km por litro) e calculem quantos litros seriam necessários por semana. Compare o custo com GNV, etanol e gasolina.",
        "O GNV é usado principalmente por taxistas e motoristas de aplicativo, por ser mais barato por quilômetro. A instalação exige inspeção e certificação, por questões de segurança.",
        (),
        (DES.format(s=D[136]),)),
    "137": mc(
        "O infográfico diz:\n- **90%** dos internautas brasileiros acessam redes sociais;\n- **60%** dos internautas que acessam redes sociais são **mulheres**.\n\nA pergunta: escolhendo um internauta brasileiro ao acaso, qual a probabilidade de ele ser **homem e acessar rede social**?",
        "São duas condições em sequência:\n1. acessar rede social: **90%** dos internautas;\n2. ser homem **entre quem acessa**: 100% − 60% = **40%**.\n\nProbabilidade das duas juntas: 0,90 × 0,40 = **0,36 = 36/100**. Resposta **B**.\n\nPensando em 100 internautas: 90 acessam redes; desses, 40% (36 pessoas) são homens.",
        {"A": "30/90 não corresponde a nenhuma etapa do cálculo; o denominador 90 trataria só os que acessam redes, e o numerador está errado.",
         "C": "40/100 esquece o primeiro filtro: os 40% são de homens **entre quem acessa**, não entre todos os internautas.",
         "D": "40/90 mistura as duas porcentagens; além disso, o sorteio é entre **todos** os internautas, não só entre os 90%.",
         "E": "46/90 não sai de nenhuma combinação correta dos dados."},
        "\"E\" com uma condição dentro da outra: **multiplique** as porcentagens (90% de 40%). Imaginar 100 pessoas ajuda muito.",
        [rec("prob_cond", "correta"), rec("des137", "analise", "Descomplica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade da interseção: 90% × 40%"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de infográfico com porcentagens encadeadas")],
        "**Objetivo:** calcular a probabilidade de dois eventos encadeados a partir de porcentagens.\n\n**O que facilita:** a conta final é uma multiplicação simples.\n\n**O que dificulta:** perceber que os 60% se referem só a quem acessa redes sociais (e não a todos os internautas). C e D exploram esse erro.\n\n**Dados do INEP:** MT H28; dificuldade mediana.",
        "Desenhe uma árvore de probabilidades com a turma: \"acessa (0,9) / não acessa (0,1)\" e, no ramo \"acessa\", \"mulher (0,6) / homem (0,4)\". Peça que calculem as quatro pontas e confiram que somam 1 (incluindo os que não acessam).",
        "Infográficos com porcentagens encadeadas são comuns em notícias e podem confundir: \"60% dos usuários\" é diferente de \"60% da população\". Ler o que é o todo de cada porcentagem é uma habilidade importante contra a desinformação.",
        recp("prob_cond"),
        (DES.format(s=D[137]),)),
    "138": mc(
        "Num jogo, um cubo está num sistema de eixos x, y, z, e a figura mostra suas **projeções** (\"sombras\") nos três planos coordenados. O cubo se move só na direção dos eixos:\n- **aproxima-se 3 unidades do plano yz** (o plano onde x = 0);\n- **afasta-se 5 unidades do plano xz** (onde y = 0);\n- **aproxima-se 4 unidades do plano xy** (o \"chão\", onde z = 0).\n\nA pergunta: qual figura mostra as projeções depois do movimento?",
        "Traduza cada frase em mudança de coordenada:\n- distância ao plano yz é a coordenada **x** → x diminui 3;\n- distância ao plano xz é a coordenada **y** → y aumenta 5;\n- distância ao plano xy é a coordenada **z** → z diminui 4 (o cubo desce).\n\nDepois, \"projete\": no plano xy (chão) a sombra mostra (x, y); no plano yz (parede do fundo) mostra (y, z); no plano xz (parede lateral) mostra (x, z). Conferindo as novas posições nas três paredes, a figura certa é a da alternativa **E**.",
        {"A": "As sombras não correspondem às novas coordenadas: pelo menos um dos deslocamentos foi aplicado no sentido errado.",
         "B": "As projeções não batem com a posição final: alguma coordenada foi trocada ou deslocada no sentido errado. Confira cada sombra separadamente.",
         "C": "Erra o sentido de algum movimento: \"aproximar\" diminui a coordenada e \"afastar\" aumenta.",
         "D": "Aplica os deslocamentos de forma incompleta; alguma das três projeções não bate com a posição final."},
        "\"Distância ao plano yz\" = coordenada **x** (o eixo que **não** aparece no nome do plano). Aproximar = diminuir; afastar = aumentar.",
        [rec("tm_projecao", "dica"), rec("des138", "correta", "Descomplica"), rec("pol138", "analise", "Poliedro")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Projeções ortogonais de um cubo nos planos coordenados"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Coordenadas no espaço e distância aos planos coordenados")],
        "**Objetivo:** relacionar deslocamentos em relação a planos com mudanças de coordenadas e identificar projeções ortogonais.\n\n**O que facilita:** a figura inicial já mostra as três projeções.\n\n**O que dificulta:** traduzir \"aproximar-se do plano yz\" para \"diminuir x\" e acompanhar três projeções ao mesmo tempo num desenho em perspectiva.\n\n**Dados do INEP:** MT H6; dificuldade mediana.",
        "Use o canto da sala como os três planos (chão e duas paredes) e uma caixa como cubo; com uma lanterna, mostre as sombras. Mova a caixa seguindo as instruções da questão e peça que os alunos digam qual sombra se mexe em cada movimento.",
        "Coordenadas em três dimensões e projeções são a base de jogos 3D, programas de modelagem e impressão 3D: o computador calcula o tempo todo onde cada objeto está e como ele aparece na tela.",
        recp("tm_projecao"),
        (DES.format(s=D[138]), POL.format(n=138))),
    "139": mc(
        "Uma **ciclovia circular** contorna uma lagoa de **raio 1 km**. Um ponto está protegido se houver um policial **sobre a ciclovia** a, no máximo, **200 m** dele. Use π = 3.\n\nA pergunta: qual o número mínimo de policiais para proteger toda a ciclovia?",
        "**1. Comprimento da ciclovia:** C = 2πr = 2 × 3 × 1 000 = **6 000 m**.\n\n**2. Quanto cada policial protege:** 200 m para um lado e 200 m para o outro: um trecho de **400 m**.\n\n**3. Número mínimo:** 6 000 ÷ 400 = **15 policiais**, colocados a cada 400 m. Resposta **C**.\n\n(As distâncias pequenas medidas em linha reta ou sobre o arco quase não diferem aqui; a questão espera o cálculo pelo comprimento.)",
        {"A": "4 policiais cobririam só 1 600 m, menos de um terço da volta.",
         "B": "8 policiais (3 200 m) não fecham a volta de 6 000 m.",
         "D": "30 aparece quando se considera que cada policial protege só 200 m (esquecendo que ele cobre os dois lados).",
         "E": "60 viria de dividir 6 000 por 100, sem relação com o raio de proteção dado."},
        "Raio de proteção **r** sobre uma linha = trecho protegido de **2r** (para os dois lados). Depois é só dividir o comprimento total.",
        [rec("perimetro", "correta"), rec("des139", "analise", "Descomplica"), rec("pol139", "D", "Poliedro")],
        [cl(MAT, "Conhecimentos geométricos", "circunferências", "Comprimento da circunferência e cobertura por trechos de 400 m"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Divisão para obter quantidade mínima")],
        "**Objetivo:** calcular o comprimento de uma circunferência e dividir em trechos de cobertura.\n\n**O que facilita:** com π = 3, as contas são exatas.\n\n**O que dificulta:** interpretar a figura e perceber que cada policial cobre 400 m (e não 200 m); quem erra isso marca 30. Pelos dados do INEP, foi uma das mais difíceis da prova, apesar da conta curta.\n\n**Dados do INEP:** MT H9; dificílima.",
        "Desenhe a circunferência e marque um policial com um \"arco de proteção\" colorido para cada lado. Pergunte quantos arcos cabem sem buracos. Varie o raio de proteção e o raio da lagoa para que os alunos generalizem: n = 2πR ÷ 2r.",
        "Problemas de cobertura (quantas antenas, câmeras ou postos são necessários para cobrir uma área) são estudados em engenharia e planejamento urbano. Na prática, também é preciso considerar obstáculos e falhas.",
        recp("perimetro"),
        (DES.format(s=D[139]), POL.format(n=139))),
    "140": mc(
        "Um recipiente tem **10 L** de solução com as substâncias S₁ e S₂: **99,95%** é S₁. Vai-se retirar só S₁ (S₂ fica toda lá) até que S₁ seja **99,90%** da nova solução.\n\nA pergunta: quantos litros de S₁ serão retirados?",
        "Olhe para a substância que **não muda**: S₂.\n\n**1. Quanto há de S₂:** 100% − 99,95% = 0,05% de 10 L = **0,005 L**.\n\n**2. Na nova solução**, S₂ passa a ser 100% − 99,90% = **0,10%** do total. Então o total novo é 0,005 ÷ 0,0010 = **5 L**.\n\n**3. Retirada:** 10 − 5 = **5 L de S₁**. Resposta **E**.\n\nRepare: para a porcentagem de S₂ **dobrar** (0,05% → 0,10%), o volume total teve de cair **pela metade**.",
        {"A": "0,0050 L é a quantidade de **S₂**, não o que foi retirado.",
         "B": "0,0100 L seria o dobro da quantidade de S₂; aparece quando se confunde a nova porcentagem com um volume.",
         "C": "0,5 L é um décimo do correto; costuma surgir de errar a casa decimal ao converter 0,10%.",
         "D": "4,9775 L resulta de aplicar as porcentagens ao volume errado; quem ancora o cálculo na quantidade fixa de S₂ chega a 5 L exatos."},
        "Em problemas de \"retirar\" ou \"acrescentar\" um componente, **ancore o cálculo no componente que não muda**.",
        [rec("des140", "correta", "Descomplica"), rec("apr140", "analise", "Aprova Total"), rec("assaad140", "dica", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Porcentagem com componente fixo: retirada de S₁"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Concentração de uma mistura")],
        "**Objetivo:** resolver um problema de porcentagem em mistura usando o componente que permanece constante.\n\n**O que facilita:** os números redondos (0,05% e 0,10%).\n\n**O que dificulta:** a intuição engana: 99,95% e 99,90% parecem quase iguais, então muitos esperam retirar muito pouco (A, B). Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** MT H18; dificílima.",
        "Apresente o problema clássico da melancia (99% de água que seca até 98%: ela perde metade do peso!). Os alunos costumam se surpreender; depois, resolvam juntos com a ideia de \"âncora\" no componente fixo.",
        "Graus de pureza como 99,9% e 99,99% aparecem em reagentes de laboratório, metais preciosos e medicamentos. A diferença parece pequena, mas a quantidade de impureza muda dez vezes.",
        (),
        (DES.format(s=D[140]), "https://aprovatotal.com.br/?p=61379", "https://plataformaassaad.com.br/questao-137-caderno-amarelo-enem-2025-dia-2/")),
    "141": mc(
        "Num transporte, um **volume fixo** de combustível é descartado por impurezas, **não importa** quanto se transporte. Num pedido de 10 000 L, a distribuidora enviou **10 200 L**, mas só chegaram **9 900 L**. O novo pedido é o **dobro** do anterior.\n\nA pergunta: qual o volume mínimo a enviar para garantir a entrega?",
        "**1. Volume descartado:** 10 200 − 9 900 = **300 L** (esse valor é fixo).\n\n**2. Novo pedido:** 2 × 10 000 = **20 000 L**.\n\n**3. Volume a enviar:** 20 000 + 300 = **20 300 L**. Resposta **C**.\n\nCuidado: o descarte **não dobra** junto com o pedido; o texto diz que ele independe da quantidade transportada.",
        {"A": "20 100 L considera um descarte de só 100 L.",
         "B": "20 200 L repete a margem de 200 L do envio anterior, que já se mostrou insuficiente (faltaram 100 L).",
         "D": "20 400 L dobra a margem de 200 L do primeiro envio.",
         "E": "20 600 L dobra o descarte (2 × 300), mas o descarte é fixo."},
        "Separe o que é **fixo** do que é **proporcional**. Só o que é proporcional dobra quando o pedido dobra.",
        [rec("des141", "correta", "Descomplica"), rec("pol141", "analise", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Volume fixo descartado somado ao pedido"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Parcela fixa × parcela proporcional")],
        "**Objetivo:** identificar uma parcela fixa e aplicá-la a uma nova situação.\n\n**O que facilita:** contas de adição e subtração.\n\n**O que dificulta:** o texto tem três números (10 000, 10 200, 9 900) e o aluno precisa achar o descarte real; quem usa os 200 L de margem ou dobra o descarte erra.\n\n**Dados do INEP:** MT H5; dificuldade mediana.",
        "Peça exemplos de custos fixos e variáveis do cotidiano (taxa de entrega × preço por item; tarifa mínima de água × consumo). Depois proponha problemas em que só uma das parcelas dobra.",
        "Perdas no transporte e na armazenagem de combustíveis são controladas pela ANP, que define limites de tolerância. Diferenças entre o volume pedido e o entregue são motivo de fiscalização em postos.",
        (),
        (DES.format(s=D[141]), POL.format(n=141))),
}

salvar(PROVA, F)

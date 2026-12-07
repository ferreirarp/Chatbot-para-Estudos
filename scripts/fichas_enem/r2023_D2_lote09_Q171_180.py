#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 171 a 180."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/segundo-dia/{s}/"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2023-dia-2/"

SLUG = {
    171: "o-calendario-maia-apresenta-duas-contagens-simultaneas-de-anos-o-chamado-ano-tzolkim-composto-por",
    172: "sejam-b-e-c-medidas-dos-lados-de-um-triangulo-retangulo-tendo-como-medida-da-hipotenusa",
    173: "entre-maratonistas-um-parametro-utilizado-e-o-de-economia-de-corrida-ec-o-valor-desse-parametro",
    174: "poltrona-dessa-pessoa-e-identificada-por",
    175: "qual-o-preco-em-real-de-uma-cartela-de-tiquetes-vermelhos",
    176: "o-oitavo-numero-pentagonal-e",
    177: "o-grafico-que-melhor-representa-variacao-dessa-altura-em-funcao-tempo-contado-partir-ins",
    178: "um-esboco-de-grafico-que-descreve-o-volume-de-agua-acumulado-em-litro-liberado-por-essa-torneira-d",
    179: "segundo-o-padrao-de-contagem-indicado-na-figura-representacoes-dos-numerais-cinco-e-sete-nessa",
    180: "no-inicio-de-qual-desses-meses-o-produtor-devera-plantar-esse-tipo-de-semente",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} comentada (Descomplica)", DESC.format(s=s), "comentario")
for n in (176, 178, 180):
    novo(f"ass{n}", f"Questão {n} do ENEM 2023: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
for n, p in ((174, 10197), (175, 10203), (177, 10235), (179, 10256)):
    novo(f"ass{n}", f"Questão {n} do ENEM 2023: resolução comentada (Plataforma Assaad)", f"https://plataformaassaad.com.br/?p={p}", "comentario")
novo("blog172", "Questão resolvida envolvendo círculos e pizzas, ENEM (Blog do Vestibular)", "https://www.blogdovestibular.com/questoes/questao-resolvida-envolvendo-circulos-e-pizzas-do-enem.html", "comentario")
# leitura de apoio
novo("cal_maia", "Calendário maia", "https://pt.wikipedia.org/wiki/Calend%C3%A1rio_maia", "wikipedia")
novo("lei_cossenos", "Lei dos cossenos", "https://pt.wikipedia.org/wiki/Lei_dos_cossenos", "wikipedia")
novo("analise_dim", "Análise dimensional", "https://pt.wikipedia.org/wiki/An%C3%A1lise_dimensional", "wikipedia")
novo("unidade_medida", "Unidade de medida", "https://pt.wikipedia.org/wiki/Unidade_de_medida", "wikipedia")
novo("sist_lin", "Sistema de equações lineares", "https://pt.wikipedia.org/wiki/Sistema_de_equa%C3%A7%C3%B5es_lineares", "wikipedia")
novo("pentagonal", "Número pentagonal", "https://pt.wikipedia.org/wiki/N%C3%BAmero_pentagonal", "wikipedia")
novo("figurado", "Número figurado", "https://pt.wikipedia.org/wiki/N%C3%BAmero_figurado", "wikipedia")
novo("funcao_trig", "Função trigonométrica", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_trigonom%C3%A9trica", "wikipedia")
novo("graf_funcao", "Função afim (gráfico de reta)", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_polinomial_de_primeiro_grau", "wikipedia")
novo("base_arit", "Base (aritmética)", "https://pt.wikipedia.org/wiki/Base_(aritm%C3%A9tica)", "wikipedia")
novo("media", "Média", "https://pt.wikipedia.org/wiki/M%C3%A9dia", "wikipedia")
novo("plano_cart", "Gráfico de dispersão (coordenadas no plano)", "https://pt.wikipedia.org/wiki/Gr%C3%A1fico_de_dispers%C3%A3o", "wikipedia")


def fontes(n, *extra):
    return (DESC.format(s=SLUG[n]),) + extra


F = {
    "171": mc(
        "Os maias tinham dois \"anos\": o **Tzolkin**, de **260 dias** (religioso), e o **Haab**, de **365 dias** (agrícola). Uma família governou uma comunidade por **20 ciclos de 52 anos Haab** cada.\n\nA pergunta: isso corresponde a quantos anos Tzolkin?",
        "**1. Anos Haab:** 20 × 52 = **1.040** anos Haab.\n\n**2. Em dias:** 1.040 × 365 = **379.600** dias.\n\n**3. Em anos Tzolkin:** 379.600 ÷ 260 = **1.460**. Resposta **C**.\n\n(Atalho: 52 anos Haab = 52 × 365 = 18.980 dias = 73 anos Tzolkin; 20 × 73 = 1.460.)",
        {"A": "≈ 741 sai de inverter a conversão: 1.040 × 260 ÷ 365 ≈ 740,8 (converte como se o Tzolkin fosse o ano maior).",
         "B": "1.040 é o número de anos **Haab**; faltou converter para Tzolkin.",
         "D": "Não identificamos um erro comum que leve a 2.100; o valor não sai de combinações simples dos dados (20, 52, 260, 365).",
         "E": "5.200 sai de 20 × 260: multiplica os ciclos pelo número de dias do Tzolkin, misturando dias com anos."},
        "Converta tudo para **dias** (a unidade comum) e só depois para a unidade pedida.",
        [rec("cal_maia", "correta"), rec("desc171", "analise", "Descomplica")],
        [cl(MAT, NUM, "razões e proporções", "Conversão entre anos Haab (365 dias) e Tzolkin (260 dias)"),
         cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Mudança de unidade de tempo passando pelos dias")],
        "**Objetivo:** converter medidas de tempo entre dois sistemas de calendário.\n\n**O que facilita:** contas diretas.\n\n**O que dificulta:** saber em que sentido converter; B (parar nos anos Haab) e A (conversão invertida) foram conferidos.\n\n**Dados do INEP:** H3 (resolver situação-problema envolvendo conhecimentos numéricos); dificuldade mediana.",
        "Conte aos alunos que, juntando os dois calendários, a mesma combinação de datas só se repete a cada 52 anos Haab (a \"roda calendárica\"). Peça que verifiquem: 52 × 365 = 73 × 260.",
        "O calendário de 260 dias ainda é usado por comunidades maias na Guatemala e no México; o interesse pelo calendário maia cresceu muito em 2012 por causa de previsões de \"fim do mundo\" que não tinham base no próprio calendário.",
        recp("cal_maia"),
        fontes(171)),
    "172": mc(
        "Com um triângulo **retângulo** de lados a (hipotenusa), b e c, e círculos de diâmetros a, b e c, vale: área(C₁) = área(C₂) + área(C₃) (Pitágoras). Um professor pede três pizzas, corta ao meio e monta um triângulo com os **diâmetros**; o ângulo **α** fica **oposto ao diâmetro da pizza dele**. Ele garante que a área da sua pizza é **maior** que a soma das outras duas.\n\nA pergunta: por quê? Qual a condição sobre α?",
        "A área de um círculo é proporcional ao **quadrado do diâmetro** (π·d²/4). Então \"área do professor > soma das outras\" equivale a **d₁² > d₂² + d₃²**.\n\nPela **lei dos cossenos**, no triângulo dos diâmetros: d₁² = d₂² + d₃² − 2·d₂·d₃·cos α.\n- α = 90° → cos α = 0 → igualdade (Pitágoras).\n- α **obtuso** (entre 90° e 180°) → cos α < 0 → d₁² **maior** que d₂² + d₃².\n- α agudo → d₁² menor.\n\nLogo, **90° < α < 180°**. Resposta **C**.",
        {"A": "Com α agudo, cos α > 0 e d₁² < d₂² + d₃²: a pizza do professor seria **menor** que a soma das outras.",
         "B": "Com α = 90°, vale exatamente a igualdade da construção (Pitágoras): as áreas seriam **iguais**.",
         "D": "Com α = 180°, os três diâmetros ficariam alinhados e não formariam triângulo.",
         "E": "Ângulo interno de triângulo não passa de 180°."},
        "Pitágoras é o caso **α = 90°** da lei dos cossenos. Ângulo maior que 90° → lado oposto \"grande demais\" para Pitágoras.",
        [rec("lei_cossenos", "correta"), rec("blog172", "analise", "Blog do Vestibular"), rec("desc172", "analise", "Descomplica")],
        [cl(MAT, GEO, "relações métricas nos triângulos", "Lei dos cossenos: ângulo obtuso e a² > b² + c²"),
         cl(MAT, GEO, "comprimentos, áreas e volumes", "Área do círculo proporcional ao quadrado do diâmetro")],
        "**Objetivo:** generalizar o teorema de Pitágoras para triângulos não retângulos (classificação pelos lados).\n\n**O que facilita:** o enunciado já lembra o caso α = 90°.\n\n**O que dificulta:** traduzir \"área maior\" em \"quadrado do diâmetro maior\" e lembrar da relação com ângulo obtuso.\n\n**Dados do INEP:** H13 (avaliar o resultado de uma medição na construção de um argumento consistente); difícil.",
        "Monte triângulos com palitos de comprimentos 3, 4 e 5 (ângulo reto), 3, 4 e 6 (obtuso) e 3, 4 e 4 (agudo). Compare a² com b² + c² em cada caso. Depois volte à brincadeira das pizzas.",
        "A relação entre os lados e o tipo de ângulo é usada por pedreiros para conferir esquadros (3-4-5) e por topógrafos em medições de terrenos.",
        recp("lei_cossenos", "blog172"),
        fontes(172, "https://www.blogdovestibular.com/questoes/questao-resolvida-envolvendo-circulos-e-pizzas-do-enem.html")),
    "173": mc(
        "A **economia de corrida (EC)** de um maratonista é a **razão** entre o **consumo de oxigênio, em mL por minuto**, e a **massa, em kg**.\n\nA pergunta: qual a unidade de EC?",
        "EC = (consumo de O₂) ÷ (massa) = (mL/min) ÷ kg = **mL/(min·kg)**. (Dividir por kg é multiplicar o denominador por kg.) Resposta **B**.",
        {"A": "min/(mL·kg) inverte a unidade do consumo de oxigênio (mL/min virou min/mL).",
         "C": "(min·mL)/kg trata \"por minuto\" como se multiplicasse, e não dividisse.",
         "D": "(min·kg)/mL é o inverso da resposta certa: seria massa × tempo ÷ volume.",
         "E": "(mL·kg)/min multiplica pela massa em vez de dividir."},
        "Escreva a razão como fração de frações: (mL/min) / kg. Depois simplifique: o kg desce para o denominador.",
        [rec("analise_dim", "correta"), rec("unidade_medida", "dica"), rec("desc173", "analise", "Descomplica")],
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Unidade de grandeza composta: mL/(min·kg)"),
         cl(MAT, NUM, "razões e proporções", "Razão entre consumo de oxigênio e massa corporal")],
        "**Objetivo:** obter a unidade de uma grandeza definida como razão de outras.\n\n**O que facilita:** é só montar a fração.\n\n**O que dificulta:** manipular \"fração de fração\" com unidades.\n\n**Dados do INEP:** H10 (identificar relações entre grandezas e unidades de medida); difícil.",
        "Treine com outras grandezas compostas: velocidade (km/h), densidade (g/cm³), consumo de combustível (km/L), dose de remédio (mg/kg). Peça que os alunos expliquem em palavras o que cada unidade significa.",
        "O consumo de oxigênio por quilo de massa corporal (VO₂) é um dos principais indicadores de condicionamento físico usados em testes de esforço.",
        recp("analise_dim", "unidade_medida"),
        fontes(173)),
    "174": mc(
        "No mapa de um cinema, as fileiras vão de **A** (perto da tela, ao sul) a **J** (fundo, ao norte); as poltronas são numeradas de **1 a 12** da esquerda para a direita (oeste → leste). A pessoa está na **escada da esquerda**, na altura da fileira **E** (estrela), virada para o **norte**. Ela deve subir **mais 4 fileiras**, olhar à **direita** e sentar na **terceira** poltrona.\n\nA pergunta: qual é a poltrona?",
        "**1. Fileira:** da E, subindo 4 fileiras para o norte: F, G, H, **I**.\n\n**2. Lado:** virada para o norte, a **direita** é o **leste**. A escada da esquerda fica entre as poltronas 3 e 4; à direita dela estão as poltronas **4, 5, 6**...\n\n**3. Terceira poltrona à direita:** 4, 5, **6**.\n\nPoltrona **I6**. Resposta **E**.",
        {"A": "A6 usa a fileira A (a primeira, perto da tela) em vez de partir da posição da estrela.",
         "B": "H1 erra duas coisas: sobe só 3 fileiras e olha para a **esquerda** (lado das poltronas 1, 2, 3).",
         "C": "H6 acerta o lado, mas sobe só 3 fileiras (de E para H).",
         "D": "I1 acerta a fileira, mas olha para a esquerda: virado para o norte, a direita é o leste (poltronas 4, 5, 6)."},
        "Ao se orientar num mapa, **vire o mapa** (ou o corpo) para a direção em que a pessoa está olhando. Virado para o norte, direita = leste.",
        [rec("ass174", "correta", "Plataforma Assaad"), rec("desc174", "analise", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Localização por coordenadas fileira-posição e orientação (norte, direita) num mapa de poltronas")],
        "**Objetivo:** localizar um ponto numa representação plana a partir de instruções de deslocamento e orientação.\n\n**O que facilita:** a rosa dos ventos e a malha das poltronas.\n\n**O que dificulta:** quase nada; os distratores combinam contagem errada de fileiras e lado errado.\n\n**Dados do INEP:** H6 (interpretar a localização e a movimentação de pessoas/objetos no espaço e sua representação no plano); classificada como \"facílima\".",
        "Dê aos alunos o mapa da sala de aula e instruções do tipo \"saia da porta, ande 3 carteiras para o norte, vire à direita...\". Depois troquem: cada um escreve instruções para um colega.",
        "Mapas de assentos em cinemas, teatros e estádios usam o mesmo sistema de letra (fileira) e número (posição) da questão; a lógica é a mesma das coordenadas cartesianas.",
        recp("ass174"),
        fontes(174, "https://plataformaassaad.com.br/?p=10197")),
    "175": mc(
        "No metrô, tíquetes **azuis** e **vermelhos** são vendidos em cartelas de **9**. **Duas cartelas azuis + uma vermelha = R$ 32,40**. E: **(preço azul) − (preço vermelho) = (preço vermelho) + R$ 0,05**.\n\nA pergunta: quanto custa uma cartela de tíquetes vermelhos?",
        "Sejam **a** o preço de um tíquete azul e **v** o de um vermelho.\n\n**1. Primeira equação:** 2 cartelas azuis + 1 vermelha → 18a + 9v = 32,40.\n\n**2. Segunda:** a − v = v + 0,05 → **a = 2v + 0,05**.\n\n**3. Substituindo:** 18(2v + 0,05) + 9v = 32,40 → 36v + 0,90 + 9v = 32,40 → 45v = 31,50 → **v = 0,70**.\n\n**4. Cartela vermelha:** 9 × 0,70 = **R$ 6,30**. Resposta **B**.\n\n(Conferindo: a = 1,45; 18 × 1,45 + 9 × 0,70 = 26,10 + 6,30 = 32,40.)",
        {"A": "Não identificamos um erro comum que leve a R$ 4,68. Com v = 0,52, a segunda condição daria a = 1,09, e o total seria 18 × 1,09 + 4,68 ≈ R$ 24,30, longe de R$ 32,40.",
         "C": "Não identificamos a origem de R$ 9,30; ele não satisfaz o sistema.",
         "D": "R$ 10,50 sai de ler a 2ª condição como a = v + 0,05 (esquecendo que a diferença é igual ao **próprio preço vermelho** mais 5 centavos): 27v + 0,90 = 32,40 → v ≈ 1,17 → cartela ≈ 10,50.",
         "E": "Não identificamos a origem de R$ 10,65; também não satisfaz as duas condições."},
        "Traduza frase por frase: \"azul menos vermelho\" = a − v; \"é igual a\" = \"=\"; \"vermelho mais cinco centavos\" = v + 0,05. Depois substitua.",
        [rec("sist_lin", "correta"), rec("ass175", "analise", "Plataforma Assaad"), rec("desc175", "analise", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos/geométricos", "paralelismo e perpendicularidade, sistemas de equações", "Sistema de duas equações: preço de tíquetes azuis e vermelhos"),
         cl(MAT, ALG, "equações e inequações", "Tradução de frases para equações do 1º grau")],
        "**Objetivo:** montar e resolver um sistema linear a partir de um texto.\n\n**O que facilita:** as contas finais são simples.\n\n**O que dificulta:** traduzir a segunda condição (\"a − v = v + 0,05\"); quem simplifica para \"a = v + 0,05\" chega a D (conferido) e não acha resposta exata.\n\n**Dados do INEP:** H21 (resolver situação-problema cuja modelagem envolva conhecimentos algébricos); dificuldade mediana.",
        "Peça que os alunos sempre **confiram** a solução substituindo nas duas equações. Depois proponha que inventem um problema com a mesma estrutura (dois produtos, total e uma relação entre os preços).",
        "Bilhetes de transporte vendidos em pacotes com desconto são comuns em metrôs e trens; comparar o preço unitário em cada opção é uma aplicação direta de equações.",
        recp("sist_lin"),
        fontes(175, "https://plataformaassaad.com.br/?p=10203")),
    "176": mc(
        "Os **números pentagonais** são formados por pontos em pentágonos encaixados. Os seis primeiros são **1, 5, 12, 22, 35, 51**.\n\nA pergunta: qual é o oitavo?",
        "Veja as diferenças entre termos seguidos: 5 − 1 = 4; 12 − 5 = 7; 22 − 12 = 10; 35 − 22 = 13; 51 − 35 = 16. Elas crescem de **3 em 3**.\n\n- 7º: 51 + 19 = **70**\n- 8º: 70 + 22 = **92**\n\nResposta **E**. (Pela fórmula Pₙ = n(3n − 1)/2: P₈ = 8 × 23 ÷ 2 = 92.)",
        {"A": "59 sai de somar 8 (a posição pedida) ao 6º termo: 51 + 8.",
         "B": "83 sai de repetir a última diferença (16) duas vezes: 51 + 16 + 16.",
         "C": "86 sai de repetir a diferença 16 no 7º termo e só depois aumentar: 51 + 16 + 19.",
         "D": "89 sai de usar a diferença 19 nos dois passos: 51 + 19 + 19 (esquece que ela aumenta de novo para 22)."},
        "Quando as diferenças formam uma PA, continue as **diferenças** primeiro e depois some. Pare no termo pedido (o 8º).",
        [rec("pentagonal", "correta"), rec("figurado", "dica"), rec("ass176", "analise", "Plataforma Assaad"), rec("desc176", "analise", "Descomplica")],
        [cl(MAT, NUM, "sequências e progressões", "Números pentagonais: diferenças em PA de razão 3"),
         cl(MAT, ALG, "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Termo geral quadrático Pₙ = n(3n − 1)/2")],
        "**Objetivo:** identificar o padrão de uma sequência figurada e prolongá-la.\n\n**O que facilita:** as figuras e os números já estão dados.\n\n**O que dificulta:** contar os passos até o 8º termo (o 7º, 70, não está nas alternativas). Todos os distratores foram conferidos como erros de soma de diferenças.\n\n**Dados do INEP:** H2 (identificar padrões numéricos ou princípios de contagem); dificuldade mediana.",
        "Peça que os alunos desenhem o 7º pentágono em papel pontilhado e contem os pontos. Depois mostre que as diferenças em PA levam a uma fórmula do 2º grau.",
        "Os números figurados (triangulares, quadrados, pentagonais) foram estudados pelos pitagóricos; o teorema do número poligonal de Fermat diz que todo número natural é soma de no máximo cinco números pentagonais.",
        recp("pentagonal", "figurado"),
        fontes(176, ASS.format(n=176))),
    "177": mc(
        "Uma roda-gigante gira com **velocidade angular constante**, no sentido horário. No instante inicial, a cadeira da pessoa P está no **ponto mais alto**.\n\nA pergunta: qual gráfico representa a altura da cadeira em função do tempo?",
        "A altura da cadeira é a altura do centro mais a \"projeção vertical\" do raio: **h(t) = h_centro + R·cos(ωt)**. É uma curva **cossenoidal**: começa no **máximo**, desce **suavemente** até o mínimo, sobe suavemente e se repete. Perto do topo e do fundo, a altura muda devagar (curva arredondada); nas laterais, muda mais rápido. O gráfico **A** é essa onda suave. Resposta **A**.",
        {"B": "Os trechos são **retos** (a altura mudaria sempre no mesmo ritmo) e há \"bicos\" no topo e no fundo; num giro circular, a altura varia mais devagar perto dos extremos.",
         "C": "Mostra a cadeira **parada** no alto e no baixo por um tempo; a roda gira sem parar.",
         "D": "Tem \"bicos\" no ponto mais baixo: a cadeira passaria pelo fundo de forma brusca, o que não acontece num movimento circular uniforme.",
         "E": "Tem \"bico\" no ponto mais alto; a passagem pelo topo também é suave."},
        "Movimento circular uniforme visto \"de lado\" = **seno/cosseno**: curva suave, sem bicos nem trechos retos.",
        [rec("funcao_trig", "correta"), rec("ass177", "B", "Plataforma Assaad"), rec("desc177", "analise", "Descomplica")],
        [cl(MAT, ALG, "relações no ciclo trigonométrico e funções trigonométricas", "Altura na roda-gigante: função cosseno do tempo"),
         cl(MAT, ALG, "gráficos e funções", "Reconhecimento do gráfico de função periódica suave")],
        "**Objetivo:** reconhecer o gráfico de uma função trigonométrica num movimento circular.\n\n**O que facilita:** a figura mostra a cadeira no topo (gráfico começa no máximo).\n\n**O que dificulta:** distinguir a curva suave das versões com bicos (D, E) ou retas (B).\n\n**Dados do INEP:** H15 (identificar a relação de dependência entre grandezas); dificuldade mediana.",
        "Use um aplicativo de geometria dinâmica (como o GeoGebra) com um ponto girando numa circunferência e o gráfico da altura sendo desenhado ao lado. Os alunos veem a cossenoide nascer do círculo.",
        "Fenômenos periódicos como marés, horas de luz ao longo do ano e corrente alternada também são modelados por funções seno e cosseno.",
        recp("funcao_trig"),
        fontes(177, "https://plataformaassaad.com.br/?p=10235")),
    "178": mc(
        "Uma \"torneira inteligente\" libera água por **3 s** (molhar as mãos), **para por 5 s** (ensaboar) e libera de novo por **3 s** (enxaguar). A **vazão é constante**.\n\nA pergunta: qual gráfico mostra o **volume acumulado** de água ao longo do ciclo?",
        "Volume **acumulado** é o total que já saiu até cada instante:\n- **0–3 s:** torneira aberta, vazão constante → o volume **cresce em linha reta**.\n- **3–8 s:** torneira fechada → nada sai; o volume **fica constante** (não volta a zero!).\n- **8–11 s:** abre de novo, mesma vazão → volta a **crescer em reta com a mesma inclinação**.\n\nO gráfico sobe, faz um patamar e sobe de novo: alternativa **B**.",
        {"A": "Faz o volume **cair a zero** durante a pausa; volume acumulado nunca diminui.",
         "C": "É o gráfico da **vazão** (liga/desliga), não do volume acumulado.",
         "D": "Uma reta contínua de 0 a 11 s ignora a pausa de 5 s em que a torneira fica fechada.",
         "E": "Zera o volume na pausa e ainda mostra uma inclinação **maior** no segundo trecho, como se a vazão tivesse mudado; o enunciado diz que ela é constante."},
        "\"Acumulado\" nunca diminui. Torneira aberta → reta subindo; fechada → reta **horizontal**.",
        [rec("graf_funcao", "correta"), rec("ass178", "analise", "Plataforma Assaad"), rec("desc178", "A", "Descomplica")],
        [cl(MAT, ALG, "gráficos e funções", "Volume acumulado: função definida por partes (sobe, patamar, sobe)"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Vazão constante e volume proporcional ao tempo de abertura")],
        "**Objetivo:** distinguir o gráfico de uma grandeza acumulada do gráfico da sua taxa.\n\n**O que facilita:** o ciclo é descrito passo a passo.\n\n**O que dificulta:** muitos alunos desenham o \"liga/desliga\" (C) ou fazem o volume voltar a zero (A, E).\n\n**Dados do INEP:** H15 (identificar a relação de dependência entre grandezas); classificada como \"dificílima\".",
        "Encha um copo medidor com pausas e anote o volume a cada segundo; os alunos desenham o gráfico do volume e, ao lado, o da vazão. Discuta a relação entre os dois (a vazão é a inclinação do gráfico do volume).",
        "Torneiras automáticas com sensor são usadas em locais públicos para reduzir o desperdício de água; desligar a água enquanto se ensaboa as mãos economiza vários litros por lavagem.",
        recp("graf_funcao"),
        fontes(178, ASS.format(n=178))),
    "179": mc(
        "Um quadrinho mostra como um povo contava: 1 = urapum; 2 = okosa; 3 = okosa urapum; 4 = okosa okosa; 5 = ?; 6 = okosa okosa okosa.\n\nA pergunta: como se dizem **cinco** e **sete** nessa cultura?",
        "O padrão: **okosa vale 2** e **urapum vale 1**; o número é dito como a soma, usando o **máximo possível de okosa** e no máximo um urapum.\n- 5 = 2 + 2 + 1 → **okosa okosa urapum**\n- 7 = 2 + 2 + 2 + 1 → **okosa okosa okosa urapum**\n\nResposta **C**.",
        {"A": "\"okosa urapum urapum urapum\" soma 5, mas não segue o padrão (nunca aparecem dois urapum seguidos); e a forma do 7 também usa urapum demais.",
         "B": "O 5 está certo, mas \"okosa okosa okosa okosa urapum\" vale 2 + 2 + 2 + 2 + 1 = 9, não 7.",
         "D": "\"okosa urapum urapum\" soma 4, não 5; e o 7 vem fora de ordem.",
         "E": "O 5 está certo, mas \"okosa okosa okosa okosa\" vale 8, não 7."},
        "Descubra o **valor de cada palavra** a partir dos exemplos (1 e 2) e confira a regra com os outros (3, 4 e 6).",
        [rec("base_arit", "correta"), rec("ass179", "analise", "Plataforma Assaad"), rec("desc179", "analise", "Descomplica")],
        [cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Sistema de contagem por pares (okosa = 2, urapum = 1)"),
         cl(MAT, NUM, "sequências e progressões", "Identificação de padrão numérico")],
        "**Objetivo:** reconhecer um sistema de numeração diferente do nosso a partir de exemplos.\n\n**O que facilita:** os exemplos de 1 a 6 deixam o padrão claro.\n\n**O que dificulta:** quase nada; B e E erram a contagem do 7.\n\n**Dados do INEP:** H1 (reconhecer diferentes significados e representações dos números no contexto social); fácil.",
        "Peça que os alunos inventem um sistema com três palavras (valendo 1, 2 e 5, por exemplo) e escrevam os números de 1 a 15. Depois compare com o sistema romano e com o nosso (posicional, base 10).",
        "Diversas culturas desenvolveram sistemas de contagem diferentes do decimal; estudos de etnomatemática registram esses sistemas, inclusive entre povos indígenas brasileiros.",
        recp("base_arit"),
        fontes(179, "https://plataformaassaad.com.br/?p=10256")),
    "180": mc(
        "Uma semente precisa de muita água nos **dois primeiros meses** depois do plantio. Previsão de chuva (ImPC): out 250; nov 150; dez 200; jan 450; fev 100; mar 200 (mm). O produtor quer os **dois meses consecutivos** com a **maior média** de chuva.\n\nA pergunta: no início de qual mês ele deve plantar?",
        "Médias de cada par de meses seguidos:\n- out–nov: (250 + 150) ÷ 2 = 200\n- nov–dez: (150 + 200) ÷ 2 = 175\n- **dez–jan: (200 + 450) ÷ 2 = 325**\n- jan–fev: (450 + 100) ÷ 2 = 275\n- fev–mar: (100 + 200) ÷ 2 = 150\n\nO maior é **dezembro–janeiro**: plantar no início de **dezembro**. Resposta **C**.",
        {"A": "Outubro tem um bom mês isolado (250), mas o par out–nov tem média 200, menor que dez–jan.",
         "B": "O par nov–dez tem média 175.",
         "D": "Janeiro é o mês mais chuvoso **sozinho** (450), mas o par jan–fev tem média 275, porque fevereiro é seco (100).",
         "E": "O par fev–mar tem a menor média (150)."},
        "A pergunta é sobre **pares** de meses. Calcule a média de cada par antes de escolher; o mês mais chuvoso sozinho pode enganar.",
        [rec("media", "correta"), rec("ass180", "D", "Plataforma Assaad"), rec("desc180", "analise", "Descomplica")],
        [cl(MAT, EST, "medidas de tendência central (médias, moda e mediana)", "Média móvel de dois meses consecutivos de chuva"),
         cl(MAT, EST, "representação e análise de dados", "Escolha de período a partir de dados mensais")],
        "**Objetivo:** usar médias de pares consecutivos para tomar uma decisão.\n\n**O que facilita:** poucos números e contas simples.\n\n**O que dificulta:** a tentação de escolher o mês mais chuvoso isolado (D).\n\n**Dados do INEP:** H30 (avaliar propostas de intervenção na realidade utilizando estatística); fácil.",
        "Use dados reais de chuva da sua cidade (do Inmet ou de uma estação local) e peça que os alunos escolham o melhor período para plantar uma cultura que precise de três meses de chuva. Isso introduz a ideia de média móvel.",
        "O zoneamento agrícola de risco climático, usado no Brasil para orientar crédito e seguro rural, indica as melhores janelas de plantio de acordo com a chuva esperada em cada região.",
        recp("media"),
        fontes(180, ASS.format(n=180))),
}

salvar(PROVA, F)

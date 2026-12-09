#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 161 a 170.

Resoluções publicadas de cada questão vistas em buscas (WebSearch, dez. 2026); a resposta foi refeita antes de gravar.
"""
from base import cl, mc, recp, salvar
from r2017reg_D2_comum import MAT, PROVA, DESC_IDX, fontes, inep, FONTE, FONTE_SO, recs_pub, chaves, desc, ass

# Resoluções publicadas vistas nas buscas (WebSearch, dez. 2026; endereços copiados dos resultados)
desc(161, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/viveiros-de-lagostas-sao-construidos-por-cooperativas-locais-de-pescadores-em-formato-de-prismas-r-2/")
ass(161, "https://plataformaassaad.com.br/questao-161-caderno-azul-do-enem-2017-dia-2/")
desc(162, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/o-fisiologista-ingles-archibald-vivian-hill-propos-em-seus-estudos-que-velocidade-v-de-contracao-2/")
desc(163, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/em-um-parque-ha-dois-mirantes-de-alturas-distintas-que-sao-acessados-por-elevador-panoramico/")
desc(164, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/mensagem-digitada-no-celular-enquanto-voce-dirige-tira-sua-atencao-e-por-isso-deve-ser-evitada/")
desc(165, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/o-resultado-de-uma-pesquisa-eleitoral-sobre-preferencia-dos-eleitores-em-relacao-dois-candida/")
desc(166, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/um-cientista-em-seus-estudos-para-modelar-pressao-arterial-de-uma-pessoa-utiliza-uma-funcao-t/")
desc(167, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/para-decorar-uma-mesa-de-festa-infantil-um-chefe-de-cozinha-usara-um-melao-esferico-com-diametro/")
desc(168, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/igreja-sao-francisco-de-assis-obra-arquitetonica-modernista-de-oscar-niemeyer-localizada-na-lago/")
desc(169, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/quanto-tempo-voce-fica-conectado-internet-para-responder-essa-pergunta-foi-criado-um-miniaplic/")
desc(170, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/neste-modelo-de-termometro-os-filetes-na-cor-preta-registram-temperaturas-minima-e-maxima-dia/")



F = {
    "161": mc(
        "Viveiros de lagostas têm forma de **prisma reto de base retangular** X por Y. Em cada viveiro são usados **100 m de tela**, só nas **laterais** (o contorno da base).\n\nA pergunta: quais X e Y dão a **maior área da base**?",
        "1. A tela contorna a base: perímetro 2X + 2Y = 100 → **X + Y = 50**.\n2. Área: A = X·Y = X(50 − X) = 50X − X², uma parábola com concavidade para baixo.\n3. O máximo está no vértice: X = 50/2 = **25** → Y = 25. Área = 625 m².\n\nConferência: entre retângulos de mesmo perímetro, o **quadrado** tem a maior área (por exemplo, 24 × 26 = 624 < 625). Resposta **D**.",
        {"A": "1 e 49 respeita o perímetro (2 + 98 = 100), mas a área é só 49 m², perto da **mínima**.",
         "B": "1 e 99 usa X + Y = 100, como se os 100 m fossem o semiperímetro; o perímetro seria 200 m.",
         "C": "10 e 10 é um quadrado, mas usa só 40 m de tela; o enunciado diz que os 100 m são usados **integralmente**.",
         "E": "50 e 50 também usa X + Y = 100: precisaria de 200 m de tela."},
        "Escreva o perímetro (2X + 2Y = 100), isole Y e maximize a área X·Y. Ou lembre: com perímetro fixo, a maior área é a do **quadrado**.",
        recs_pub(161),
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Máximo de função quadrática (vértice)"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área máxima com perímetro fixo")],
        "**Objetivo:** otimizar a área de um retângulo com perímetro fixo.\n\n**O que facilita:** as alternativas são poucas e testáveis.\n\n**O que dificulta:** perceber que os 100 m são o **perímetro** (B e E usam X + Y = 100). Conferido por dois caminhos (vértice e comparação de áreas).\n\n" + FONTE_SO + "\n\n" + inep(161),
        "Dê um barbante de 40 cm a cada grupo e peça que formem retângulos diferentes, anotando as áreas numa tabela.",
        "A criação de lagostas em viveiros no mar é uma atividade de cooperativas de pescadores no litoral do Nordeste.",
        recp(*chaves(161), "obj17"),
        fontes(161, DESC_IDX)),
    "162": mc(
        "A **equação de Hill** relaciona a velocidade v de contração de um músculo com o peso p: **(p + a)(v + b) = K**, com a, b e K constantes e K > 0.\n\nA pergunta: qual o tipo de curva no plano (p; v)?",
        "Isolando v: v + b = K/(p + a) → **v = K/(p + a) − b**.\n\nÉ uma função do tipo y = K/x deslocada: o gráfico de y = K/x é uma **hipérbole**, e somar constantes só a desloca no plano. Como p e v são positivos (grandezas físicas), usa-se só um **ramo** da hipérbole. Resposta **E**.\n\nConferência: o produto (p + a)(v + b) é constante, a mesma forma de x·y = K, que define uma hipérbole equilátera.",
        {"A": "Semirreta oblíqua seria v = mp + n (relação do 1º grau); aqui p aparece no **denominador**.",
         "B": "Semirreta horizontal seria v constante, que não depende de p.",
         "C": "Parábola exigiria um termo em p² (v = ap² + bp + c).",
         "D": "Circunferência exigiria p² + v² na equação; não há quadrados."},
        "Isole v. Se p fica no **denominador** (v = K/(p + a) − b), o gráfico é uma hipérbole.",
        recs_pub(162),
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função racional e hipérbole"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Reconhecer a curva a partir da equação")],
        "**Objetivo:** reconhecer a curva associada a uma equação do tipo (x + a)(y + b) = K.\n\n**O que facilita:** basta isolar v.\n\n**O que dificulta:** o contexto biológico e o nome \"Hill\" podem assustar.\n\n" + FONTE + "\n\n" + inep(162),
        "Com uma planilha, faça o gráfico de v = 10/(p + 1) − 2 e compare com y = 1/x.",
        "A equação de Hill (1938) ainda é usada em fisiologia do exercício para descrever como a velocidade do músculo cai quando a carga aumenta.",
        recp(*chaves(162), "obj17"),
        fontes(162, DESC_IDX)),
    "163": mc(
        "Dois mirantes têm elevadores (subir/descer): elevador 1 custa **R$ 0,15 / R$ 0,10**; elevador 2, **R$ 1,80 / R$ 2,30**. Um teleférico liga os topos: do 1 para o 2 custa **R$ 2,00**; do 2 para o 1, **R$ 2,50**. Os mirantes também podem ser percorridos **a pé**, pelo chão.\n\nA pergunta: qual o menor custo para visitar os dois topos e voltar ao solo?",
        "Compare os roteiros possíveis:\n- sobe E1, teleférico 1→2, desce E2: 0,15 + 2,00 + 2,30 = **4,45**;\n- sobe E2, teleférico 2→1, desce E1: 1,80 + 2,50 + 0,10 = **4,40**;\n- sobe e desce E1, anda a pé, sobe e desce E2: 0,15 + 0,10 + 1,80 + 2,30 = **4,35**;\n- sobe E1, teleférico ida e volta, desce E1: 0,15 + 2,00 + 2,50 + 0,10 = 4,75.\n\nO menor é **R$ 4,35**, sem usar o teleférico. Resposta **C**.",
        {"A": "2,25 = 0,15 + 2,00 + 0,10: sobe E1, vai de teleférico ao mirante 2 e \"desce\" pelo preço do elevador 1, o que é impossível (do topo do mirante 2 só se desce pelo elevador 2).",
         "B": "3,90 = 1,80 + 2,00 + 0,10: sobe E2 e usa o preço do teleférico no sentido **1→2** para ir do 2 ao 1 (que custa 2,50).",
         "D": "4,40 é o roteiro sobe E2 → teleférico 2→1 → desce E1: possível, mas 5 centavos mais caro.",
         "E": "4,45 é o roteiro sobe E1 → teleférico 1→2 → desce E2: possível, mas mais caro."},
        "Liste todos os roteiros (com e sem teleférico) e some. Não esqueça que é possível ir a pé de um mirante ao outro.",
        recs_pub(163),
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de custos de roteiros"),
         cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Enumeração de possibilidades")],
        "**Objetivo:** enumerar alternativas e escolher a de menor custo.\n\n**O que facilita:** as contas são somas simples.\n\n**O que dificulta:** lembrar do roteiro sem teleférico; D e E são roteiros válidos mais caros. Todas as somas conferidas em Python.\n\n" + FONTE + "\n\n" + inep(163),
        "Peça que os alunos montem uma árvore de possibilidades com todos os roteiros e seus custos.",
        "Aplicativos de transporte comparam rotas combinando modais (ônibus, metrô, a pé) para achar a mais barata ou a mais rápida.",
        recp(*chaves(163), "obj17"),
        fontes(163, DESC_IDX)),
    "164": mc(
        "Dois motoristas, X e Y, dirigem com a **mesma velocidade constante** e digitam a mesma mensagem. A distância percorrida \"às cegas\" é **proporcional ao tempo** olhando o celular. O tempo de X é **25%** do tempo de Y.\n\nA pergunta: qual a razão entre as distâncias de X e de Y?",
        "Com velocidade constante, distância = velocidade × tempo. Como a velocidade é a mesma:\n\nd_X/d_Y = t_X/t_Y = 0,25 = **1/4**.\n\nConferência com números: se Y olha 4 s a 20 m/s, percorre 80 m; X olha 1 s e percorre 20 m: 20/80 = 1/4. Resposta **B**.",
        {"A": "5/4 = 1 + 1/4: soma os 25% ao tempo, como se X demorasse mais que Y.",
         "C": "4/3 não corresponde a um erro claro; é o inverso de 3/4.",
         "D": "4/1 é a razão **invertida** (Y para X).",
         "E": "3/4 = 1 − 1/4: usa a redução de 75% em vez da fração de 25%."},
        "Mesma velocidade: a razão entre distâncias é igual à razão entre tempos. 25% = 1/4.",
        recs_pub(164),
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Grandezas diretamente proporcionais"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Porcentagem como fração")],
        "**Objetivo:** reconhecer proporcionalidade direta e escrever uma porcentagem como razão.\n\n**O que facilita:** o texto já diz que a distância é proporcional ao tempo.\n\n**O que dificulta:** a ordem da razão (X para Y) e confundir 25% com 75%.\n\n" + FONTE + "\n\n" + inep(164),
        "Calcule com a turma quantos metros um carro a 60 km/h percorre em 3 s olhando o celular (50 m: meio campo de futebol).",
        "Campanhas de trânsito usam justamente essa conta para mostrar o risco de digitar ao volante.",
        recp(*chaves(164), "obj17"),
        fontes(164, DESC_IDX)),
    "165": mc(
        "Uma pesquisa deu **70%** para o candidato A e **30%** para B. No Gráfico 1 o eixo começa em **0**. No jornal (Gráfico 2), o eixo foi cortado e começa em **20**; os valores e as larguras das colunas são os mesmos.\n\nA pergunta: qual a diferença entre a razão (altura de B)/(altura de A) no Gráfico 1 e no Gráfico 2?",
        "1. **Gráfico 1** (eixo a partir de 0): alturas 70 e 30 → razão 30/70 = **3/7**.\n2. **Gráfico 2** (eixo a partir de 20): as colunas desenhadas têm alturas 70 − 20 = 50 e 30 − 20 = 10 → razão 10/50 = **1/5**.\n3. Diferença: 3/7 − 1/5 = 15/35 − 7/35 = **8/35**.\n\nConferência: no Gráfico 2, B parece ter 1/5 de A (20%), quando na verdade tem 3/7 (≈ 43%): por isso os leitores reclamaram. Resposta **E**.",
        {"A": "Zero seria a resposta se as razões fossem iguais; mas cortar o eixo muda as alturas desenhadas.",
         "B": "1/2 não corresponde a um erro que identificamos com esses dados.",
         "C": "1/5 é a razão no **Gráfico 2**, não a diferença entre as razões.",
         "D": "2/15 não corresponde a um erro que identificamos; seria, por exemplo, 1/3 − 1/5, mas 1/3 não é a razão de nenhum dos gráficos."},
        "No gráfico cortado, a altura **desenhada** de cada coluna é o valor menos 20. Calcule as duas razões e subtraia.",
        recs_pub(165),
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Gráfico com eixo truncado"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Subtração de frações")],
        "**Objetivo:** perceber como o corte do eixo distorce a comparação visual.\n\n**O que facilita:** valores redondos.\n\n**O que dificulta:** entender que a altura desenhada não é o valor do dado. Frações conferidas em Python; para B e D não identificamos a origem.\n\n" + FONTE + "\n\n" + inep(165),
        "Leve gráficos de jornais e da internet com eixo cortado e peça que os alunos redesenhem com o eixo começando em zero.",
        "Gráficos com eixo truncado são um recurso comum de desinformação; agências de checagem costumam apontá-los.",
        recp(*chaves(165), "obj17"),
        fontes(165, DESC_IDX)),
    "166": mc(
        "A pressão arterial é modelada por **P(t) = A + B·cos(kt)**, com A, B e k positivos e t em segundos. Num caso: pressão **mínima 78**, **máxima 120** e **90 batimentos por minuto** (um batimento = intervalo entre dois máximos).\n\nA pergunta: qual é a função?",
        "1. **A e B:** o cosseno vai de −1 a 1, então P vai de A − B a A + B. A + B = 120 e A − B = 78 → **A = 99** e **B = 21**.\n2. **Período:** 90 batimentos em 60 s → 1 batimento a cada 60/90 = **2/3 s**.\n3. **k:** o período de cos(kt) é 2π/k → 2π/k = 2/3 → **k = 3π**.\n\nP(t) = 99 + 21 cos(3πt). Resposta **A**.\n\nConferência: em t = 0, P = 120 (máximo); em t = 1/3 s, cos(π) = −1 e P = 78 (mínimo); em t = 2/3 s, P = 120 de novo.",
        {"B": "78 + 42cos(3πt) usa a mínima como A e a diferença 120 − 78 como B: a função iria de 36 a 120.",
         "C": "k = 2π corresponde a período de **1 s** (60 batimentos por minuto), não 90.",
         "D": "k = 1 dá período de 2π ≈ 6,3 s: menos de 10 batimentos por minuto.",
         "E": "Erra A e B (como em B) e o período (como em D)."},
        "A = média entre máximo e mínimo; B = metade da diferença. Período = 60/90 s; k = 2π/período.",
        recs_pub(166),
        [cl(MAT, "Conhecimentos algébricos", "relações no ciclo trigonométrico e funções trigonométricas", "Parâmetros de P(t) = A + B·cos(kt)"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Frequência e período")],
        "**Objetivo:** determinar amplitude, valor médio e período de uma função trigonométrica a partir de dados reais.\n\n**O que facilita:** as alternativas separam bem cada erro.\n\n**O que dificulta:** passar de batimentos por minuto para período em segundos e depois para k. Conferido calculando P em t = 0, 1/3 e 2/3.\n\n" + FONTE + "\n\n" + inep(166),
        "Peça que os alunos meçam a própria frequência cardíaca e escrevam a função com os seus dados (usando 120 × 80 como referência de pressão).",
        "A pressão 12 por 8 (120 × 80 mmHg) é a referência popular; monitores de pressão medem exatamente o máximo e o mínimo da função.",
        recp(*chaves(166), "obj17"),
        fontes(166, DESC_IDX)),
    "167": mc(
        "Um melão esférico de **diâmetro 10 cm** (raio 5) vai ter uma **calota** cortada para apoiá-lo na mesa. O raio **r** do círculo de corte deve ser de **pelo menos 3 cm** (estabilidade), mas o chefe quer **a maior área possível** para os doces (ou seja, cortar a menor calota possível). h é a altura da calota retirada.\n\nA pergunta: qual deve ser h?",
        "1. Seja d a distância do centro O ao plano de corte. Pelo teorema de Pitágoras no triângulo OAB: 5² = d² + r².\n2. Para cortar o **mínimo** com r ≥ 3, usa-se **r = 3**: d² = 25 − 9 = 16 → **d = 4 cm**.\n3. A altura da calota é h = raio − d = 5 − 4 = **1 cm**.\n\nConferência: com h = 1 cm, o círculo de corte tem r = √(25 − 4²) = 3 cm, exatamente o mínimo; qualquer h maior tiraria mais melão (menos área para os doces). Resposta **C**.",
        {"A": "5 − √91/2 sai de usar **1,5 cm** como raio do corte (tomando 3 cm como diâmetro): √(25 − 2,25) = √91/2. Dá um corte com r menor que 3 cm.",
         "B": "10 − √91 sai de usar **10 cm** (o diâmetro) como raio da esfera: √(100 − 9) = √91.",
         "D": "4 cm é a distância do **centro** ao plano de corte (d), não a altura da calota.",
         "E": "5 cm é o raio: cortar com h = 5 tiraria **meio melão**, muito além do necessário."},
        "Desenhe o triângulo retângulo com hipotenusa = raio da esfera (5), um cateto = r (3) e o outro = distância do centro ao corte. A altura da calota é 5 menos essa distância.",
        recs_pub(167),
        [cl(MAT, "Conhecimentos geométricos", "relações métricas nos triângulos", "Teorema de Pitágoras na esfera"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Calota esférica e seção plana da esfera")],
        "**Objetivo:** relacionar raio da esfera, raio da seção e altura da calota.\n\n**O que facilita:** os números formam o triângulo 3-4-5.\n\n**O que dificulta:** interpretar \"maior área para os doces\" como cortar o mínimo, e não confundir d com h. Os valores de A e B foram reproduzidos em Python a partir dos erros descritos.\n\n" + FONTE + "\n\n" + inep(167),
        "Corte uma laranja a alturas diferentes e meça o raio da seção; compare com a fórmula r² = R² − d².",
        "O mesmo cálculo é usado no projeto de cúpulas e tanques esféricos, para saber o tamanho da abertura a cada altura.",
        recp(*chaves(167), "obj17"),
        fontes(167, DESC_IDX)),
    "168": mc(
        "Uma abóbada da Igreja da Pampulha (Niemeyer) tem forma de **parábola**. Na vista frontal (com medidas hipotéticas): a base vai de **5 m à esquerda a 5 m à direita** do eixo central; a **4 m** do eixo, a parábola está a **3 m** de altura (topo de uma porta retangular).\n\nA pergunta: qual a altura máxima **H** da abóbada?",
        "Coloque o eixo y no centro: a parábola corta o chão em x = −5 e x = 5 e tem vértice em (0, H).\n\n1. Forma: y = H(1 − x²/25) (zera em ±5 e vale H em 0).\n2. No ponto (4, 3): 3 = H(1 − 16/25) = H · 9/25 → **H = 25/3 m** (≈ 8,33 m).\n\nConferência pela forma fatorada: y = a(x − 5)(x + 5); com (4, 3): 3 = a(−1)(9) → a = −1/3; em x = 0: y = −1/3 · (−25) = **25/3**. Resposta **D**.",
        {"A": "16/3 não corresponde a um erro que identificamos com esses dados.",
         "B": "31/5 também não corresponde a um erro identificado.",
         "C": "25/4 sai de **trocar** as medidas 3 e 4 (usar o ponto (3, 4)): 4 = H(1 − 9/25) → H = 25/4.",
         "E": "75/2 não corresponde a um erro identificado; é muito alto para uma abóbada com 3 m de porta a 1 m da borda."},
        "Use a forma fatorada y = a(x − 5)(x + 5), ache a com o ponto (4, 3) e calcule y em x = 0.",
        recs_pub(168),
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Parábola pelas raízes e um ponto"),
         cl(MAT, "Conhecimentos algébricos/geométricos", "plano cartesiano", "Escolha de eixos para modelar uma figura")],
        "**Objetivo:** determinar uma função quadrática a partir das raízes e de um ponto.\n\n**O que facilita:** a simetria permite pôr o vértice no eixo y.\n\n**O que dificulta:** montar o sistema de coordenadas a partir da figura. Resultado obtido por dois caminhos; C reproduzido trocando 3 e 4; para A, B e E não identificamos a origem.\n\n" + FONTE + "\n\n" + inep(168),
        "Fotografe arcos e pontes, sobreponha uma malha quadriculada e ajuste uma parábola usando três pontos.",
        "O Conjunto Moderno da Pampulha, com a igreja de São Francisco de Assis, é Patrimônio Mundial da Unesco desde 2016.",
        recp(*chaves(168), "obj17"),
        fontes(168, DESC_IDX)),
    "169": mc(
        "Dois gráficos de setores mostram o tempo (minutos) gasto em cinco sites na sexta e no sábado: X **12 → 21**; Y **30 → 51**; Z **10 → 11**; W **38 → 57**; U **40 → 56**.\n\nA pergunta: em qual site foi a **maior taxa de aumento**?",
        "Taxa de aumento = aumento ÷ valor inicial:\n- **X**: 9/12 = **75%**\n- Y: 21/30 = 70%\n- Z: 1/10 = 10%\n- W: 19/38 = 50%\n- U: 16/40 = 40%\n\nA maior taxa é a de **X**. Resposta **A**.\n\nConferência pelo fator multiplicativo: X × 1,75; Y × 1,70; W × 1,50; U × 1,40; Z × 1,10.",
        {"B": "Y tem o **maior aumento absoluto** (21 minutos), mas sobre uma base maior: taxa de 70%.",
         "C": "Z quase não mudou (10%).",
         "D": "W tem o **maior tempo** no sábado (57 min), mas a taxa é 50%.",
         "E": "U tem o maior tempo na sexta (40 min) e taxa de 40%."},
        "Taxa de aumento é **relativa**: divida o aumento pelo valor de sexta. Não compare só as diferenças.",
        recs_pub(169),
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Taxa de variação percentual"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráficos de setores")],
        "**Objetivo:** distinguir aumento absoluto de taxa (relativa) de aumento.\n\n**O que facilita:** os valores estão escritos nos gráficos.\n\n**O que dificulta:** B (maior aumento absoluto) e D (maior valor) atraem quem não calcula a taxa. Taxas conferidas em Python.\n\n" + FONTE + "\n\n" + inep(169),
        "Use o tempo de tela do celular dos próprios alunos em dois dias e calcule as taxas de aumento por aplicativo.",
        "Os celulares mostram relatórios semanais de tempo de tela com variações percentuais, como na questão.",
        recp(*chaves(169), "obj17"),
        fontes(169, DESC_IDX)),
    "170": mc(
        "Um termômetro de máxima e mínima tem duas colunas. Na **esquerda**, a escala cresce **de cima para baixo** (−30 a 50 °C); na **direita**, cresce **de baixo para cima** (−30 a 50 °C). Leitura: **mínima** = nível inferior do filete preto da **esquerda**; **máxima** = nível inferior do filete preto da **direita**; temperatura **atual** = topo dos filetes cinza.\n\nA pergunta: qual a temperatura máxima mais aproximada?",
        "Na coluna da **direita**, o filete preto desce do 50 até um pouco **abaixo da marca de 20 °C**. Como nessa coluna os números crescem de baixo para cima, um ponto logo abaixo do 20 corresponde a cerca de **19 °C**.\n\nConferência: a máxima do dia deve ser maior que a temperatura atual e que a mínima; a mínima (nível inferior do filete preto da esquerda) fica entre −10 e 0, perto de **−5 °C**, e a temperatura atual (topo dos filetes cinza) fica perto de **7 °C a 8 °C** nas **duas** colunas, como deve ser: 19 °C é coerente. Resposta **E**.",
        {"A": "5 °C é o valor da **mínima** sem o sinal: o filete preto da esquerda termina entre −10 e 0, em cerca de **−5 °C**. Além disso, a pergunta é a máxima.",
         "B": "7 °C corresponde ao topo dos filetes cinza (≈ 7 °C a 8 °C nas duas colunas), ou seja, à temperatura **atual**.",
         "C": "13 °C sai de ler o topo do filete cinza da **direita** na escala da **esquerda** (que cresce para baixo): ali ele fica perto de 13. Na escala certa (a da direita), esse ponto vale cerca de 7 °C, a temperatura atual.",
         "D": "15 °C não corresponde a nenhum filete da figura; não identificamos uma leitura que leve a esse valor."},
        "Use a coluna da **direita** e lembre que ali os números **crescem para cima**: logo abaixo do 20 é um pouco menos que 20.",
        recs_pub(170),
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Leitura de escala numérica invertida"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Leitura de instrumento de medida")],
        "**Objetivo:** ler corretamente um instrumento com duas escalas em sentidos opostos.\n\n**O que facilita:** as regras de leitura estão no texto.\n\n**O que dificulta:** as escalas invertidas e as várias marcas (mínima, máxima, atual). Leituras feitas na figura da prova, com as posições dos filetes medidas na imagem (mínima ≈ −5 °C, atual ≈ 7,5 °C nas duas colunas, máxima ≈ 19 °C); para D (15 °C) não identificamos a origem.\n\n" + FONTE + "\n\n" + inep(170),
        "Leve um termômetro de máxima e mínima (ou fotos dele) e peça leituras em dias diferentes.",
        "Estações meteorológicas registram máximas e mínimas diárias; os termômetros de máxima e mínima eram o padrão antes dos sensores digitais.",
        recp(*chaves(170), "obj17"),
        fontes(170, DESC_IDX)),
}

salvar(PROVA, F)

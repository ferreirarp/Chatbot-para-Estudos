#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 142 a 151."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D2_CD7"
MAT = "Matemática"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2025/enem-dia-2-16-11-2025-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2025"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2025/segundo-dia/{s}/"
APR = "https://aprovatotal.com.br/?p={p}"
W = "https://pt.wikipedia.org/wiki/"

for n in (143, 144, 145, 146, 148, 149, 150):
    novo(f"pol{n}", f"Resolução da questão {n} (caderno azul, Poliedro)", POL.format(n=n), "comentario")
D = {
    142: "velocidade-de-referencia-em-megabyte-por-segundo-ser-adotada-por-essa-empresa-e",
    144: "qual-e-quantidade-de-cores-utilizadas-para-pintar-o-prototipo",
    147: "segundo-essa-estimativa-o-numero-de-matriculas-no-curso-de-frances-para-o-ano-de-2025-sera",
    149: "quantos-vertices-tem-esse-poliedro",
    151: "o-codigo-de-identificacao-desse-visitante-e",
}
for n, s in D.items():
    novo(f"des{n}", f"Questão {n} comentada (Descomplica)", DES.format(s=s), "comentario")
A = {142: 61382, 144: 61384, 147: 61391, 149: 61393, 151: 61395}
for n, p in A.items():
    novo(f"apr{n}", f"Questão {n} resolvida (Aprova Total)", APR.format(p=p), "comentario")
novo("mediana", "Mediana (estatística)", W + "Mediana_(estat%C3%ADstica)", "wikipedia")
novo("moda", "Moda (estatística)", W + "Moda_(estat%C3%ADstica)", "wikipedia")
novo("media", "Média", W + "M%C3%A9dia", "wikipedia")
novo("poliedro", "Poliedro (inclui a relação de Euler)", W + "Poliedro", "wikipedia")
novo("regra3", "Regra de três", W + "Regra_de_tr%C3%AAs", "wikipedia")
novo("regra3c", "Regra de três composta", W + "Regra_de_tr%C3%AAs_composta", "wikipedia")
novo("escala", "Escala cartográfica", W + "Escala_cartogr%C3%A1fica", "wikipedia")
novo("proporcao_direta", "Proporção direta", W + "Propor%C3%A7%C3%A3o_direta", "wikipedia")
novo("proporcao_inversa", "Proporção inversa", W + "Propor%C3%A7%C3%A3o_inversa", "wikipedia")

F = {
    "142": mc(
        "Uma empresa vai adotar como padrão a **mediana** das velocidades de referência de **dez cidades**: 390, 380, 320, 390, 340, 380, 390, 400, 350 e 360 MB/s.\n\nA pergunta: qual será a velocidade adotada?",
        "**1. Ordene:** 320, 340, 350, 360, **380, 380**, 390, 390, 390, 400.\n\n**2. Com 10 valores (quantidade par)**, a mediana é a média dos dois do meio (5º e 6º): (380 + 380) ÷ 2 = **380 MB/s**. Resposta **C**.",
        {"A": "360 é o 4º valor da lista ordenada; ficou uma posição antes do meio.",
         "B": "370 é a **média aritmética** (3 700 ÷ 10), não a mediana.",
         "D": "390 é a **moda** (o valor que mais se repete), não a mediana.",
         "E": "400 é o maior valor da tabela."},
        "Mediana = valor do **meio** da lista **ordenada**. Com quantidade par, faça a média dos dois centrais. Não confunda com média (soma ÷ quantidade) nem com moda (o mais frequente).",
        [rec("mediana", "correta"), rec("media", "B"), rec("moda", "D"), rec("des142", "analise", "Descomplica"), rec("apr142", "dica", "Aprova Total")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Mediana de 10 valores (média dos dois centrais)")],
        "**Objetivo:** calcular a mediana de um conjunto com quantidade par de dados.\n\n**O que facilita:** os dois valores centrais são iguais.\n\n**O que dificulta:** esquecer de ordenar; as alternativas trazem a média (B) e a moda (D) como armadilhas.\n\n**Dados do INEP:** MT H27; fácil.",
        "Peça que a turma calcule média, mediana e moda das alturas (ou idades) da sala. Depois troque o maior valor por um número absurdo (como 3 metros) e mostre que a média muda muito e a mediana quase nada.",
        "Órgãos de estatística costumam divulgar a **mediana** da renda, e não só a média, porque poucos salários muito altos puxam a média para cima e escondem como vive a maioria.",
        recp("mediana", "media", "moda"),
        (DES.format(s=D[142]), APR.format(p=61382))),
    "143": mc(
        "Cinco alimentos da cantina e seus rótulos:\n- batata chips: 3 porções, 170 mg de sódio por porção;\n- palitos salgados: 4 porções, 501 mg;\n- biscoito multigrãos: 8 porções, 264 mg;\n- biscoito de polvilho: 6 porções, 175 mg;\n- biscoito de água e sal: 5 porções, 166 mg.\n\nA pergunta: qual tem **menos sódio no pacote inteiro**?",
        "Sódio no pacote = porções × sódio por porção:\n- batata chips: 3 × 170 = **510 mg**;\n- palitos: 4 × 501 = 2 004 mg;\n- multigrãos: 8 × 264 = 2 112 mg;\n- polvilho: 6 × 175 = 1 050 mg;\n- água e sal: 5 × 166 = 830 mg.\n\nO menor total é o da **batata chips**. Resposta **A**.",
        {"B": "Os palitos têm o **maior** sódio por porção (501 mg) e mais de 2 000 mg no pacote.",
         "C": "O multigrãos parece \"saudável\", mas tem 8 porções e o maior total (2 112 mg).",
         "D": "O polvilho tem 6 porções: 1 050 mg no pacote, o dobro da batata.",
         "E": "O biscoito de água e sal tem o menor sódio **por porção** (166 mg), mas com 5 porções chega a 830 mg. A pergunta é sobre o **pacote**."},
        "Leia o que a pergunta compara: **por porção** ou **por pacote**? Rótulos trazem valores por porção; para o pacote, multiplique.",
        [rec("proporcao_direta", "dica"), rec("pol143", "correta", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Total de sódio por pacote: porções × mg por porção"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de rótulos nutricionais")],
        "**Objetivo:** comparar quantidades totais a partir de dados por porção.\n\n**O que facilita:** multiplicações simples.\n\n**O que dificulta:** a alternativa E (menor valor por porção) e a ideia de que \"batata chips é o mais salgado\".\n\n**Dados do INEP:** MT H17; fácil.",
        "Traga embalagens reais e peça que os alunos calculem o sódio do pacote e comparem com a recomendação diária para adultos (a OMS recomenda menos de 2 000 mg de sódio por dia). Discuta porções \"irreais\" nos rótulos.",
        "Desde 2022, a Anvisa exige a rotulagem nutricional frontal (a lupa) em alimentos com muito sódio, açúcar ou gordura saturada, para facilitar a comparação na hora da compra.",
        recp("proporcao_direta"),
        (POL.format(n=143),)),
    "144": mc(
        "Um protótipo foi feito juntando um **prisma hexagonal regular reto** e um **tronco de pirâmide hexagonal reta**: a **base maior do tronco coincide** com uma base do prisma. Regra de pintura: faces **congruentes** recebem a **mesma cor**; faces não congruentes, cores **diferentes**.\n\nA pergunta: quantas cores serão usadas?",
        "Liste as faces que ficam **à mostra**:\n1. **6 retângulos** laterais do prisma (todos congruentes) → **1 cor**;\n2. **6 trapézios** laterais do tronco (todos congruentes) → **1 cor**;\n3. a **outra base do prisma** (hexágono grande) → **1 cor**;\n4. a **base menor do tronco** (hexágono pequeno) → **1 cor**.\n\nA base maior do tronco e a base do prisma em que ela se apoia ficam **coladas por dentro**: não são pintadas. Total: **4 cores**. Resposta **D**.",
        {"A": "9 cores trataria vários grupos de faces congruentes como se fossem diferentes.",
         "B": "8 cores aparece quando se conta cada tipo de face duas vezes ou se incluem as faces internas.",
         "C": "6 cores costuma vir de contar as duas faces escondidas (a base do prisma e a base maior do tronco) como pintadas.",
         "E": "3 cores junta os dois hexágonos à mostra numa cor só, mas eles têm tamanhos diferentes (não são congruentes)."},
        "Antes de contar, **desenhe o sólido** e risque as faces que ficam escondidas na junção. Depois agrupe as visíveis por congruência.",
        [rec("poliedro", "dica"), rec("des144", "correta", "Descomplica"), rec("apr144", "analise", "Aprova Total"), rec("pol144", "E", "Poliedro")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Faces de um sólido composto (prisma + tronco de pirâmide)"),
         cl(MAT, "Conhecimentos geométricos", "congruência e semelhança de triângulos", "Congruência de faces")],
        "**Objetivo:** visualizar um sólido composto sem figura e classificar suas faces por congruência.\n\n**O que facilita:** as contas são mínimas.\n\n**O que dificulta:** a questão **não tem figura**: o aluno precisa imaginar o sólido, lembrar que as faces da junção somem e que os dois hexágonos à mostra não são congruentes. Pelos dados do INEP, foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** MT H7; dificílima.",
        "Monte o sólido com cartolina (ou massinha): um prisma hexagonal e um tronco. Peça que os grupos pintem seguindo a regra e comparem quantas cores usaram. A manipulação resolve a dificuldade de imaginar a peça.",
        "Impressoras 3D são usadas para prototipagem na indústria, em próteses personalizadas e em escolas com laboratórios maker. Pensar em faces, arestas e vértices é parte do desenho dessas peças.",
        recp("poliedro"),
        (DES.format(s=D[144]), APR.format(p=61384), POL.format(n=144))),
    "145": mc(
        "O gráfico mostra a **frequência respiratória** de um praticante avançado de meditação ao longo do tempo: até t₁ fica constante em f₁; em t₁ começa a meditação; a frequência **cai** até t₂, onde chega a f₂, e depois **fica constante**.\n\nA pergunta: como se comporta a frequência a partir de t₁?",
        "Basta ler o gráfico em dois trechos:\n- **de t₁ a t₂:** a curva desce → a frequência **diminui**;\n- **depois de t₂:** a linha fica horizontal → a frequência fica **constante** em f₂.\n\nResposta **D**.",
        {"A": "Antes de t₁ ela é constante, mas a partir de t₁ ela cai. Só fica constante de novo depois de t₂.",
         "B": "Diretamente proporcional significaria crescer junto com o tempo; a frequência diminui.",
         "C": "Inversamente proporcional seria uma curva do tipo f = k/t, que nunca se estabiliza; aqui a curva fica horizontal após t₂.",
         "E": "Depois de t₂ a frequência para de diminuir; e entre t₁ e t₂ a queda é curva, não uma reta."},
        "Leia o gráfico **por trechos**: subindo, descendo ou horizontal. Só use \"proporcional\" se a relação for do tipo y = k·x ou y = k/x.",
        [rec("proporcao_inversa", "C"), rec("pol145", "correta", "Poliedro")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de gráfico: trecho decrescente seguido de trecho constante")],
        "**Objetivo:** descrever o comportamento de uma grandeza a partir de um gráfico.\n\n**O que facilita:** o gráfico é simples e as marcações t₁ e t₂ estão destacadas.\n\n**O que dificulta:** praticamente nada; foi a questão mais fácil da prova, segundo a escala do INEP.\n\n**Dados do INEP:** MT H20; facílima.",
        "Peça que os alunos meçam a própria frequência respiratória em repouso, depois de pular por 1 minuto e depois de 3 minutos de respiração lenta. Montem um gráfico coletivo e descrevam os trechos.",
        "Práticas de respiração e meditação são estudadas como apoio no controle da ansiedade. O SUS inclui a meditação entre as Práticas Integrativas e Complementares oferecidas na rede pública.",
        recp("proporcao_inversa"),
        (POL.format(n=145),)),
    "146": mc(
        "A marca de referência dos 100 metros rasos é **10,00 s**. Em 2009, **Usain Bolt** fez o recorde mundial com **9,58 s**.\n\nA pergunta: qual a diferença entre as duas marcas?",
        "10,00 − 9,58 = **0,42 s**. Resposta **B**.\n\nDica para não errar: alinhe as vírgulas e complete com zeros (10,00 e 9,58).",
        {"A": "0,02 aparece quando se subtrai só os centésimos de forma errada.",
         "C": "0,52 vem de errar o \"empresta um\" na subtração.",
         "D": "1,02 aparece quando se desalinham as casas decimais.",
         "E": "1,42 soma um inteiro a mais; 9,58 está a menos de 1 segundo de 10."},
        "Em subtração de decimais, **alinhe as vírgulas** e complete com zeros. Depois confira: 9,58 + 0,42 = 10,00.",
        [rec("pol146", "correta", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Subtração de números decimais")],
        "**Objetivo:** subtrair números decimais em um contexto esportivo.\n\n**O que facilita:** conta direta.\n\n**O que dificulta:** quase nada; erros vêm de desatenção com as casas decimais.\n\n**Dados do INEP:** MT H3; fácil.",
        "Use cronômetros de celular e peça que os alunos meçam tempos de corridas curtas no pátio. Calculem diferenças em centésimos e discutam por que, no atletismo, os tempos são medidos com precisão de centésimo de segundo.",
        "O recorde de 9,58 s, de 2009, resistiu por mais de quinze anos. No esporte de alto rendimento, melhorar alguns centésimos pode levar anos de treino e avanço em equipamentos.",
        (),
        (POL.format(n=146),)),
    "147": mc(
        "Uma escola de idiomas tem dois gráficos:\n- **2023 (porcentagens):** inglês 60%, espanhol 25%, **francês 10%**, alemão 5%;\n- **2024 (quantidades):** inglês 280, espanhol 80, francês 20, alemão 20.\n\nPara 2025, o gerente estima: **total igual ao de 2024** e **porcentagens iguais às de 2023**.\n\nA pergunta: quantas matrículas em francês em 2025?",
        "**1. Total de 2024:** 280 + 80 + 20 + 20 = **400**.\n\n**2. Porcentagem de francês em 2023:** **10%**.\n\n**3. Estimativa:** 10% de 400 = **40 matrículas**. Resposta **E**.",
        {"A": "2 seria 10% de 20: aplica a porcentagem só às matrículas de francês de 2024.",
         "B": "12 não sai da combinação dos dados pedida.",
         "C": "20 é o número de matrículas em francês **em 2024**; a estimativa usa a porcentagem de 2023.",
         "D": "22 não corresponde à regra do gerente (total de 2024 × porcentagem de 2023)."},
        "Quando o problema mistura dois gráficos, anote **o que vem de cada um**: aqui, o **total** vem de 2024 e a **porcentagem** vem de 2023.",
        [rec("des147", "correta", "Descomplica"), rec("apr147", "analise", "Aprova Total")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Combinar gráfico de setores (porcentagens) e de colunas (quantidades)"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "10% de 400")],
        "**Objetivo:** combinar informações de dois gráficos diferentes.\n\n**O que facilita:** contas simples (soma e 10%).\n\n**O que dificulta:** a alternativa C (20) atrai quem lê o valor de francês direto no gráfico de 2024.\n\n**Dados do INEP:** MT H24; fácil.",
        "Peça que os alunos refaçam a estimativa para os quatro idiomas (240, 100, 40, 20) e confiram que a soma dá 400. Discuta se a estimativa do gerente é razoável, já que a distribuição mudou de 2023 para 2024.",
        "Planejar vagas e contratações a partir de dados de anos anteriores é rotina em escolas e empresas; a escolha de quais dados usar muda bastante o resultado.",
        (),
        (DES.format(s=D[147]), APR.format(p=61391))),
    "148": mc(
        "A tela de um controle remoto mostra cinco deslocamentos de um carrinho, cada um com o comprimento **na tela** e a **escala**:\n- I: 9 cm, escala 1 : 100;\n- II: 5 cm, 1 : 300;\n- III: 5 cm, 1 : 600;\n- IV: 3 cm, 1 : 700;\n- V: 2 cm, 1 : 1 000.\n\nA pergunta: qual foi o maior deslocamento real?",
        "Escala 1 : N quer dizer que 1 cm na tela vale **N cm** de verdade. Multiplique:\n- I: 9 × 100 = 900 cm;\n- II: 5 × 300 = 1 500 cm;\n- **III: 5 × 600 = 3 000 cm**;\n- IV: 3 × 700 = 2 100 cm;\n- V: 2 × 1 000 = 2 000 cm.\n\nO maior é o **III** (30 m). Resposta **C**.",
        {"A": "O I tem o maior segmento **na tela** (9 cm), mas a escala é a menor: só 9 m reais.",
         "B": "O II dá 15 m: mesma medida na tela que o III, mas com escala menor.",
         "D": "O IV dá 21 m, menos que os 30 m do III.",
         "E": "O V tem a maior escala (1 : 1 000), mas o segmento na tela é curto: 20 m."},
        "Escala: **real = tela × N**. O maior na tela não é necessariamente o maior de verdade.",
        [rec("escala", "correta"), rec("pol148", "analise", "Poliedro")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Comprimento real a partir da escala 1 : N")],
        "**Objetivo:** converter medidas em escala e comparar os valores reais.\n\n**O que facilita:** multiplicações diretas.\n\n**O que dificulta:** o desenho maior (I) e a escala maior (V) são armadilhas visuais.\n\n**Dados do INEP:** MT H11; fácil.",
        "Use mapas do bairro em escalas diferentes (aplicativos permitem trocar o zoom e mostram a barra de escala). Peça que os alunos meçam a mesma rua em dois zooms e confiram que a distância real é a mesma.",
        "Aplicativos de mapas mudam a escala automaticamente quando damos zoom, como a tela do controle da questão. A barra de escala no canto da tela é o que permite estimar distâncias.",
        recp("escala"),
        (POL.format(n=148),)),
    "149": mc(
        "A **cúpula pentagonal giralongada** é um poliedro de Johnson (todas as faces são polígonos regulares). A figura mostra o sólido e uma **planificação**: 1 decágono, 1 pentágono, 5 quadrados e 25 triângulos.\n\nA pergunta: quantos **vértices** tem esse poliedro?",
        "Use a **relação de Euler**: V − A + F = 2.\n\n**1. Faces:** 1 + 1 + 5 + 25 = **32**.\n\n**2. Arestas:** some os lados de todas as faces e divida por 2 (cada aresta é compartilhada por duas faces):\n10 + 5 + 5 × 4 + 25 × 3 = 10 + 5 + 20 + 75 = 110 → A = 110 ÷ 2 = **55**.\n\n**3. Vértices:** V = 2 + A − F = 2 + 55 − 32 = **25**. Resposta **B**.\n\nConferência por camadas: 5 vértices no pentágono do topo + 10 no anel do meio + 10 no decágono da base = 25.",
        {"A": "21 vértices não satisfaz a relação de Euler com 32 faces e 55 arestas.",
         "C": "55 é o número de **arestas**, não de vértices.",
         "D": "80 não corresponde a nenhuma contagem correta de elementos do poliedro.",
         "E": "110 é a soma dos lados de todas as faces na planificação, antes de dividir por 2 (cada aresta foi contada duas vezes)."},
        "Para contar arestas a partir das faces: **some os lados de todas as faces e divida por 2**. Depois, Euler: **V − A + F = 2**.",
        [rec("poliedro", "correta"), rec("des149", "analise", "Descomplica"), rec("apr149", "dica", "Aprova Total"), rec("pol149", "E", "Poliedro")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Relação de Euler num poliedro de Johnson a partir da planificação")],
        "**Objetivo:** usar a planificação e a relação de Euler para contar vértices.\n\n**O que facilita:** a planificação colorida permite contar as faces por tipo.\n\n**O que dificulta:** o nome estranho do poliedro intimida, e contar vértices diretamente na figura é confuso; as alternativas C e E trazem as contagens intermediárias (arestas e lados).\n\n**Dados do INEP:** MT H8; difícil.",
        "Teste a estratégia \"lados ÷ 2 e depois Euler\" em sólidos conhecidos (cubo, pirâmide, prisma) antes de aplicar ao de Johnson. Se possível, imprima a planificação e monte o poliedro com a turma.",
        "Poliedros de faces regulares aparecem em cúpulas geodésicas, embalagens e na arquitetura. Os 92 sólidos de Johnson foram listados em 1966, e depois se provou que a lista é completa.",
        recp("poliedro"),
        (DES.format(s=D[149]), APR.format(p=61393), POL.format(n=149))),
    "150": mc(
        "Uma fábrica com **3 funcionários**, cada um trabalhando **6 h/dia**, produz **720 tijolos por dia**. Ela passa a ter **5 funcionários** trabalhando **9 h/dia**. Todos produzem a mesma quantidade por hora.\n\nA pergunta: quantos tijolos por dia serão produzidos?",
        "**1. Produção por funcionário por hora:** 720 ÷ (3 × 6) = 720 ÷ 18 = **40 tijolos**.\n\n**2. Nova produção:** 5 funcionários × 9 h × 40 = **1 800 tijolos por dia**. Resposta **D**.\n\nOu por regra de três composta: 720 × (5/3) × (9/6) = 720 × 2,5 = 1 800.",
        {"A": "800 trata uma das grandezas como inversamente proporcional; mais gente e mais horas só **aumentam** a produção.",
         "B": "1 080 considera só o aumento das horas (720 × 9/6), esquecendo os funcionários a mais.",
         "C": "1 200 considera só o aumento de funcionários (720 × 5/3), esquecendo as horas a mais.",
         "E": "2 520 não corresponde à proporção; aparece quando se somam aumentos em vez de multiplicá-los corretamente."},
        "Na regra de três composta, descubra a **produção de uma unidade** (1 funcionário, 1 hora) e depois multiplique pela nova situação.",
        [rec("regra3c", "correta"), rec("regra3", "dica"), rec("pol150", "analise", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Regra de três composta: funcionários × horas × produção"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Grandezas diretamente proporcionais")],
        "**Objetivo:** resolver um problema de proporcionalidade com três grandezas.\n\n**O que facilita:** os números se dividem bem (40 por funcionário-hora).\n\n**O que dificulta:** lembrar de aplicar os dois aumentos (B e C usam só um).\n\n**Dados do INEP:** MT H16; dificuldade mediana.",
        "Proponha que os alunos resolvam de duas formas (\"unidade\" e regra de três composta) e comparem. Depois mude o problema: e se a fábrica quisesse 2 400 tijolos com 5 funcionários, quantas horas cada um trabalharia?",
        "Tijolos ecológicos (de solo-cimento, prensados e sem queima) reduzem o uso de lenha nos fornos de olarias e são usados em programas de habitação popular.",
        recp("regra3c", "regra3"),
        (POL.format(n=150),)),
    "151": mc(
        "Cada visitante recebe um código de **7 dígitos**, da esquerda para a direita:\n- 1 dígito: **andar** (1 a 4);\n- 2 dígitos: **setor** (01 a 20);\n- 3 dígitos: **funcionário** (001 a 135);\n- 1 dígito: **manhã (0)** ou **tarde (1)**.\n\nUm visitante chegou **às 10 h** para falar com o **funcionário 109**, do **setor 08**, no **2º andar**.\n\nA pergunta: qual é o código?",
        "Monte na ordem:\n- andar: **2**;\n- setor: **08**;\n- funcionário: **109**;\n- manhã: **0**.\n\nCódigo: **2 08 109 0 → 2081090**. Resposta **D**.",
        {"A": "0109082 coloca os blocos na ordem inversa e com o turno no começo.",
         "B": "0281090 começa com o turno; o primeiro dígito deve ser o andar.",
         "C": "1010982 começa com o dígito da tarde (1) e troca a ordem dos blocos.",
         "E": "2810910 perde o zero do setor (escreve 8 em vez de 08) e desloca os outros números."},
        "Em códigos com campos de tamanho fixo, **complete com zeros à esquerda** (setor 08, não 8) e siga a ordem dada.",
        [rec("des151", "correta", "Descomplica"), rec("apr151", "analise", "Aprova Total")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Sistema de numeração posicional: código com campos de tamanho fixo"),
         cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Estrutura de códigos de identificação")],
        "**Objetivo:** montar um código seguindo regras de posição.\n\n**O que facilita:** basta seguir as instruções na ordem.\n\n**O que dificulta:** o zero à esquerda do setor (E). Foi uma das questões mais fáceis da prova.\n\n**Dados do INEP:** MT H1; facílima.",
        "Aproveite para trabalhar o princípio multiplicativo: quantos códigos diferentes esse sistema permite? (4 × 20 × 135 × 2 = 21 600.) Compare com CPF, CEP e placas de carro.",
        "Códigos com campos fixos estão em todo lugar: CEP, código de barras, CPF (com dígitos verificadores) e matrícula escolar. Cada posição carrega uma informação.",
        (),
        (DES.format(s=D[151]), APR.format(p=61395))),
}

salvar(PROVA, F)

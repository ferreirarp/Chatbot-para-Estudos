#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 161 a 170."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D2_CD7"
MAT = "Matemática"
NUM, GEO, EST, ALG = ("Conhecimentos numéricos", "Conhecimentos geométricos",
                      "Conhecimentos de estatística e probabilidade", "Conhecimentos algébricos")
FUN = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
CAV = "comprimentos, áreas e volumes"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/segundo-dia/{s}/"

# Endereços que apareceram nas buscas desta sessão
SLUG = {
    161: "o-grafico-que-mais-se-assemelha-ao-que-deve-ser-elaborado-pelo-administrador-e",
    162: "o-grafico-que-melhor-representa-essa-relacao-e",
    163: "nessa-relacao-unidade-de-medida-adequada-para-o-modulo-volumetrico-e",
    164: "qual-quantidade-maxima-de-camisetas-que-essa-pessoa-podera-levar",
    165: "o-valor-desempenho-medio-automovel-com-o-novo-motor-em-quilometro-por-litro-expresso-com-uma",
    166: "qual-dos-fornecedores-prestou-informacoes-adequadas-devendo-ser-o-escolhido-pelo-construtor-para",
    167: "nas-condicoes-apresentadas-o-reservatorio-devera-ser-construido-com-uma-altura-interna-minima-em-m",
    168: "qualis-faces-ficaraao-opostas-face-de-cor-cinza-escuro-quando-o-octaedro-reconstruido",
    169: "nessas-condicoes-o-valor-que-mais-se-aproxima-da-medida-comprimento-da-barra-em-centimetro-e",
    170: "qual-e-capacidade-volumetrica-em-milimitro-dessa-caneca",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} da prova azul do 2º dia do ENEM 2021 (Descomplica)", DESC.format(s=s), "comentario")
novo("agatha_afim", "Função afim: definição e gráfico, questões do ENEM (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/matematica-3/funcao-afim/definicao-e-grafico.php", "comentario")
novo("agatha_sist", "Matriz e sistema linear: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/algebra/matriz-e-sistema-linear.php", "comentario")
novo("profez165", "Novo motor que economiza combustível: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/matematica/um-automovel-apresenta-um-desempenho-medio-de-16-kml-um-engenheiro-desenvolveu-um-novo-motor", "comentario")
novo("agatha_areas", "Áreas e perímetros: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/plana/areas.php", "comentario")
novo("agatha_cil", "Cilindros: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/espacial/cilindros.php", "comentario")
novo("profez168", "Octaedro regular e planificação: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/matematica/num-octaedro-regular-duas-faces-sao-consideradas-opostas-quando-nao-tem-arestas-nem-vertices-em-2", "comentario")
novo("qc168", "Questão do ENEM 2021 sobre faces opostas do octaedro (QConcursos)",
     "https://www.qconcursos.com/questoes-do-enem/questoes/31fb6a65-57", "comentario")
novo("agatha_poli", "Poliedros: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/espacial/poliedros.php", "comentario")
novo("bde169", "Resolução de questões: o terremoto e o triângulo musical (Blog do Enem)",
     "https://blogdoenem.com.br/resolucao-de-questoes-o-terremoto-e-o-triangulo-musical/", "artigo")
novo("agatha_tri", "Triângulos: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/plana/triangulos.php", "comentario")
novo("tm_tronco", "Exercícios sobre tronco de cone, com gabarito explicado (Toda Matéria)",
     "https://www.todamateria.com.br/exercicios-sobre-tronco-de-cone/", "artigo")
novo("qc170", "Questão do ENEM 2021 sobre a capacidade da caneca (QConcursos)",
     "https://www.qconcursos.com/questoes-do-enem/questoes/32024708-57", "comentario")


def fontes(n, *extra):
    return (DESC.format(s=SLUG[n]),) + extra


F = {
    "161": mc(
        "Num teatro, com ingresso a **R$ 20,00** vão **200 pessoas**; a cada **R$ 1,00 de desconto**, vão **40 pessoas a mais**. Os donos só aceitam **preços inteiros**. O administrador fará um gráfico da **arrecadação em função do desconto**.\n\nA pergunta: qual gráfico se parece com o correto? (A: reta crescente contínua; B: pontos sobre uma reta crescente; C: reta decrescente; D: parábola contínua com máximo; E: pontos isolados formando uma parábola com máximo.)",
        "Com desconto x (inteiro):\n- preço: 20 − x\n- público: 200 + 40x\n- arrecadação: R(x) = (20 − x)(200 + 40x) = −40x² + 600x + 4 000\n\nÉ uma **parábola com concavidade para baixo**: começa em R(0) = 4 000, tem máximo perto de x = 7,5 (R ≈ 6 250) e chega a zero em x = 20 (ingresso grátis).\n\nComo o desconto só pode ser **inteiro**, o gráfico é formado por **pontos isolados**, não por uma curva contínua. Resposta **E**.",
        {"A": "Uma reta crescente supõe que a arrecadação sempre aumenta com o desconto; mas o produto preço × público gera termo em x² e passa por um máximo.",
         "B": "Acerta os pontos isolados (descontos inteiros), mas erra a forma: a arrecadação não cresce sem parar; ela atinge um máximo e depois cai.",
         "C": "Uma reta decrescente diz que qualquer desconto diminui a arrecadação, o que é falso para descontos pequenos (R(1) = 4 560 > 4 000).",
         "D": "Acerta a forma de parábola, mas desenha uma curva **contínua**; os preços só podem ser inteiros, então só existem pontos para x = 0, 1, 2, …"},
        "Arrecadação = **preço × quantidade**; se os dois dependem do desconto de forma linear, o produto é uma **parábola**. Variável só inteira → gráfico de **pontos**.",
        [rec("desc161", "correta", "Descomplica"), rec("agatha_afim", "dica", "Projeto Agatha")],
        [cl(MAT, ALG, FUN, "Função quadrática de arrecadação (preço × público)"),
         cl(MAT, ALG, "gráficos e funções", "Domínio discreto: gráfico de pontos isolados")],
        "**Objetivo:** modelar uma situação por função do 2.º grau e reconhecer domínio discreto.\n\n**O que facilita:** a parábola com máximo é o padrão clássico de \"preço × demanda\".\n\n**O que dificulta:** a distinção entre D e E depende de ler a frase sobre valores inteiros.\n\n**Dados do INEP:** H15 (identificar a relação de dependência entre grandezas); mediana.",
        "Monte a tabela de x = 0 a 20 com a turma (planilha ajuda) e marque os pontos num papel quadriculado. Pergunte qual desconto o administrador deveria propor (7 ou 8 reais) e por quê.",
        "Cinemas, companhias aéreas e aplicativos de transporte ajustam preços para maximizar a arrecadação; o raciocínio \"baixar o preço pode aumentar a receita\" é exatamente o da questão.",
        recp("desc161", "agatha_afim"),
        fontes(161)),
    "162": mc(
        "Um quadro define o imposto I em função do preço R:\n- R ≤ 5 000: **isento**\n- 5 000 < R ≤ 10 000: **10% de (R − 5 000)**\n- 10 000 < R ≤ 15 000: **500 + 30% de (R − 10 000)**\n\nA pergunta: qual gráfico representa essa relação?",
        "Calcule os pontos de troca:\n- De 0 a 5 000: I = 0 (segmento sobre o eixo).\n- Em R = 10 000: I = 10% × 5 000 = **500**.\n- Em R = 15 000: I = 500 + 30% × 5 000 = 500 + 1 500 = **2 000**.\n\nO gráfico é contínuo, com três segmentos de inclinações crescentes: 0, 10% e 30%. É o gráfico **A** (0 até 5 000, sobe até 500 em 10 000 e sobe mais íngreme até 2 000 em 15 000).",
        {"B": "Termina em 1 000 em R = 15 000: usa 10% também na terceira faixa (500 + 10% × 5 000 = 1 000), ignorando os 30%.",
         "C": "Começa a subir desde R = 0, ignorando a faixa de isenção, e termina em 1 000.",
         "D": "Desenha **degraus** (valores constantes por faixa), como se o imposto fosse fixo em cada faixa; mas ele cresce proporcionalmente a (R − 5 000) e (R − 10 000).",
         "E": "Não mostra o trecho isento de 0 a 5 000 e usa a mesma inclinação nas duas faixas, terminando em 1 000."},
        "Função definida por partes: calcule o valor **nos pontos de troca** (5 000, 10 000, 15 000) e veja a inclinação de cada trecho.",
        [rec("desc162", "correta", "Descomplica"), rec("agatha_afim", "analise", "Projeto Agatha")],
        [cl(MAT, ALG, "gráficos e funções", "Função definida por partes (imposto progressivo)"),
         cl(MAT, NUM, "porcentagem e juros", "Alíquotas aplicadas sobre a parcela excedente")],
        "**Objetivo:** construir o gráfico de uma função afim por partes.\n\n**O que facilita:** basta calcular três pontos.\n\n**O que dificulta:** a terceira faixa (500 + 30% do excedente); quem aplica 10% de novo chega a 1 000 (B).\n\n**Dados do INEP:** H15 (identificar a relação de dependência entre grandezas); fácil.",
        "Compare com a tabela do Imposto de Renda: peça que os alunos calculem o imposto de três salários fictícios e desenhem o gráfico. Discuta por que imposto progressivo não \"pula\" de uma faixa para outra.",
        "O Imposto de Renda brasileiro usa exatamente esse modelo: alíquotas crescentes aplicadas só sobre a parte da renda que passa de cada faixa, com isenção na primeira.",
        recp("desc162", "agatha_afim"),
        fontes(162)),
    "163": mc(
        "A relação de Newton-Laplace diz que o **módulo volumétrico** de um fluido é diretamente proporcional ao **quadrado da velocidade do som** (m/s) e à **densidade** (kg/m³), com constante adimensional (sem unidade).\n\nA pergunta: qual é a unidade do módulo volumétrico? (A) kg·m⁻²·s⁻¹; B) kg·m⁻¹·s⁻²; C) kg·m⁻⁵·s²; D) kg⁻¹·m·s²; E) kg⁻¹·m⁵·s⁻².)",
        "K = c · v² · ρ, com c sem unidade.\n\nUnidade: (m/s)² · kg/m³ = (m²/s²) · (kg/m³) = kg · m² ⁻ ³ · s⁻² = **kg·m⁻¹·s⁻²**.\n\nResposta **B**. (É a mesma unidade de pressão, o pascal, o que faz sentido: o módulo volumétrico mede a resistência à compressão.)",
        {"A": "kg·m⁻²·s⁻¹ sai de usar a velocidade **sem elevar ao quadrado**: (m/s)·(kg/m³).",
         "C": "kg·m⁻⁵·s² sai de **dividir** a densidade pelo quadrado da velocidade: (kg/m³) ÷ (m²/s²).",
         "D": "kg⁻¹·m·s² é o **inverso** da resposta: 1 ÷ (v²·ρ).",
         "E": "kg⁻¹·m⁵·s⁻² sai de dividir v² pela densidade: (m²/s²) ÷ (kg/m³)."},
        "\"Diretamente proporcional a A e a B\" → **multiplica** as unidades. Some os expoentes de cada unidade.",
        [rec("desc163", "correta", "Descomplica")],
        [cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Análise dimensional com potências de unidades"),
         cl("Física", "Conhecimentos básicos e fundamentais", "Sistema Internacional de Unidades", "Unidade do módulo volumétrico (Pa = kg·m⁻¹·s⁻²)")],
        "**Objetivo:** fazer análise dimensional a partir de uma relação de proporcionalidade.\n\n**O que facilita:** não é preciso conhecer o conceito físico, só operar potências.\n\n**O que dificulta:** expoentes negativos; cada distrator corresponde a um erro de montagem (todos conferidos).\n\n**Dados do INEP:** H10 (identificar relações entre grandezas e unidades de medida); mediana.",
        "Peça que os alunos deduzam a unidade de grandezas conhecidas (força = massa × aceleração → kg·m·s⁻²; pressão = força ÷ área) e comparem com o resultado da questão.",
        "Engenheiros usam análise dimensional para conferir fórmulas: se as unidades dos dois lados não batem, a fórmula está errada antes mesmo de testar números.",
        recp("desc163"),
        fontes(163)),
    "164": mc(
        "Uma mala despachada pode ter até **10 kg**. Em duas viagens, a pessoa chegou a exatamente 10 kg com:\n- Viagem I: 12 camisetas, 4 calças, 3 sapatos\n- Viagem II: 18 camisetas, 3 calças, 2 sapatos\n\nAgora ela quer levar **2 calças, 1 sapato** e o **máximo de camisetas**, chegando a 10 kg (itens iguais têm massas iguais).\n\nA pergunta: quantas camisetas?",
        "Compare as duas viagens (ambas 10 kg): da I para a II, saem 1 calça e 1 sapato e entram 6 camisetas. Então **1 calça + 1 sapato = 6 camisetas** (em massa).\n\nPartindo da viagem II (18 camisetas, 3 calças, 2 sapatos), troque mais 1 calça + 1 sapato por 6 camisetas: **24 camisetas, 2 calças, 1 sapato** = 10 kg.\n\nResposta **B**.\n\n(Algebricamente: −1 × viagem I + 2 × viagem II = 24 camisetas + 2 calças + 1 sapato = −10 + 20 = 10 kg.)",
        {"A": "22 camisetas ficariam abaixo de 10 kg; não encontramos um erro comum que leve exatamente a esse valor.",
         "C": "26 camisetas passariam de 10 kg (24 já completam o peso). Não encontramos um erro comum que leve exatamente a 26.",
         "D": "33 não sai de nenhuma combinação simples das duas viagens que resulte em 2 calças e 1 sapato; ultrapassaria o limite.",
         "E": "39 também ultrapassaria muito o limite; não encontramos um erro comum que leve a esse número."},
        "Compare as duas situações de mesmo peso: a **diferença** entre elas mostra uma troca equivalente (aqui, 1 calça + 1 sapato = 6 camisetas).",
        [rec("desc164", "correta", "Descomplica"), rec("agatha_sist", "analise", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos algébricos/geométricos", "paralelismo e perpendicularidade, sistemas de equações", "Sistema indeterminado resolvido por combinação de equações"),
         cl(MAT, ALG, "equações e inequações", "Equivalência de massas por diferença")],
        "**Objetivo:** usar combinação de equações sem precisar achar cada massa.\n\n**O que facilita:** a diferença entre as viagens dá a troca direto.\n\n**O que dificulta:** o sistema tem três incógnitas e duas equações; quem tenta achar cada massa se perde. Os distratores não correspondem a erros que conseguimos reproduzir.\n\n**Dados do INEP:** H22 (utilizar conhecimentos algébricos/geométricos como recurso para a construção de argumentação); fácil.",
        "Use uma balança de dois pratos (ou um aplicativo de simulação) com objetos de massas desconhecidas: os alunos descobrem equivalências comparando combinações, sem saber a massa de cada um.",
        "Companhias aéreas brasileiras cobram por bagagem despachada desde 2017; montar a mala no limite do peso virou cálculo comum para quem viaja.",
        recp("desc164", "agatha_sist"),
        fontes(164)),
    "165": mc(
        "Um carro faz **16 km/L**. Um novo motor economiza **0,1 L a cada 20 km** em relação ao antigo.\n\nA pergunta: qual o novo desempenho, em km/L, com uma casa decimal?",
        "**Antigo:** para 20 km gasta 20 ÷ 16 = **1,25 L**.\n\n**Novo:** gasta 1,25 − 0,1 = **1,15 L** para 20 km.\n\n**Desempenho novo:** 20 ÷ 1,15 ≈ **17,4 km/L**. Resposta **D**.",
        {"A": "15,9 é 16 − 0,1: subtrai a economia de combustível do **rendimento**, grandezas diferentes (litros e km/L).",
         "B": "16,1 é 16 + 0,1: soma litros a km/L, sem converter.",
         "C": "16,4 não corresponde a nenhuma conta natural com os dados; não encontramos um erro comum que leve exatamente a esse valor.",
         "E": "18,0 sai de somar 0,1 × 20 = 2 ao rendimento (16 + 2), misturando litros economizados com quilômetros por litro."},
        "Desempenho (km/L) = distância ÷ litros. Calcule os **litros** gastos antes e depois numa mesma distância (20 km).",
        [rec("desc165", "correta", "Descomplica"), rec("profez165", "analise", "Profez")],
        [cl(MAT, NUM, "razões e proporções", "Desempenho em km/L e consumo em litros"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Grandezas inversamente proporcionais: litros × rendimento")],
        "**Objetivo:** trabalhar com razão (km/L) e sua inversa (L/km).\n\n**O que facilita:** os números dão contas exatas até o fim.\n\n**O que dificulta:** a tentação de somar ou subtrair 0,1 direto no rendimento (A e B, conferidos).\n\n**Dados do INEP:** H12 (resolver situação-problema que envolva medidas de grandezas); mediana.",
        "Peça que os alunos comparem dois carros reais pela etiqueta do Inmetro (km/L) e calculem quantos litros cada um gasta numa viagem de 300 km. Mostre que diferença pequena em km/L vira muitos litros em distâncias grandes.",
        "O Programa Brasileiro de Etiquetagem Veicular (Inmetro) informa o consumo em km/L dos carros vendidos no país, para o consumidor comparar modelos.",
        recp("desc165", "profez165"),
        fontes(165)),
    "166": mc(
        "Um contêiner (paralelepípedo) teria as **quatro paredes** pintadas dos dois lados e o **piso** pintado por dentro. O projeto mudou: **comprimento e largura dobraram**, a **altura** ficou igual. Cinco fornecedores deram estimativas diferentes da nova quantidade de tinta (I: dobro e dobro; II: dobro para paredes e quádruplo para o piso; III: quádruplo e quádruplo; IV: quádruplo para paredes e dobro para piso; V: oito vezes para paredes e quatro para piso).\n\nA pergunta: qual fornecedor acertou?",
        "**Piso:** área = comprimento × largura. Dobrando os dois: (2c)(2l) = 4cl → **4 vezes**.\n\n**Paredes:** área total = perímetro × altura = 2(c + l)·h. Dobrando c e l: 2(2c + 2l)·h = 2 × [2(c + l)h] → **o dobro**.\n\nTinta é proporcional à área: paredes ×2 e piso ×4. **Fornecedor II**. Resposta **B**.",
        {"A": "O fornecedor I acerta as paredes, mas o piso cresce nas **duas** direções: quadruplica.",
         "C": "O fornecedor III aplica ×4 também às paredes, mas a altura não mudou: a área das paredes só dobra.",
         "D": "O fornecedor IV troca os fatores: paredes ×2 e piso ×4, não o contrário.",
         "E": "O fornecedor V usa ×8 nas paredes (fator de volume, 2 × 2 × 2), mas a altura não mudou e paredes são áreas."},
        "Área de retângulo com os **dois** lados dobrados → ×4. Com **um** lado dobrado (a altura fica) → ×2.",
        [rec("desc166", "correta", "Descomplica"), rec("agatha_areas", "analise", "Projeto Agatha")],
        [cl(MAT, GEO, CAV, "Variação de áreas de paredes e piso ao dobrar dimensões"),
         cl(MAT, GEO, "grandezas, unidades de medida e escalas", "Razão de áreas ao ampliar duas dimensões")],
        "**Objetivo:** analisar o efeito de mudanças de dimensão sobre áreas.\n\n**O que facilita:** o raciocínio é qualitativo.\n\n**O que dificulta:** separar o piso (duas dimensões mudam) das paredes (só uma muda).\n\n**Dados do INEP:** H9 (utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos); mediana.",
        "Use uma caixa de sapato: calcule área do fundo e das laterais; depois imagine (ou monte) uma caixa com comprimento e largura dobrados e mesma altura. Compare as áreas e os volumes (×4).",
        "Contêineres marítimos adaptados viraram casas, lojas e escritórios; o orçamento de pintura e isolamento depende exatamente dessas áreas.",
        recp("desc166", "agatha_areas"),
        fontes(166)),
    "167": mc(
        "Um povoado de **100 habitantes** precisa de um reservatório cilíndrico de **5 m de diâmetro interno** que atenda a demanda por **7 dias**. O consumo médio é de **120 L por pessoa por dia**. Use π = 3.\n\nA pergunta: qual a altura interna mínima do reservatório?",
        "**Volume necessário:** 100 × 120 × 7 = 84 000 L = **84 m³**.\n\n**Área da base:** r = 2,5 m → π·r² = 3 × 6,25 = **18,75 m²**.\n\n**Altura:** h = 84 ÷ 18,75 = **4,48 m**. Resposta **D**.",
        {"A": "1,12 m sai de usar o **diâmetro** (5) como raio: 3 × 25 × h = 84 → h = 1,12.",
         "B": "3,10 m não corresponde a nenhuma conta natural com os dados; não encontramos um erro comum que leve a esse valor.",
         "C": "4,35 m também não sai de um erro que conseguimos reproduzir; usando π = 3,14 em vez de 3 daria cerca de 4,28 m.",
         "E": "5,60 m sai de usar π·d (ou 2πr) no lugar de π·r²: 84 ÷ (3 × 5) = 5,6. Isso é o comprimento da circunferência, não a área da base."},
        "Volume do cilindro = **π·r²·h**. Raio é **metade** do diâmetro. 1 m³ = 1 000 L.",
        [rec("desc167", "correta", "Descomplica"), rec("agatha_cil", "analise", "Projeto Agatha")],
        [cl(MAT, GEO, CAV, "Volume do cilindro e conversão m³ ↔ litros"),
         cl(MAT, NUM, "razões e proporções", "Consumo per capita multiplicado por pessoas e dias")],
        "**Objetivo:** dimensionar um cilindro a partir de um volume necessário.\n\n**O que facilita:** π = 3 e números redondos.\n\n**O que dificulta:** a informação do consumo diário está junto da figura, e a conversão litros → m³; confundir raio e diâmetro leva a A (conferido).\n\n**Dados do INEP:** H14 (avaliar proposta de intervenção na realidade utilizando conhecimentos geométricos); mediana.",
        "Calcule com a turma o consumo de água da escola numa semana (pela conta de água) e dimensione uma caixa d'água cilíndrica para guardar esse volume.",
        "Programas de cisternas no Semiárido brasileiro dimensionam reservatórios pela mesma conta: consumo por pessoa × número de pessoas × dias sem chuva.",
        recp("desc167", "agatha_cil"),
        fontes(167)),
    "168": mc(
        "Num **octaedro regular**, duas faces são **opostas** quando não têm aresta nem vértice em comum. A figura mostra uma planificação com uma face **cinza escuro** e quatro faces numeradas (1, 2, 3 e 4).\n\nA pergunta: qual(is) face(s) fica(m) oposta(s) à cinza quando o octaedro é montado?",
        "**1. Quantas faces opostas?** Cada face do octaedro tem exatamente **uma** face oposta (as 8 faces formam 4 pares paralelas). Isso já elimina A e B, que listam mais de uma.\n\n**2. Qual delas?** Ao dobrar a planificação, as faces 1, 2 e 3 acabam encostando na face cinza por algum vértice; a única que não toca a cinza nem por vértice é a **face 4**. Resposta **E**.\n\n(A identificação da face 4 segue as resoluções consultadas e o gabarito oficial; a melhor forma de conferir é recortar e montar a planificação.)",
        {"A": "Um octaedro tem só **uma** face oposta a cada face; quatro faces opostas é impossível.",
         "B": "Também lista duas faces; cada face tem uma única oposta.",
         "C": "A face 1, ao montar o sólido, compartilha ao menos um vértice com a face cinza, segundo as resoluções.",
         "D": "A face 2 também compartilha vértice com a face cinza no sólido montado."},
        "No octaedro regular, cada face tem **uma** oposta (paralela). Recortar e montar a planificação é a melhor conferência.",
        [rec("desc168", "correta", "Descomplica"), rec("profez168", "analise", "Profez"), rec("qc168", "A", "QConcursos")],
        [cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Planificação do octaedro regular e faces opostas"),
         cl(MAT, GEO, "posições de retas", "Faces paralelas em poliedros")],
        "**Objetivo:** visualizar a montagem de um poliedro a partir da planificação.\n\n**O que facilita:** saber que cada face tem uma só oposta elimina A e B.\n\n**O que dificulta:** a visualização espacial; não há conta.\n\n**Dados do INEP:** H7 (identificar características de figuras planas ou espaciais); mediana.\n\n**Fontes:** a escolha entre as faces 1, 2 e 4 segue as resoluções consultadas (Descomplica, Profez, QConcursos) e o gabarito oficial; nesta ficha não reconstruímos o sólido em 3D.",
        "Imprima a planificação da questão, peça que os alunos pintem a face cinza e numerem as outras, recortem e montem. Depois verifiquem com um lápis atravessando o octaedro de uma face à oposta.",
        "Dados de RPG de oito faces (d8) são octaedros: nas versões padrão, faces opostas somam 9, regra que depende de saber quais faces são opostas.",
        recp("desc168", "profez168", "agatha_poli"),
        fontes(168)),
    "169": mc(
        "Miniaturas de um **triângulo** (instrumento) são feitas a partir de peças com a forma de um **triângulo equilátero de altura h = 8 cm**; depois os cantos são deformados e um vértice é cortado, sem perda de material. O comprimento da barra é o **perímetro** do triângulo. Use √3 ≈ 1,7.\n\nA pergunta: qual valor mais se aproxima do comprimento da barra?",
        "No triângulo equilátero de lado ℓ, a altura é h = ℓ√3/2.\n\nℓ = 2h/√3 = 2h√3/3 = 16 × 1,7 ÷ 3 ≈ **9,07 cm**.\n\nPerímetro = 3ℓ = 2h√3 = 16 × 1,7 = **27,2 cm** → a alternativa mais próxima é **27,18**. Resposta **D**.\n\n(Sem racionalizar, 16 ÷ 1,7 ≈ 9,41 e 3 × 9,41 ≈ 28,2; mesmo assim, a opção mais próxima continua sendo 27,18.)",
        {"A": "9,07 é o **lado** do triângulo, não o perímetro: faltou multiplicar por 3.",
         "B": "13,60 sai de tomar o lado como h·√3 = 8 × 1,7 (fórmula da altura invertida).",
         "C": "20,40 sai de calcular o perímetro com lado = h·√3/2 (3 × 8 × 1,7 ÷ 2): a fórmula da altura aplicada ao contrário.",
         "E": "36,24 é 4 × 9,06: quatro lados em vez de três."},
        "Triângulo equilátero: **h = ℓ√3/2**, logo ℓ = 2h/√3. Perímetro = 3ℓ = **2h√3**.",
        [rec("desc169", "correta", "Descomplica"), rec("bde169", "analise", "Blog do Enem"), rec("agatha_tri", "dica", "Projeto Agatha")],
        [cl(MAT, GEO, "relações métricas nos triângulos", "Altura e lado do triângulo equilátero"),
         cl(MAT, GEO, CAV, "Perímetro com aproximação de √3")],
        "**Objetivo:** relacionar altura e lado no triângulo equilátero.\n\n**O que facilita:** a aproximação √3 = 1,7 é dada.\n\n**O que dificulta:** isolar ℓ e lembrar de multiplicar por 3; o lado (A) aparece como alternativa (conferido).\n\n**Dados do INEP:** H8 (resolver situação-problema que envolva conhecimentos geométricos de espaço e forma); mediana.",
        "Peça que os alunos dobrem um triângulo equilátero de papel ao meio para ver a altura e o triângulo retângulo 30°-60°-90°. Pelo teorema de Pitágoras, deduzam h = ℓ√3/2.",
        "Brindes promocionais em metal (chaveiros, miniaturas de instrumentos) são orçados pelo comprimento de barra usado, exatamente como na questão.",
        recp("desc169", "bde169", "agatha_tri"),
        fontes(169)),
    "170": mc(
        "Uma caneca tem forma de **tronco de cone**: topo com diâmetro **D = 10 cm**, base com **d = 8 cm** e altura **h = 12 cm**. Use π = 3 e 1 cm³ = 1 mL.\n\nA pergunta: qual é a capacidade da caneca, em mL?",
        "Raios: R = 5 cm e r = 4 cm.\n\nVolume do tronco de cone: V = (π·h/3)·(R² + R·r + r²)\n\nV = (3 × 12 ÷ 3) × (25 + 20 + 16) = 12 × 61 = **732 cm³ = 732 mL**. Resposta **C**.\n\n(Outro caminho: cone inteiro menos a ponta. O cone completo teria altura 60 cm e volume 1 500; a ponta retirada, altura 48 cm e volume 768; 1 500 − 768 = 732.)",
        {"A": "216 mL não corresponde a nenhum erro que conseguimos reproduzir; a caneca é mais larga que um cilindro de raio 4 cm e altura 12 cm (3 × 16 × 12 = 576 mL), então 216 mL é pequeno demais.",
         "B": "408 mL também não sai de um erro comum que conseguimos reproduzir; fica abaixo até do volume de um cilindro com a base menor (3 × 16 × 12 = 576 mL).",
         "D": "2 196 mL é 3 × 732: a fórmula **sem dividir por 3** (π·h·(R² + Rr + r²)).",
         "E": "2 928 mL sai de usar os **diâmetros** no lugar dos raios: (3 × 12 ÷ 3) × (100 + 80 + 64) = 12 × 244."},
        "Tronco de cone: V = **(πh/3)(R² + Rr + r²)**, com **raios**. Ou: cone grande menos cone pequeno.",
        [rec("desc170", "correta", "Descomplica"), rec("qc170", "analise", "QConcursos"), rec("tm_tronco", "dica", "Toda Matéria")],
        [cl(MAT, GEO, CAV, "Volume do tronco de cone"),
         cl(MAT, GEO, "congruência e semelhança de triângulos", "Semelhança para obter a altura do cone completo")],
        "**Objetivo:** calcular o volume de um tronco de cone.\n\n**O que facilita:** π = 3 e raios inteiros.\n\n**O que dificulta:** lembrar a fórmula (ou montar a diferença de cones); esquecer o /3 leva a D e usar diâmetros leva a E (contas conferidas).\n\n**Dados do INEP:** H8 (resolver situação-problema que envolva conhecimentos geométricos de espaço e forma); difícil.",
        "Leve copos plásticos (que são troncos de cone), meça os diâmetros e a altura, calcule o volume e confira enchendo com água e uma proveta ou copo medidor.",
        "Copos descartáveis, baldes e vasos de planta têm forma de tronco de cone para poderem ser empilhados; o volume anunciado na embalagem vem dessa fórmula.",
        recp("desc170", "qc170", "tm_tronco"),
        fontes(170)),
}

salvar(PROVA, F)

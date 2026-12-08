#!/usr/bin/env python3
"""ENEM 2020, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 171 a 180."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_reaplicacao_D2_CD7"
MAT = "Matemática"

# Só a página da Q174 apareceu nas buscas da 1ª sessão; as demais foram resolvidas por dois
# caminhos (regra 8) e os links delas foram achados depois, na revisão.
# Resoluções publicadas que apareceram nos resultados do WebSearch (revisão de links)
ASS = {
    171: "https://plataformaassaad.com.br/?p=22436",
    172: "https://plataformaassaad.com.br/?p=22438",
    173: "https://plataformaassaad.com.br/?p=22447",
    175: "https://plataformaassaad.com.br/?p=22445",
    176: "https://plataformaassaad.com.br/?p=22444",
    177: "https://plataformaassaad.com.br/?p=22443",
    178: "https://plataformaassaad.com.br/?p=22442",
    179: "https://plataformaassaad.com.br/?p=22441",
    180: "https://plataformaassaad.com.br/?p=22440",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2020 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")
AG = {}


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG) if n in d) + extra

ASS174 = "https://plataformaassaad.com.br/?p=22446"
novo("ass174", "Questão 174 do ENEM 2020 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", ASS174, "comentario")

SEM = ("\n\n**Resolução publicada:** a resolução comentada da Plataforma Assaad está nos recursos; "
       "a resposta desta ficha foi conferida aqui por dois caminhos (descritos acima) e bate com o gabarito oficial.")


F = {
    "171": mc(
        "O gráfico mostra a taxa de mortalidade de crianças até 5 anos (óbitos por 1 000 nascidos vivos): **30,1** em 2000, **22,5** em 2009 e **18,7** em 2011. Suponha que o **decréscimo anual médio de 2009 a 2011** se mantenha.\n\nA pergunta: em que período a taxa fica **abaixo de 10**?",
        "**1. Queda anual média (2009–2011):** (22,5 − 18,7) ÷ 2 = 3,8 ÷ 2 = **1,9 por ano**.\n\n**2. Projeção:** 2012: 16,8; 2013: 14,9; 2014: 13,0; 2015: **11,1**; 2016: **9,2**.\n\nA taxa passa de 11,1 para 9,2, cruzando 10, **entre 2015 e 2016**. Resposta **D**.\n\n*Outro caminho:* faltam 18,7 − 10 = 8,7 de queda; 8,7 ÷ 1,9 ≈ 4,6 anos depois de 2011, ou seja, entre 2015 e 2016.",
        {"A": "Entre 2011 e 2012 a taxa cairia para 16,8; para ficar abaixo de 10 em um ano seria preciso cair 8,7 de uma vez.",
         "B": "Exigiria queda de mais de 4,35 por ano; não reproduzi um erro comum que leve a esse período (a queda média de 2000 a 2011 dividida por 2 anos, 5,7, cairia aqui, mas não é um raciocínio natural).",
         "C": "2013 a 2014 sai de usar a queda de **dois anos** (3,8) como se fosse anual: 8,7 ÷ 3,8 ≈ 2,3 anos (conta conferida).",
         "E": "Exigiria queda anual entre cerca de 1,24 e 1,45; não reproduzi a origem. A queda média de 2000 a 2011 (≈ 1,04 por ano) levaria a 2019–2020, outro período."},
        "Calcule a queda **por ano** entre 2009 e 2011 e vá subtraindo a partir de 18,7.",
        [rec("ass171", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Projeção linear a partir de taxa média de variação"),
         cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressão aritmética decrescente de razão −1,9")],
        "**Objetivo:** calcular taxa média de variação e extrapolar linearmente.\n\n**O que facilita:** os valores estão marcados no gráfico.\n\n**O que dificulta:** usar o período certo (2009–2011) e dividir por 2 anos (C). Conferi por dois caminhos: tabela ano a ano e divisão 8,7 ÷ 1,9 ≈ 4,6.\n\n**Dados do INEP:** H24 (utilizar informações expressas em gráficos ou tabelas para fazer inferências); mediana (nota 795)." + SEM,
        "Peça que a turma prolongue a reta no gráfico com régua e compare com o cálculo.",
        "A mortalidade na infância caiu muito no Brasil desde 1990, mas projeções lineares têm limites: a queda tende a desacelerar quando a taxa já está baixa.",
        recp("ass171"),
        fontes(171)),
    "172": mc(
        "Em Contagem (MG), ruas formam um **hexágono regular**. Num mapa na escala **1 : 20 000**, um lado mede **5 cm**.\n\nA pergunta: quantos quilômetros tem a volta completa pelo hexágono?",
        "**1. Lado real:** 5 cm × 20 000 = 100 000 cm = 1 000 m = **1 km**.\n\n**2. Perímetro:** hexágono tem 6 lados iguais → 6 × 1 = **6 km**. Resposta **C**.\n\n*Outro caminho:* perímetro no mapa 6 × 5 = 30 cm → 30 × 20 000 = 600 000 cm = 6 km.",
        {"A": "1 km é o comprimento de **um lado** só (conta conferida).",
         "B": "Não reproduzi a origem de 4 km; corresponderia a um polígono de 4 lados de 1 km, e o hexágono tem 6.",
         "D": "Não reproduzi a origem de 20 km; cada lado teria cerca de 3,3 km, o que no mapa seria quase 17 cm, e não 5 cm.",
         "E": "Não reproduzi a origem de 24 km; cada lado teria 4 km, o que no mapa daria 20 cm."},
        "Converta o lado com a escala (5 cm × 20 000) e **multiplique por 6**.",
        [rec("ass172", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala de mapa 1:20 000 e conversão cm → km"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Perímetro do hexágono regular")],
        "**Objetivo:** aplicar escala e calcular perímetro.\n\n**O que facilita:** o lado real dá exatamente 1 km.\n\n**O que dificulta:** converter cm em km. Conferi por dois caminhos (lado real × 6 e perímetro no mapa × escala).\n\n**Dados do INEP:** H11 (utilizar a noção de escalas na leitura de representação de situação do cotidiano); mediana (nota 704)." + SEM,
        "Abra um mapa on-line da cidade com a barra de escala e peça que a turma estime o perímetro de uma praça.",
        "O hexágono viário de Contagem (região da Cidade Industrial) é uma curiosidade urbanística que aparece em mapas de satélite.",
        recp("ass172"),
        fontes(172)),
    "173": mc(
        "Cinco variedades de flores (amor-perfeito, cravina, petúnia, margarida, lírio). Cada canteiro terá **3 variedades distintas**, **sem importar a disposição**, e todos com composições diferentes.\n\nA pergunta: quantos trios são possíveis? (A 5; B 5 · 3; C 5!/(5 − 3)!; D 5!/((5 − 3)! 2!); E 5!/((5 − 3)! 3!))",
        "Como a **ordem não importa**, é uma **combinação** de 5 elementos tomados 3 a 3:\n\nC(5,3) = 5! ÷ [(5 − 3)! · 3!] = 120 ÷ (2 × 6) = **10 trios**. Resposta **E**.\n\n*Conferência por listagem:* escolher 3 de 5 equivale a escolher as 2 que ficam de fora: C(5,2) = 10.",
        {"A": "5 é só o número de variedades.",
         "B": "5 · 3 = 15 multiplica o número de flores pelo tamanho do trio; não é uma regra de contagem.",
         "C": "5!/(5 − 3)! = 60 é **arranjo**: conta a ordem, e cada trio aparece 3! = 6 vezes (conferido).",
         "D": "5!/((5 − 3)! 2!) = 30 divide pelo fatorial errado: deveria ser 3! (as permutações do trio), não 2! (conferido)."},
        "**Ordem não importa** → combinação: divida o arranjo pelas 3! ordens de cada trio.",
        [rec("ass173", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Combinação simples C(5,3)")],
        "**Objetivo:** reconhecer combinação simples e sua fórmula.\n\n**O que facilita:** o texto diz \"não importando como serão dispostas\".\n\n**O que dificulta:** diferenciar arranjo e combinação e montar o denominador. Conferi por dois caminhos: fórmula (10) e listagem por complemento.\n\n**Dados do INEP:** H2 (identificar padrões numéricos ou princípios de contagem); mediana (nota 787)." + SEM,
        "Peça que a turma liste todos os trios com as iniciais (A, C, P, M, L) e confirme que são 10.",
        "Paisagistas usam combinações de espécies para variar canteiros; a contagem ajuda a planejar quantos arranjos distintos são possíveis.",
        recp("ass173"),
        fontes(173)),
    "174": mc(
        "As três vistas de uma torre: **frontal** e **perfil** são trapézios de lados retos (mais largo embaixo); a **superior** mostra um círculo grande com **dois círculos pequenos concêntricos** no meio.\n\nA pergunta: qual figura representa a torre?",
        "**1. Frontal e perfil iguais, trapézios de lados retos:** sólido de revolução com geratriz reta → **tronco de cone** (não pirâmide, não lados curvos).\n\n**2. Vista superior com círculo grande + dois pequenos concêntricos:** o grande é a base; os dois pequenos são o topo com uma **abertura** (borda com espessura: anel).\n\nA figura com tronco de cone de lados retos e topo com anel duplo é a **E**.",
        {"A": "Tem o topo com anel, mas os lados são **curvos**; as vistas frontal e de perfil mostrariam curvas, não retas.",
         "B": "Lados curvos e topo sem o anel interno.",
         "C": "Tronco de cone de lados retos, mas o topo é só um círculo: a vista superior teria apenas dois círculos, não três.",
         "D": "É um tronco de **pirâmide** de base quadrada: a vista superior mostraria quadrados, não um círculo grande."},
        "Vista superior com **círculos** → sólido redondo. Frontal com **retas** → lados retos (cone, não curva). Conte os círculos do topo.",
        [rec("ass174", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Vistas ortogonais de um tronco de cone com abertura")],
        "**Objetivo:** reconstruir um sólido a partir de suas três vistas.\n\n**O que facilita:** a vista superior circular elimina a pirâmide (D).\n\n**O que dificulta:** notar o anel duplo no topo (C × E) e a forma reta dos lados (A × E).\n\n**Dados do INEP:** H7 (identificar características de figuras planas ou espaciais); fácil (nota 598).",
        "Use copos de plástico, vasos e chapéus de festa: a turma desenha as três vistas de cada objeto.",
        "Desenho técnico com vistas ortogonais é a linguagem padrão de engenharia, arquitetura e fabricação de peças.",
        recp("ass174"),
        (ASS174,)),
    "175": mc(
        "Três agentes mulheres (pessoas distintas) devem ser distribuídas em **6 vagões** de um trem, uma por vagão, de modo que **nenhuma esteja em vagão adjacente** a outra.\n\nA pergunta: qual expressão dá o número de maneiras? (A C₄³ + 3!; B C₆³; C C₄³ × 3!; D A₆³; E A₄³ × 3!)",
        "**1. Escolher os vagões (sem adjacência):** truque das \"bolinhas\": 3 vagões ocupados e 3 vazios; os 3 ocupados precisam de pelo menos um vazio entre eles. Coloque os 3 vazios em fila; há **4 espaços** (antes, entre e depois) para pôr os ocupados, no máximo um por espaço: C(4,3) = **4** escolhas de vagões. (São elas: 1-3-5, 1-3-6, 1-4-6, 2-4-6.)\n\n**2. Distribuir as agentes:** são pessoas diferentes, então há **3!** = 6 ordens.\n\n**Total:** **C₄³ × 3!** = 24. Resposta **C**.",
        {"A": "Soma em vez de multiplicar: as duas escolhas (vagões e ordem das agentes) acontecem juntas, então se usa o princípio **multiplicativo**.",
         "B": "C₆³ = 20 escolhe 3 vagões quaisquer: ignora a restrição de não adjacência e a diferença entre as agentes.",
         "D": "A₆³ = 120 considera as agentes distintas, mas ignora a restrição de adjacência.",
         "E": "A₄³ × 3! = 144 conta a ordem **duas vezes**: o arranjo já ordena as agentes, e o 3! ordena de novo (conta conferida)."},
        "Primeiro escolha os **vagões** que respeitam a regra (sem ordem); depois **distribua** as 3 agentes neles.",
        [rec("ass175", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Combinação com restrição de não adjacência e permutação")],
        "**Objetivo:** contar com restrição de não adjacência e princípio multiplicativo.\n\n**O que facilita:** com 6 vagões, as 4 posições válidas podem ser listadas.\n\n**O que dificulta:** o truque dos espaços (C₄³) e não contar a ordem duas vezes (E). Conferi por dois caminhos: listando em Python todas as triplas de vagões não adjacentes (4) × 3! = 24, e pela fórmula C₄³ × 3!. Uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H2 (identificar padrões numéricos ou princípios de contagem); difícil (nota 897)." + SEM,
        "Use 6 cadeiras em fila e 3 alunos: a turma encontra todas as posições sem vizinhos e depois troca os alunos de lugar.",
        "Vagões exclusivos para mulheres e agentes de segurança femininas são políticas adotadas em alguns sistemas de trem e metrô do Brasil.",
        recp("ass175"),
        fontes(175)),
    "176": mc(
        "Uma roleta com **regiões congruentes** dá descontos. Ao percorrer o círculo, as 12 regiões são: 0; tente outra vez; 0; 7%; 2%; 5%; **10%**; 0; tente outra vez; 7%; 0; 5%.\n\nA pergunta: qual a probabilidade (em %) de ganhar o **desconto máximo** num giro?",
        "**1. Total de regiões:** **12**, todas iguais.\n\n**2. Desconto máximo:** **10%**, que aparece em **1** região.\n\n**3. Probabilidade:** 1/12 ≈ 0,0833 = **8,3%**. Resposta **A**.",
        {"B": "10,0 é o **valor do desconto** máximo (10%), não a probabilidade.",
         "C": "12,5% = 1/8: conta só as 8 regiões que não são \"0\", deixando de fora as quatro com zero; mas todas as regiões podem sair (conferido).",
         "D": "16,6% ≈ 1/6: conta só as 6 regiões com algum desconto (conferido).",
         "E": "50% trata o resultado como \"ganhar ou não ganhar\", como se fossem igualmente prováveis."},
        "Conte **todas** as regiões (inclusive \"0\" e \"tente outra vez\") e quantas têm o desconto máximo.",
        [rec("ass176", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade com casos equiprováveis numa roleta")],
        "**Objetivo:** calcular probabilidade clássica com casos equiprováveis.\n\n**O que facilita:** o desconto máximo aparece uma só vez.\n\n**O que dificulta:** contar as 12 regiões com cuidado e não excluir as de \"0\" e \"tente outra vez\". Conferi por dois caminhos: contagem das regiões na figura e ângulo (360° ÷ 12 = 30° por região; 30°/360° = 8,3%).\n\n**Dados do INEP:** H28 (resolver situação-problema que envolva conhecimentos de estatística e probabilidade); fácil (nota 602)." + SEM,
        "Construa uma roleta de papelão com a turma e compare a frequência observada em 60 giros com a probabilidade teórica.",
        "Promoções com roletas e sorteios dependem de autorização; entender a probabilidade real ajuda o consumidor a avaliar a oferta.",
        recp("ass176"),
        fontes(176)),
    "177": mc(
        "Sem vaga no hotel reservado, uma pessoa pode ir de táxi (**R$ 6,00 fixo + R$ 2,50 por km**) a outros hotéis:\n- H1: diária R$ 180; 7 km\n- H2: R$ 200; 1,6 km\n- H3: R$ 199; 4,5 km\n- H4: R$ 190; 1,5 km\n- H5: R$ 205; 1,2 km\n\nEla escolhe o **menor custo total** (diária + táxi).\n\nA pergunta: qual hotel?",
        "Custo = diária + 6 + 2,50 × km:\n- H1: 180 + 6 + 17,50 = 203,50\n- H2: 200 + 6 + 4,00 = 210,00\n- H3: 199 + 6 + 11,25 = 216,25\n- **H4: 190 + 6 + 3,75 = 199,75**\n- H5: 205 + 6 + 3,00 = 214,00\n\nMenor: **H4**. Resposta **D**.",
        {"A": "H1 tem a diária mais barata, mas o táxi de 7 km custa R$ 23,50: total R$ 203,50.",
         "B": "H2: total R$ 210,00.",
         "C": "H3: total R$ 216,25, o maior.",
         "E": "H5 é o mais **perto**, mas tem a diária mais cara: total R$ 214,00."},
        "Some diária e táxi para **cada** hotel; não decida só pela diária nem só pela distância.",
        [rec("ass177", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Custo de táxi como função afim"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Comparação de custos totais")],
        "**Objetivo:** comparar custos totais com uma parte fixa e outra variável.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** resistir às armadilhas \"menor diária\" (A) e \"menor distância\" (E). Conferi por dois caminhos: totais completos e comparação sem a taxa fixa de R$ 6 (que é igual para todos): H4 continua o menor (193,75).\n\n**Dados do INEP:** H17 (analisar informações envolvendo a variação de grandezas); facílima (nota 514)." + SEM,
        "Peça que a turma compare hotéis ou passagens reais incluindo o custo de deslocamento até o local.",
        "Comparadores de hospedagem mostram a distância até pontos de interesse; o custo do transporte pode mudar a melhor escolha.",
        recp("ass177"),
        fontes(177)),
    "178": mc(
        "Um fazendeiro precisa de **1 L** de um produto:\n- Indústria I: embalagem de **250 mL** por R$ 23,00\n- Indústria II: **8 floz** (onça fluida) por R$ 18,50\n- Indústria III: **1 L** por R$ 93,00\n\nDado: 1 L = 33,81 floz. Ele compra de **uma única** indústria, gastando o mínimo.\n\nA pergunta: quantas embalagens e de qual indústria?",
        "**I:** 1 000 mL ÷ 250 = 4 embalagens → 4 × 23 = **R$ 92,00**.\n\n**II:** 33,81 ÷ 8 ≈ 4,23 → precisa de **5** embalagens (4 dariam só 32 floz) → 5 × 18,50 = R$ 92,50.\n\n**III:** 1 embalagem → R$ 93,00.\n\nMenor: **quatro da indústria I**. Resposta **A**.",
        {"B": "Cinco embalagens de 250 mL (1,25 L) custariam R$ 115,00: sobra produto e gasta mais (conta conferida).",
         "C": "Quatro de 8 floz = 32 floz, menos que 33,81 floz (1 L): **não** atinge a quantidade necessária, embora custe só R$ 74,00.",
         "D": "Cinco da indústria II atingem 1 L, mas custam R$ 92,50, 50 centavos a mais que a opção I (conferido).",
         "E": "Uma embalagem de 1 L da III custa R$ 93,00, a mais cara das opções suficientes."},
        "Converta tudo para a mesma unidade, arredonde **para cima** o número de embalagens e compare os totais.",
        [rec("ass178", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão entre litro, mililitro e onça fluida"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Número inteiro mínimo de embalagens e custo total")],
        "**Objetivo:** converter unidades e comparar custos com quantidades inteiras.\n\n**O que facilita:** 250 mL divide 1 L exatamente.\n\n**O que dificulta:** a unidade floz e o arredondamento para cima (C é insuficiente). Conferi por dois caminhos: totais por indústria e preço por litro efetivamente comprado (I: R$ 92/L; II: R$ 92,50 por 40 floz).\n\n**Dados do INEP:** H13 (avaliar o resultado de uma medição na construção de um argumento consistente); fácil (nota 652)." + SEM,
        "Leve rótulos de produtos importados com volume em fl oz e mL e peça que a turma confira a conversão.",
        "Produtos importados dos EUA trazem volumes em onças fluidas; saber converter evita compras erradas.",
        recp("ass178"),
        fontes(178)),
    "179": mc(
        "Um restaurante por quilo passou a cobrar um **couvert fixo** por cliente além da comida. Em 1 hora, **30 clientes** consumiram **10 kg** no total. Dois deles pagaram **R$ 50,00 (500 g)** e **R$ 34,00 (300 g)**.\n\nA pergunta: quanto o restaurante arrecadou nessa hora?",
        "Seja c o couvert e p o preço do kg.\n\n**1. Sistema:** c + 0,5p = 50 e c + 0,3p = 34. Subtraindo: 0,2p = 16 → **p = R$ 80/kg**; então c = 50 − 40 = **R$ 10**.\n\n**2. Arrecadação:** comida 10 kg × 80 = 800; couvert 30 × 10 = 300. Total **R$ 1 100,00**. Resposta **D**.",
        {"A": "R$ 800 é só a **comida**; faltou o couvert dos 30 clientes (conta conferida).",
         "B": "R$ 810 = 800 + 10: cobra o couvert uma vez só, e não de cada cliente (conferido).",
         "C": "R$ 820 = 800 + 2 × 10: cobra o couvert só dos dois clientes citados (conferido).",
         "E": "R$ 2 700 = 30 × 90: como se cada cliente pagasse couvert + 1 kg (10 + 80); mas os 30 juntos comeram só 10 kg (conferido)."},
        "Monte um sistema com os dois clientes: a diferença de preço vem só da **diferença de peso** (200 g).",
        [rec("ass179", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Sistema de duas equações do 1º grau (couvert e preço por kg)"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim: valor fixo + valor por kg")],
        "**Objetivo:** descobrir parâmetros de uma função afim a partir de dois pontos e aplicar ao total.\n\n**O que facilita:** a diferença 50 − 34 = 16 para 200 g.\n\n**O que dificulta:** lembrar de cobrar o couvert de **todos** os 30 clientes. Conferi por dois caminhos: resolvendo o sistema e pela inclinação (16 ÷ 0,2 kg = 80/kg), testando nos dois clientes (10 + 40 = 50; 10 + 24 = 34). Todos os distratores reproduzidos.\n\n**Dados do INEP:** H3 (resolver situação-problema envolvendo conhecimentos numéricos); fácil (nota 664)." + SEM,
        "Peça que a turma descubra a tarifa fixa e o preço por unidade de uma conta de luz ou água a partir de duas contas de meses diferentes.",
        "Restaurantes por quilo são uma invenção brasileira popular; o couvert artístico é regulado por leis municipais em várias cidades.",
        recp("ass179"),
        fontes(179)),
    "180": mc(
        "Cinco lavadoras de alta pressão (mesmo preço), com gasto por hora:\n- I: 350 L de água; 1,3 kWh\n- II: 264 L; 2,0 kWh\n- III: 320 L; 1,5 kWh\n- IV: 300 L; 1,7 kWh\n- V: 276 L; 1,8 kWh\n\nTarifas: **R$ 0,0025 por litro** e **R$ 0,30 por kWh**.\n\nA pergunta: qual modelo gasta menos?",
        "Custo por hora = litros × 0,0025 + kWh × 0,30:\n- I: 0,875 + 0,39 = 1,265\n- II: 0,66 + 0,60 = 1,260\n- III: 0,80 + 0,45 = 1,250\n- IV: 0,75 + 0,51 = 1,260\n- **V: 0,69 + 0,54 = 1,230**\n\nMenor custo: **modelo V**. Resposta **E**.",
        {"A": "O modelo I gasta menos energia (1,3 kWh), mas muita água: R$ 1,265/h, o mais caro.",
         "B": "O modelo II gasta menos água (264 L), mas mais energia: R$ 1,26/h.",
         "C": "O modelo III fica em segundo lugar: R$ 1,25/h, 2 centavos acima do V.",
         "D": "O modelo IV: R$ 1,26/h."},
        "Transforme água e energia em **reais** e some; o menor gasto de um item só não decide.",
        [rec("ass180", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Custo combinado de água e energia com decimais"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Comparação de modelos em tabela")],
        "**Objetivo:** combinar dois custos com tarifas diferentes e comparar.\n\n**O que facilita:** basta multiplicar e somar.\n\n**O que dificulta:** os valores são muito próximos (R$ 1,23 a R$ 1,265), exigindo cuidado com decimais; quem olha só a água escolhe II e quem olha só a energia escolhe I. Conferi em Python e, por outro caminho, comparando com o modelo V as diferenças de cada item (ex.: III gasta 44 L a mais = +0,11 e 0,3 kWh a menos = −0,09; saldo +0,02).\n\n**Dados do INEP:** H25 (resolver problema com dados apresentados em tabelas ou gráficos); difícil (nota 813)." + SEM,
        "Peça que a turma calcule o custo de um banho (água + energia do chuveiro) com as tarifas da própria cidade.",
        "Lavadoras de alta pressão economizam água em relação à mangueira, mas consomem eletricidade; o custo total depende das tarifas locais.",
        recp("ass180"),
        fontes(180)),
}

salvar(PROVA, F)

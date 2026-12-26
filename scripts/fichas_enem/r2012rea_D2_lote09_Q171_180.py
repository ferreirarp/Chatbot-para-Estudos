#!/usr/bin/env python3
"""ENEM 2012, 2ª aplicação, 2º dia (caderno 6): fichas das questões 171 a 180 (Matemática), menos a Q179 e a Q180.

Q179 e Q180 ficam sem ficha até a correção decidir o gabarito (pedido 11 em docs/status/correcao.md): o gabarito
oficial dá E na Q179 e D na Q180, mas 59% de 1 165 ≈ 687 (D) e o gráfico pedido (sobe até o mês 5, desce até o mês 10
e fica estável nos dois últimos) é o E, como as páginas do Descomplica. Quarto par vizinho trocado nesta prova.
"""
from base import cl, mc, salvar
from r2012rea_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026 (finais da lista docs/status/listas/descomplica_2012rea_D2.txt).
# A frase "A resposta correta da questão N ... é a alternativa X" traz o número da questão e a letra, igual ao
# gabarito oficial em 171-178 (B E A C D C D B).
registrar("171", "segundo-dia/uma-maneira-muito-util-de-se-criar-belas-figuras-decorativas-utilizando-matematica-e-pelo-processo/")
registrar("172", "segundo-dia/em-uma-das-paredes-de-um-deposito-existem-compartimentos-de-mesmo-tamanho-para-armazenamento/")
registrar("173", "segundo-dia/uma-familia-deseja-realizar-um-jantar-comemorativo-de-um-casamento-e-dispoe-para-isso-de-um-salao/")
registrar("174", "segundo-dia/uma-loja-resolveu-fazer-uma-promocao-de-um-determinado-produto-que-custava-r-10000-em-fevereiro/")
registrar("175", "segundo-dia/pensando-em-desenvolver-atividade-fisica-e-reduzir-gasto-com-energia-eletrica-em-sua-residencia/")
registrar("176", "segundo-dia/parece-que-foi-ontem-ha-457-bilhoes-de-anos-uma-gigantesca-nuvem-de-particulas-entrou-em-colapso/")
registrar("177", "segundo-dia/o-indice-de-massa-corporal-abreviadamente-imc-e-uma-medida-internacional-adotada-pela-organizacao/")
registrar("178", "segundo-dia/um-pintor-dispoe-de-35-litros-de-tinta-vermelha-e-de-30-litros-de-tinta-branca/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
ALG = "Conhecimentos algébricos"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
RAZ = "razões e proporções"
PORC = "porcentagem e juros"
SEQ = "sequências e progressões"
VOL = "comprimentos, áreas e volumes"
EQ = "equações e inequações"
SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "171": mc(
        "Fractais são figuras **autossemelhantes**: partes da figura são semelhantes à figura inteira. Um exemplo é o **Carpete de Sierpinski**:\n\n- Passo 1: divide-se um quadrado em 9 quadrados iguais e remove-se o central; restam **8** quadrados pretos.\n- Passo 2: repete-se o processo em cada quadrado restante.\n- Passo 3: repete-se o passo 2.\n\nA pergunta: depois de executar o processo **3 vezes**, quantos quadrados pretos restam?\n\nA) 64\nB) 512\nC) 568\nD) 576\nE) 648",
        "A cada passo, **cada** quadrado preto vira 8 quadrados pretos (9 menos o central):\n\n- passo 1: 8;\n- passo 2: 8 × 8 = 64;\n- passo 3: 64 × 8 = **512**.\n\nResposta **B** (8³ = 512).",
        {"A": "É o número depois de 2 passos (8²); a pergunta é depois de 3.",
         "C": SEM_CONTA,
         "D": "É 64 × 9: os quadrados depois de dividir, antes de remover os centrais.",
         "E": SEM_CONTA},
        "Quantos quadrados pretos sobram de cada quadrado em um passo? Faça a conta passo a passo.",
        recs("171"),
        [cl(MAT, NUM, SEQ, "Progressão geométrica no fractal")],
        prof("171",
             "contar os quadrados pretos de um fractal depois de três passos.",
             "o enunciado mostra as figuras dos primeiros passos.",
             "o aluno precisa perceber que cada quadrado gera 8 (multiplicação, não soma); D atrai quem esquece de remover os centrais.",
             "A H2 pede identificar padrões numéricos ou princípios de contagem; aqui o passo decisivo é reconhecer que o número de quadrados é multiplicado por 8 a cada passo."),
        "Peça que os alunos desenhem os dois primeiros passos em papel quadriculado (de 9 × 9 quadradinhos) e contem os quadrados pretos.",
        "Fractais aparecem na natureza, como nas folhas da samambaia e nos galhos de algumas árvores.",
        recsp("171"),
        fontes("171")),
    "172": mc(
        "Um depósito tem compartimentos iguais para caixas de frente **a × b**. Na arrumação atual (Figura 1), cada compartimento tem **10 caixas**: duas fileiras de 5 caixas em pé (largura a, altura b), com folgas de **2 cm** em cima, **2 cm** à esquerda e **3 cm** à direita. A nova proposta (Figura 2) põe **12 caixas** deitadas, em 4 fileiras de 3 (largura b, altura a), **sem folgas**.\n\nA pergunta: é possível fazer a troca?\n\nA) Não, porque a segunda proposta deixa uma folga de 4 cm na altura do compartimento, que é de 12 cm, o que permitiria colocar um número maior de caixas.\nB) Não, porque, para aceitar a segunda proposta, seria necessário praticamente dobrar a altura e reduzir à metade a largura do compartimento.\nC) Sim, porque a nova disposição das caixas ficaria acomodada perfeitamente no compartimento de 20 cm de altura por 27 cm de largura.\nD) Sim, pois efetivamente aumentaria o número de caixas e reduziria o número de folgas para apenas uma de 2 cm na largura do compartimento.\nE) Sim, porque a nova disposição de caixas ficaria acomodada perfeitamente no compartimento de 32 cm de altura por 45 cm de largura.",
        "As medidas do compartimento são as mesmas nas duas figuras:\n\n- **Largura:** 5a + 2 + 3 = 3b → 5a + 5 = 3b.\n- **Altura:** 2b + 2 = 4a.\n\nDa segunda equação, b = 2a − 1. Na primeira: 5a + 5 = 3(2a − 1) = 6a − 3 → **a = 8 cm** e **b = 15 cm**.\n\nO compartimento mede 3 × 15 = **45 cm** de largura e 4 × 8 = **32 cm** de altura (conferindo: 5 × 8 + 5 = 45 e 2 × 15 + 2 = 32). As 12 caixas cabem exatamente. Resposta **E**.",
        {"A": "Na nova disposição não sobra folga; o compartimento tem 32 cm de altura, e não 12 cm.",
         "B": "As duas arrumações cabem no mesmo compartimento de 32 cm × 45 cm; não é preciso mudar suas medidas.",
         "C": "As medidas do compartimento são 32 cm de altura por 45 cm de largura.",
         "D": "A nova disposição não deixa folga nenhuma."},
        "Escreva a largura e a altura do compartimento em cada figura. As duas larguras são iguais; as duas alturas também.",
        recs("172"),
        [cl(MAT, ALG, EQ, "Sistema de equações do 1º grau"),
         cl(MAT, GEO, VOL, "Medidas do compartimento")],
        prof("172",
             "montar e resolver um sistema com as medidas do compartimento nas duas arrumações.",
             "a figura indica as folgas e as medidas a e b.",
             "o aluno precisa ver que a caixa muda de posição (a e b trocam de lugar) e que o compartimento é o mesmo nas duas figuras.",
             "A H23 pede avaliar propostas de intervenção na realidade utilizando conhecimentos algébricos; aqui o passo decisivo é usar equações para testar se a nova arrumação cabe no compartimento."),
        "Peça que os alunos arrumem caixas de fósforo numa caixa de sapato de duas maneiras e comparem quantas cabem.",
        "Em grandes depósitos, programas de computador calculam a melhor arrumação das caixas para ocupar menos espaço.",
        recsp("172"),
        fontes("172")),
    "173": mc(
        "Uma família vai fazer um jantar para **400 convidados** num salão com **500 m²** para as mesas. Há **100 mesas**, cada uma com **1 m²**. Elas podem ficar:\n\n- **agrupadas duas a duas:** 6 cadeiras por grupo e 6 m² em volta do grupo;\n- **isoladas:** 4 pessoas por mesa e 4 m² em volta de cada mesa.\n\nA pergunta: como organizar as mesas para que todos fiquem sentados, com as mesas existentes e dentro da área?\n\nA) Todas deverão ser separadas.\nB) Todas mantidas no agrupamento original de duas mesas.\nC) Um terço das mesas separadas e dois terços agrupadas duas a duas.\nD) Um quarto das mesas separadas e o restante em agrupamento de duas a duas.\nE) Sessenta por cento das mesas separadas e quarenta por cento agrupadas duas a duas.",
        "Compare as duas formas:\n\n| | Lugares | Área ocupada |\n|---|---|---|\n| 1 mesa isolada | 4 | 1 + 4 = 5 m² |\n| 1 grupo de 2 mesas | 6 (3 por mesa) | 2 + 6 = 8 m² |\n\nCom **todas isoladas**: 100 × 4 = **400 lugares** e 100 × 5 = **500 m²**. Cabem todos os convidados, exatamente na área. Resposta **A**.\n\nQualquer grupo de duas mesas troca 8 lugares por 6; então qualquer agrupamento deixa menos de 400 lugares.",
        {"B": "50 grupos × 6 = 300 lugares; faltariam 100.",
         "C": "Cerca de 33 mesas isoladas (132 lugares) e 33 grupos (198 lugares) dão cerca de 330 lugares, menos de 400.",
         "D": "25 mesas isoladas (100 lugares) e as outras 75 em grupos dão cerca de 325 lugares, menos de 400.",
         "E": "60 mesas isoladas (240 lugares) e 20 grupos (120 lugares) dão 360 lugares, menos de 400."},
        "Quantos lugares tem uma mesa isolada? E cada mesa de um grupo de duas? Qual arrumação dá mais lugares?",
        recs("173"),
        [cl(MAT, GEO, VOL, "Área ocupada pelas mesas"),
         cl(MAT, NUM, OPER, "Comparação de lugares")],
        prof("173",
             "comparar duas formas de arrumar as mesas quanto a lugares e área.",
             "a arrumação com todas isoladas dá exatamente 400 lugares e 500 m².",
             "o aluno precisa conferir as duas condições (lugares e área) e perceber que agrupar reduz os lugares por mesa (de 4 para 3).",
             "A H12 pede resolver situação-problema que envolva medidas de grandezas; aqui o passo decisivo é calcular a área e o número de lugares em cada arrumação."),
        "Peça que os alunos planejem a arrumação das carteiras da sala para um evento, com espaço de circulação, e calculem quantas pessoas cabem.",
        "Organizadores de eventos costumam reservar de 1 a 1,5 m² por pessoa sentada em jantares.",
        recsp("173"),
        fontes("173")),
    "174": mc(
        "Um produto custava **R$ 100,00** em fevereiro. Em março, teve **10% de desconto**; em abril, **mais 10% de desconto** sobre o preço de março. Em maio, o preço **aumentou 10%** sobre o de abril; em junho, **mais 10%** sobre o de maio.\n\nA pergunta: qual era o preço no fim de junho?\n\nA) R$ 100,00\nB) R$ 99,00\nC) R$ 98,01\nD) R$ 97,20\nE) R$ 96,00",
        "Cada desconto de 10% multiplica o preço por **0,9**; cada aumento de 10%, por **1,1**:\n\n- março: 100 × 0,9 = 90;\n- abril: 90 × 0,9 = 81;\n- maio: 81 × 1,1 = 89,10;\n- junho: 89,10 × 1,1 = **98,01**.\n\nResposta **C**. Os aumentos foram aplicados sobre preços menores, por isso não devolvem o que os descontos tiraram.",
        {"A": "Os aumentos não anulam os descontos, porque são calculados sobre preços menores.",
         "B": "É o resultado de um só desconto e um só aumento (100 × 0,9 × 1,1).",
         "D": "Resulta de juntar os dois aumentos em 20% sobre R$ 81 (81 × 1,2).",
         "E": "Resulta de somar as porcentagens: 20% de desconto e depois 20% de aumento (100 × 0,8 × 1,2)."},
        "Calcule mês a mês: o aumento de maio é 10% de quanto?",
        recs("174"),
        [cl(MAT, NUM, PORC, "Descontos e aumentos sucessivos")],
        prof("174",
             "calcular o efeito de descontos e aumentos percentuais sucessivos.",
             "o preço inicial é 100 e as porcentagens são todas de 10%.",
             "a ideia de que descontos e aumentos iguais se anulam atrai para A; B, D e E saem de juntar porcentagens.",
             "A H16 pede resolver situação-problema envolvendo a variação de grandezas, direta ou inversamente proporcionais; aqui o passo decisivo é aplicar cada porcentagem sobre o preço do mês anterior."),
        "Peça que os alunos testem: um produto que sobe 50% e depois cai 50% volta ao preço original?",
        "O Código de Defesa do Consumidor proíbe anunciar como promoção um preço que não é realmente menor.",
        recsp("174"),
        fontes("174")),
    "175": mc(
        "Uma pessoa instalou uma bomba-d'água ligada a uma bicicleta ergométrica. Pedalando **1 hora**, ela bombeia em média **500 litros**. O consumo diário da casa é de **550 litros**.\n\nA pergunta: o que ela deve fazer com o tempo de exercício diário para suprir **exatamente** o consumo?\n\nA) Reduzir o seu tempo diário de exercício na bicicleta em 6 minutos.\nB) Reduzir o seu tempo diário de exercício na bicicleta em 10 minutos.\nC) Aumentar o seu tempo diário de exercício na bicicleta em 5 minutos.\nD) Aumentar o seu tempo diário de exercício na bicicleta em 6 minutos.\nE) Aumentar o seu tempo diário de exercício na bicicleta em 10 minutos.",
        "500 litros em 60 minutos dão 500 ÷ 60 ≈ 8,33 litros por minuto. Por regra de três:\n\n500 L — 60 min\n550 L — x\n\nx = 550 × 60 ÷ 500 = **66 minutos**.\n\nEla precisa **aumentar** o exercício em 66 − 60 = **6 minutos**. Resposta **D**.",
        {"A": "Ela precisa bombear mais água (550 L, e não 500 L), então o tempo aumenta.",
         "B": "Ela precisa bombear mais água, então o tempo aumenta; e a diferença é de 6 minutos.",
         "C": "Em 5 minutos a mais, bombearia cerca de 542 litros, menos que 550.",
         "E": "Resulta de usar os 50 litros a mais como se fossem 10 minutos; em 10 minutos ela bombeia cerca de 83 litros."},
        "Quantos litros ela bombeia por minuto? Quantos minutos são precisos para 550 litros?",
        recs("175"),
        [cl(MAT, NUM, RAZ, "Regra de três simples")],
        prof("175",
             "usar uma proporção para achar o tempo de exercício que bombeia 550 litros.",
             "a regra de três é direta, e os números são redondos.",
             "o aluno precisa decidir se o tempo aumenta ou diminui e transformar os 10% a mais de água em minutos.",
             "A H17 pede analisar informações envolvendo a variação de grandezas como recurso para a construção de argumentação; aqui o passo decisivo é ver que água bombeada e tempo são diretamente proporcionais."),
        "Peça que os alunos calculem quanto tempo levariam para encher um balde de 10 L com uma torneira que enche um copo de 250 mL em 5 segundos.",
        "O consumo de 550 litros por dia é próximo de uma casa com quatro ou cinco moradores.",
        recsp("175"),
        fontes("175")),
    "176": mc(
        "Segundo a revista Superinteressante (2011), o Sistema Solar se formou há **4,57 bilhões de anos**, quando uma nuvem gigante de partículas entrou em colapso. A Terra surgiu há 4,54 bilhões de anos.\n\nA pergunta: o Sistema Solar se formou há quantos anos?\n\nA) 4 570\nB) 4 570 000\nC) 4 570 000 000\nD) 4 570 000 000 000\nE) 4 570 000 000 000 000",
        "Um **bilhão** é 1 000 000 000 (10⁹). Então:\n\n4,57 bilhões = 4,57 × 1 000 000 000 = **4 570 000 000** anos.\n\nResposta **C**.",
        {"A": "É 4,57 mil.",
         "B": "É 4,57 milhões.",
         "D": "É 4,57 trilhões.",
         "E": "É 4,57 quatrilhões."},
        "Quantos zeros tem um bilhão? Ande com a vírgula esse número de casas.",
        recs("176"),
        [cl(MAT, NUM, OPER, "Números grandes e escrita decimal")],
        prof("176",
             "escrever um número dado em bilhões com todos os algarismos.",
             "as alternativas mostram o mesmo número com mil, milhão, bilhão, trilhão e quatrilhão.",
             "o aluno precisa saber quantos zeros tem um bilhão e andar com a vírgula (4,57 → 4 570 000 000).",
             "A H1 pede reconhecer, no contexto social, diferentes significados e representações dos números e operações; aqui o passo decisivo é passar a forma abreviada \"4,57 bilhões\" para a escrita com todos os algarismos."),
        "Peça que os alunos encontrem números em bilhões em notícias e os reescrevam com todos os algarismos e em notação científica.",
        "A população mundial passou de 8 bilhões de pessoas em 2022, segundo a ONU.",
        recsp("176"),
        fontes("176")),
    "177": mc(
        "O **Índice de Massa Corporal (IMC)** é calculado por IMC = m ÷ h² (massa em kg, altura em metros). A tabela (adaptada da OMS) é:\n\n| IMC | Classificação |\n|---|---|\n| menor que 19 | Abaixo do peso |\n| de 19 a menos de 25 | Peso normal |\n| de 25 a menos de 30 | Sobrepeso |\n| de 30 a menos de 40 | Obesidade do tipo I |\n| 40 ou mais | Obesidade mórbida |\n\nA pergunta: se uma pessoa de **144 kg** e **2 m** de altura perder **64 kg**, de que classe para que classe ela passa?\n\nA) obesidade mórbida para a classe abaixo do peso.\nB) obesidade mórbida para a classe peso normal.\nC) obesidade do tipo 1 para a classe abaixo do peso.\nD) obesidade do tipo 1 para a classe peso normal.\nE) sobrepeso para a classe peso normal.",
        "A altura é 2 m, então h² = 4.\n\n- Antes: 144 ÷ 4 = **36** → obesidade do tipo I (de 30 a menos de 40).\n- Depois: 144 − 64 = 80 kg; 80 ÷ 4 = **20** → peso normal (de 19 a menos de 25).\n\nResposta **D**.",
        {"A": "O IMC inicial é 36, menor que 40; e o final é 20, que não é abaixo do peso.",
         "B": "O IMC inicial é 36, menor que 40: obesidade do tipo I, e não mórbida.",
         "C": "O IMC final é 20, que já é peso normal (19 ou mais).",
         "E": "O IMC inicial é 36, acima de 30: obesidade do tipo I, e não sobrepeso."},
        "Calcule h² para 2 m. Depois divida a massa antes e depois da dieta por esse número.",
        recs("177"),
        [cl(MAT, NUM, OPER, "Cálculo com fórmula e tabela")],
        prof("177",
             "calcular o IMC antes e depois da dieta e localizá-lo na tabela.",
             "com 2 m de altura, basta dividir a massa por 4.",
             "o aluno precisa ler os limites da tabela (inclusive o \"menor que\") e lembrar de subtrair os 64 kg.",
             "A H4 pede avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas; aqui o passo decisivo é comparar os dois valores de IMC com as faixas da tabela."),
        "Peça que os alunos calculem o IMC de personagens fictícios com massas e alturas dadas e os classifiquem pela tabela.",
        "O IMC não distingue músculo de gordura; por isso, atletas musculosos podem aparecer como \"sobrepeso\".",
        recsp("177"),
        fontes("177")),
    "178": mc(
        "Um pintor tem **35 litros** de tinta vermelha e **30 litros** de tinta branca. Ele vai misturar na proporção de **5 litros de vermelha para 3 de branca**. Para obter o maior volume possível, usará toda a tinta de uma das cores, e sobrará um pouco da outra.\n\nA pergunta: quantos litros de tinta sobrarão sem misturar?\n\nA) 5\nB) 9\nC) 12\nD) 14\nE) 17",
        "Teste as duas possibilidades:\n\n- **Usar toda a vermelha (35 L):** a branca necessária é 35 × 3 ÷ 5 = **21 L**. Há 30 L, então dá certo e sobram 30 − 21 = **9 L** de branca.\n- **Usar toda a branca (30 L):** a vermelha necessária seria 30 × 5 ÷ 3 = 50 L, mas só há 35 L. Não dá.\n\nSobram **9 litros**. Resposta **B**.",
        {"A": SEM_CONTA,
         "C": SEM_CONTA,
         "D": "Resulta de subtrair os 21 L de branca necessários da tinta vermelha (35 − 21); a sobra é de tinta branca: 30 − 21.",
         "E": SEM_CONTA},
        "Se ele usar os 35 L de vermelha, de quanto branco vai precisar?",
        recs("178"),
        [cl(MAT, NUM, RAZ, "Mistura em proporção")],
        prof("178",
             "usar a proporção da mistura para descobrir qual tinta acaba e quanto sobra da outra.",
             "testar as duas cores leva logo à resposta.",
             "o aluno precisa ver que a tinta que limita é a vermelha (mesmo havendo mais dela) e subtrair da cor certa.",
             "A H16 pede resolver situação-problema envolvendo a variação de grandezas, direta ou inversamente proporcionais; aqui o passo decisivo é calcular quanto de branca é proporcional aos 35 L de vermelha."),
        "Peça que os alunos façam uma receita de suco ou massa com proporções e calculem o que sobra de cada ingrediente com uma quantidade limitada.",
        "Lojas de tintas usam máquinas que misturam pigmentos em proporções exatas para reproduzir uma cor.",
        recsp("178"),
        fontes("178")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

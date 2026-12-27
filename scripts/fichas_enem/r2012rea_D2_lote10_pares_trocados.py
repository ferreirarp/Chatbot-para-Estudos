#!/usr/bin/env python3
"""ENEM 2012, 2ª aplicação, 2º dia (caderno 6): fichas dos 4 pares com gabarito trocado
(Q146/Q147, Q157/Q158, Q167/Q168, Q179/Q180; Matemática).

Nos 4 pares, o gabarito oficial do INEP (caderno 6, cinza) não bate com as contas e com o Descomplica. A Roberta
decidiu (26/12/2026) adotar a letra da conta; a correção aplicou a troca no banco em 27/12 (pedidos 8 a 11 em
docs/status/correcao.md). Cada ficha explica ao aluno a letra que o gabarito oficial trazia.
"""
from base import cl, mc, salvar
from r2012rea_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 26/12/2026, nos lotes 6 a 9 (finais da lista
# docs/status/listas/descomplica_2012rea_D2.txt): a frase "A resposta correta da questão N ... é a alternativa X"
# deu D e C (146/147), D e A (157/158), D e E (167/168) e D e E (179/180), as letras agora no banco.
registrar("146", "segundo-dia/em-uma-floresta-existem-4-especies-de-insetos-b-c-e-p-que-tem-um-ciclo-de-vida/")
registrar("147", "segundo-dia/um-reservatorio-de-uma-cidade-estava-com-30-m3-de-agua-no-momento-em-que-iniciou-um-vazamento/")
registrar("157", "segundo-dia/um-jovem-lanca-uma-bola-de-borracha-para-observar-sua-trajetoria-e-altura-h-em-metros/")
registrar("158", "segundo-dia/uma-pizzaria-oferece-no-cardapio-duas-opcoes-de-tamanhos-e-precos-pizza-media-6-fatias/")
registrar("167", "segundo-dia/um-professor-ao-fazer-uma-atividade-de-origami-dobraduras-com-seus-alunos-pede-para-que-estes/")
registrar("168", "segundo-dia/o-cristalino-que-e-uma-lente-olho-humano-tem-funcao-de-fazer-ajuste-fino-na-focalizacao/")
registrar("179", "segundo-dia/no-ano-de-2010-o-datasenado-realizou-uma-pesquisa-intitulada-condicoes-de-vida-das-pessoas/")
registrar("180", "segundo-dia/uma-empresa-analisou-mensalmente-vendas-de-um-de-seus-produtos-ao-longo-de-12-meses/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
POT = "porcentagem e juros"
ESC = "grandezas, unidades de medida e escalas"
VOL = "comprimentos, áreas e volumes"
FIG = "características das figuras geométricas planas e espaciais"
DADOS = "representação e análise de dados"
GRAF = "gráficos e funções"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"


def oficial(letra_oficial, letra):
    """Aviso ao aluno: o gabarito oficial divulgado trazia outra letra."""
    return (f"\n\n**Atenção ao gabarito:** o gabarito oficial divulgado pelo INEP para esta questão traz a letra "
            f"**{letra_oficial}**. A conta (e a resolução publicada nos recursos) leva à **{letra}**, que é a resposta "
            f"adotada aqui. Se você conferir num gabarito oficial e encontrar {letra_oficial}, é essa a diferença.")


NOTA = ("Nota ao professor: o gabarito oficial do INEP traz {o} nesta questão e {v} na vizinha (Q{viz}); as contas e o "
        "Descomplica dão o contrário. O banco adota a letra da conta; vale avisar a turma se ela usar o gabarito oficial.")

F = {
    "146": mc(
        "Numa floresta há 4 espécies de insetos com ciclo de vida semelhante: passam alguns anos no casulo, saem numa primavera, põem ovos e morrem. A, B e C se alimentam de vegetais; **P** é predadora das três. P passa **4 anos** no casulo; A, **8**; B, **7**; C, **6**. Uma espécie só é ameaçada se surgir **sozinha** com P numa primavera. Nesta primavera, as quatro saíram juntas.\n\nA pergunta: quais serão a primeira e a segunda espécies ameaçadas?\n\nA) Primeira C, segunda B\nB) Primeira A, segunda B\nC) Primeira C, segunda A\nD) Primeira A, segunda C\nE) Primeira B, segunda C",
        "Conte os anos a partir de agora. P aparece nos múltiplos de 4: **4, 8, 12, 16...**\n- A (8 anos): 8, 16, 24...\n- B (7 anos): 7, 14, 21, 28...\n- C (6 anos): 6, 12, 18, 24...\n\nAno 4: só P. Ano **8**: P e **A** (B e C não) → A é a primeira ameaçada. Ano **12**: P e **C** (A e B não) → C é a segunda.\n\nResposta **D**." + oficial("C", "D"),
        {"A": "C não é a primeira: no ano 8 quem aparece com P é A; e B só coincide com P no ano 28.",
         "B": "A é a primeira, mas B não é a segunda: no ano 12, quem surge com P é C.",
         "C": "Inverte a ordem: A aparece sozinha com P no ano 8, antes de C, no ano 12.",
         "E": "B só coincide com P no ano 28 (mínimo múltiplo comum de 4 e 7), depois de A e de C."},
        "Liste os anos em que P aparece (4, 8, 12...) e veja, em cada um, quem mais sai do casulo.",
        recs("146"),
        [cl(MAT, NUM, OPER, "Múltiplos comuns e mínimo múltiplo comum")],
        prof("146",
             "usar múltiplos comuns para descobrir em que anos cada espécie coincide com a predadora.",
             "os números são pequenos e dá para listar os anos à mão.",
             "o aluno precisa conferir que a espécie aparece sozinha com P (no ano 24, A e C coincidem com P ao mesmo tempo) e manter a ordem certa (C inverte).",
             "A H4 pede avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas; aqui o passo decisivo é testar ano a ano quais espécies saem junto com P.",
             extra=NOTA.format(o="C", v="D", viz="147")),
        "Peça que os alunos montem uma tabela com os anos de 1 a 30 e marquem quando cada espécie sai do casulo, para visualizar os múltiplos comuns.",
        "As cigarras periódicas da América do Norte passam 13 ou 17 anos sob a terra; uma hipótese é que ciclos de números primos ajudem a evitar predadores com ciclos menores.",
        recsp("146"),
        fontes("146")),
    "147": mc(
        "Um reservatório tinha **30 m³** de água quando começou um vazamento de **30 litros por minuto**. Depois de **20 minutos**, a equipe técnica chegou e levou **2 horas** para consertar e parar o vazamento. O reservatório não foi reabastecido.\n\nA pergunta: que volume de água sobrou, em m³, quando o vazamento parou?\n\nA) 3,6\nB) 4,2\nC) 25,8\nD) 26,4\nE) 27,6",
        "Tempo total de vazamento: 20 min + 2 h = 20 + 120 = **140 minutos**.\nÁgua perdida: 140 × 30 = **4 200 litros = 4,2 m³** (1 m³ = 1 000 L).\nSobrou: 30 − 4,2 = **25,8 m³**.\n\nResposta **C**." + oficial("D", "C"),
        {"A": "É a água perdida só nas 2 horas de conserto (120 × 30 = 3 600 L), sem os 20 minutos iniciais e sem subtrair de 30.",
         "B": "É o volume que vazou (4,2 m³), e não o que sobrou.",
         "D": "Esquece os 20 minutos antes da chegada da equipe: 30 − 3,6 = 26,4.",
         "E": "Não corresponde ao tempo de vazamento descrito; resultaria de uma perda de só 2,4 m³ (80 minutos)."},
        "Some todo o tempo de vazamento, calcule os litros perdidos e transforme em m³ antes de subtrair.",
        recs("147"),
        [cl(MAT, GEO, ESC, "Conversão entre litros e metros cúbicos"),
         cl(MAT, NUM, OPER, "Problema com várias etapas")],
        prof("147",
             "calcular o volume perdido num vazamento, com conversão de unidades de tempo e de volume.",
             "as contas são simples e os números, redondos.",
             "o aluno precisa somar os 20 minutos às 2 horas e converter litros em m³; cada alternativa errada esquece uma etapa (B é o volume perdido; D esquece os 20 minutos).",
             "A H12 pede resolver situação-problema que envolva medidas de grandezas; aqui o passo decisivo é juntar os dois intervalos de tempo e converter 4 200 L em 4,2 m³.",
             extra=NOTA.format(o="D", v="C", viz="146")),
        "Peça que os alunos calculem quantos litros uma torneira pingando desperdiça por dia e por mês, convertendo o resultado para m³.",
        "A conta de água costuma vir em metros cúbicos: cada m³ equivale a mil litros.",
        recsp("147"),
        fontes("147")),
    "157": mc(
        "Um jovem lança uma bola de borracha e observa a altura h (em metros) ao longo do tempo t (em segundos). A bola quica várias vezes, perdendo altura. O gráfico mostra arcos cada vez mais baixos: o primeiro chega perto de **50 m**; o segundo, perto de **40 m**; o terceiro, a pouco mais de **30 m** (abaixo de 35 m); os seguintes, ainda mais baixos.\n\nA pergunta: quantas vezes a bola atingiu a marca de **35 metros**?\n\nA) Nenhuma\nB) Uma vez\nC) Duas vezes\nD) Quatro vezes\nE) Cinco vezes",
        "Cada arco que passa de 35 m cruza essa marca **duas vezes**: uma subindo e outra descendo.\n- 1º arco (cerca de 50 m): passa de 35 → 2 vezes\n- 2º arco (cerca de 40 m): passa de 35 → 2 vezes\n- 3º arco (pouco acima de 30 m): não chega a 35\n\nTotal: 2 + 2 = **4 vezes**. Resposta **D**." + oficial("A", "D"),
        {"A": "Os dois primeiros arcos passam claramente de 35 m.",
         "B": "Conta só um cruzamento, sem perceber que cada arco sobe e desce passando pela marca.",
         "C": "Conta um cruzamento por arco (2 arcos), esquecendo que cada um passa pela marca na subida e na descida.",
         "E": "Conta também o terceiro arco, que fica abaixo de 35 m."},
        "Imagine uma reta horizontal em h = 35. Quantas vezes a curva corta essa reta?",
        recs("157"),
        [cl(MAT, ALG, GRAF, "Leitura de gráfico: interseção com uma reta horizontal")],
        prof("157",
             "contar no gráfico quantas vezes a altura atinge um valor dado.",
             "o gráfico mostra claramente os arcos e as alturas aproximadas.",
             "o aluno precisa perceber que cada arco passa duas vezes pela mesma altura (subindo e descendo) e estimar que o terceiro arco fica abaixo de 35 m.",
             "A H6 pede interpretar a localização e a movimentação de pessoas/objetos no espaço tridimensional e sua representação no espaço bidimensional; aqui o passo decisivo é traçar mentalmente a reta h = 35 e contar os pontos em que ela corta a trajetória.",
             extra=NOTA.format(o="A", v="D", viz="158")),
        "Peça que os alunos tracem com régua a reta h = 35 sobre o gráfico e marquem os pontos de cruzamento; depois repitam para h = 20.",
        "Bolas de borracha perdem altura a cada quique porque parte da energia vira calor e som no choque com o chão.",
        recsp("157"),
        fontes("157")),
    "158": mc(
        "Uma pizzaria oferece pizza **média** (6 fatias, R$ 24,00, diâmetro **30 cm**) e **grande** (8 fatias, R$ 32,00, diâmetro **40 cm**). Cinco amigos debatem o custo-benefício:\n- **Alan:** a grande é melhor, pois a área da fatia é maior.\n- **Breno:** a média é melhor, pois tem menos fatias e cada uma tem mais pizza.\n- **Cleber:** dá na mesma, pois cada fatia custa R$ 4,00.\n- **Davidson:** dá na mesma, pois a razão entre diâmetros e preços é igual.\n- **Eric:** a grande é melhor, pois tem mais fatias, independentemente do diâmetro.\n\nA pergunta: quem apresentou o melhor argumento?\n\nA) Alan\nB) Breno\nC) Cleber\nD) Davidson\nE) Eric",
        "Cada fatia custa R$ 4,00 nas duas pizzas (24 ÷ 6 = 32 ÷ 8 = 4). Então vale a pena a pizza com a **fatia maior**.\n\nÁrea da pizza = π · r²:\n- Média (r = 15 cm): 225π cm² ÷ 6 fatias = **37,5π cm²** por fatia\n- Grande (r = 20 cm): 400π cm² ÷ 8 fatias = **50π cm²** por fatia\n\nPelo mesmo preço, a fatia da grande tem mais pizza. O argumento de **Alan** está certo. Resposta **A**." + oficial("D", "A"),
        {"B": "Ter menos fatias não garante fatia maior: a fatia da média (37,5π cm²) é menor que a da grande (50π cm²).",
         "C": "O preço da fatia é igual, mas o tamanho não; a mesma quantia compra mais pizza na grande.",
         "D": "A quantidade de pizza depende da área, que cresce com o quadrado do diâmetro, e não do diâmetro em si.",
         "E": "Mais fatias não significam mais pizza; o argumento ignora o tamanho, que é o que importa."},
        "Quanto custa cada fatia em cada pizza? Depois compare o tamanho (a área) de uma fatia de cada.",
        recs("158"),
        [cl(MAT, GEO, VOL, "Área do círculo e custo-benefício"),
         cl(MAT, NUM, "razões e proporções", "Preço por unidade de área")],
        prof("158",
             "comparar o custo-benefício de duas pizzas pela área de cada fatia.",
             "o preço da fatia é igual nas duas, o que reduz o problema a comparar áreas.",
             "Davidson usa a razão entre diâmetros, que parece correta; o aluno precisa saber que a área cresce com o quadrado do raio.",
             "A H9 pede utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos propostos como solução de problemas do cotidiano; aqui o passo decisivo é calcular a área da fatia de cada pizza e julgar os argumentos com ela.",
             extra=NOTA.format(o="D", v="A", viz="157")),
        "Peça que os alunos levem o cardápio de uma pizzaria do bairro e calculem o preço por cm² de cada tamanho.",
        "Muitas pizzarias cobram bem menos que o dobro por uma pizza de diâmetro maior, embora a área cresça mais que o dobro.",
        recsp("158"),
        fontes("158")),
    "167": mc(
        "Numa atividade de dobradura, um triângulo de papel ABC qualquer é dobrado ao longo do segmento MN, em que **M** e **N** são os pontos médios de AB e AC. O vértice A cai no ponto **D**, sobre o lado BC.\n\nA pergunta: após a dobradura, quais são exemplos de triângulos isósceles?\n\nA) CMA e CMB\nB) CAD e ADB\nC) NAM e NDM\nD) CND e DMB\nE) CND e NDM",
        "Na dobra, os segmentos que saem da linha de dobra mantêm o comprimento: **ND = NA** e **MD = MA**.\n\nComo N é ponto médio de AC: **NC = NA = ND**. Então o triângulo **CND** tem dois lados iguais (NC = ND): é isósceles.\nComo M é ponto médio de AB: **MB = MA = MD**. Então o triângulo **DMB** tem MB = MD: é isósceles.\n\nResposta **D**." + oficial("E", "D"),
        {"A": "Num triângulo qualquer, nada garante que CMA ou CMB tenham dois lados iguais.",
         "B": "Nada garante que CAD ou ADB tenham dois lados iguais num triângulo qualquer.",
         "C": "NAM e NDM são iguais entre si (um é o reflexo do outro), mas só seriam isósceles se AN = AM, o que não vale num triângulo qualquer.",
         "E": "CND é isósceles, mas NDM só seria isósceles se AN = AM."},
        "Na dobra, ND fica igual a NA. E NA é igual a quê, já que N é ponto médio de AC?",
        recs("167"),
        [cl(MAT, GEO, FIG, "Triângulos isósceles e dobradura")],
        prof("167",
             "usar as igualdades criadas pela dobra e pelos pontos médios para identificar triângulos isósceles.",
             "a figura mostra a dobra e a nova posição do vértice.",
             "o aluno precisa combinar duas igualdades (dobra e ponto médio) e lembrar que o triângulo é qualquer, o que derruba C e E.",
             "A H7 pede identificar características de figuras planas ou espaciais; aqui o passo decisivo é ver que NC = NA = ND e MB = MA = MD.",
             extra=NOTA.format(o="E", v="D", viz="168")),
        "Peça que os alunos recortem um triângulo qualquer, marquem os pontos médios, façam a dobra e meçam com régua os lados dos triângulos formados.",
        "O origami é usado na engenharia para projetar estruturas que se dobram, como painéis solares de satélites.",
        recsp("167"),
        fontes("167")),
    "168": mc(
        "O cristalino é a lente do olho que faz o ajuste fino da focalização (acomodação). Com a idade, essa capacidade diminui (presbiopia). O gráfico relaciona a acomodação máxima C (em dioptrias, di) com a idade T (em anos): é uma **reta** que vai de **8 di aos 10 anos** até **0 di aos 60 anos**.\n\nA pergunta: que expressão relaciona C e T?\n\nA) C = 2⁻ᵀ\nB) C = T² − 70T + 600\nC) C = log₂(T² − 70T + 600)\nD) C = 0,16T + 9,6\nE) C = −0,16T + 9,6",
        "O gráfico é uma reta que **desce**: a função é do 1.º grau, C = aT + b, com **a negativo**.\n\nInclinação: a = (0 − 8) ÷ (60 − 10) = −8 ÷ 50 = **−0,16**.\nAos 60 anos, C = 0: −0,16 · 60 + b = 0 → b = **9,6**.\n\nC = −0,16T + 9,6. Conferindo aos 10 anos: −1,6 + 9,6 = 8. ✔ Resposta **E**." + oficial("D", "E"),
        {"A": "É uma exponencial, cujo gráfico é uma curva, e não uma reta.",
         "B": "É uma função do 2.º grau, cujo gráfico é uma parábola, e não uma reta.",
         "C": "É um logaritmo, cujo gráfico é uma curva, e não uma reta.",
         "D": "Tem inclinação positiva: a reta subiria com a idade, mas no gráfico ela desce."},
        "O gráfico é reta ou curva? Ela sobe ou desce? Use os pontos (10, 8) e (60, 0).",
        recs("168"),
        [cl(MAT, ALG, FUNC, "Função do 1.º grau a partir do gráfico"),
         cl(MAT, ALG, GRAF, "Inclinação da reta")],
        prof("168",
             "obter a lei de uma função do 1.º grau a partir de dois pontos do gráfico.",
             "o tipo de gráfico (reta) elimina de cara as três primeiras alternativas.",
             "D e E diferem só no sinal da inclinação; o aluno precisa notar que a reta desce.",
             "A H20 pede interpretar gráfico cartesiano que represente relações entre grandezas; aqui o passo decisivo é calcular a inclinação com os pontos (10, 8) e (60, 0).",
             extra=NOTA.format(o="D", v="E", viz="167")),
        "Peça que os alunos usem a expressão para estimar a acomodação na idade deles e na de um familiar, e discutam por que muitas pessoas precisam de óculos para leitura depois dos 40.",
        "A presbiopia, a \"vista cansada\", costuma começar por volta dos 40 anos e é corrigida com óculos de leitura ou lentes multifocais.",
        recsp("168"),
        fontes("168")),
    "179": mc(
        "Em 2010, o DataSenado ouviu **1 165** pessoas com deficiência. Uma pergunta foi se o preconceito contra pessoas com deficiência, nos últimos anos, está igual, aumentando ou diminuindo. Respostas: igual, **31%**; aumentando, **10%**; diminuindo, **59%**.\n\nA pergunta: que número mais se aproxima da quantidade de pessoas que responderam \"diminuindo\"?\n\nA) 69\nB) 116\nC) 361\nD) 687\nE) 1 106",
        "59% de 1 165:\n0,59 × 1 165 ≈ **687**.\n\n(Estimativa rápida: 60% de 1 165 é 699; um pouco menos dá cerca de 687.) Resposta **D**." + oficial("E", "D"),
        {"A": "Erra a vírgula: 0,059 × 1 165 ≈ 69.",
         "B": "É cerca de 10% de 1 165, a quantidade que respondeu \"aumentando\".",
         "C": "É cerca de 31% de 1 165, a quantidade que respondeu \"igual\".",
         "E": "Não corresponde a 59% de 1 165; seria quase o total de entrevistados (95%)."},
        "59% é um pouco menos que 60%. Quanto é 60% de 1 165?",
        recs("179"),
        [cl(MAT, NUM, POT, "Porcentagem de um total"),
         cl(MAT, EST, DADOS, "Leitura de tabela com porcentagens")],
        prof("179",
             "calcular a quantidade correspondente a uma porcentagem do total.",
             "a conta é direta e dá para estimar (60% de 1 165).",
             "as alternativas trazem as quantidades das outras respostas (B e C) e um erro de vírgula (A).",
             "A H24 pede utilizar informações expressas em gráficos ou tabelas para fazer inferências; aqui o passo decisivo é aplicar os 59% da tabela ao total de 1 165 entrevistados.",
             extra=NOTA.format(o="E", v="D", viz="180")),
        "Peça que os alunos calculem as três quantidades (igual, aumentando, diminuindo) e confiram que a soma dá 1 165.",
        "A Lei Brasileira de Inclusão (Lei 13.146, de 2015) define como crime discriminar pessoas com deficiência.",
        recsp("179"),
        fontes("179")),
    "180": mc(
        "Uma empresa analisou as vendas mensais de um produto nos 12 meses após o lançamento: as vendas **cresceram de forma linear até o 5º mês**; depois **caíram, também de forma linear**, até que se **estabilizaram nos dois últimos meses**.\n\nA pergunta: qual gráfico representa as vendas em função dos meses? As alternativas são cinco gráficos (A a E).",
        "O gráfico certo precisa ter três trechos:\n1. **Reta subindo** do lançamento até o mês 5;\n2. **Reta descendo** do mês 5 até o mês 10;\n3. **Trecho horizontal** (estável) nos meses 11 e 12.\n\nO único gráfico com os três trechos é o **E**." + oficial("D", "E"),
        {"A": "Usa curvas, e não retas: o crescimento e a queda não são lineares.",
         "B": "Sobe até o mês 5 e fica estável até o fim, sem a queda.",
         "C": "Sobe até o mês 5 e cai até o mês 12, sem a estabilização dos dois últimos meses.",
         "D": "Fica estável do mês 5 ao 10 e só cai no fim: troca a ordem da queda e da estabilização."},
        "Descreva em três partes o que acontece com as vendas e procure o gráfico com essas três partes, nessa ordem.",
        recs("180"),
        [cl(MAT, ALG, GRAF, "Gráfico de função definida por partes")],
        prof("180",
             "associar uma descrição verbal em três etapas ao gráfico correspondente.",
             "os gráficos são bem diferentes entre si, e a descrição é clara.",
             "D tem os mesmos trechos que E em outra ordem; o aluno precisa conferir em que meses cada trecho acontece.",
             "A H15 pede identificar a relação de dependência entre grandezas; aqui o passo decisivo é traduzir \"crescimento linear\", \"redução linear\" e \"estabilizaram\" em reta subindo, reta descendo e trecho horizontal.",
             extra=NOTA.format(o="D", v="E", viz="179")),
        "Peça que os alunos inventem a história das vendas de um produto e desenhem o gráfico; depois troquem com um colega, que deve contar a história a partir do gráfico.",
        "Muitos produtos seguem um ciclo de vida parecido: lançamento, crescimento, queda e estabilização ou retirada do mercado.",
        recsp("180"),
        fontes("180")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

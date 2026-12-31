#!/usr/bin/env python3
"""ENEM 2011, 2ª aplicação, 2º dia (caderno 6): fichas das questões 151 a 160 (Matemática).
A Q153 fica sem ficha: o banco marca A, mas a conta e o Descomplica dão D (pedido 13 em docs/status/correcao.md)."""
from base import cl, mc, salvar
from r2011rea_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 31/12/2026 (finais da lista docs/status/listas/descomplica_2011rea_D2.txt).
# Nas 9 com ficha, a frase "A resposta correta da questão N ... é a alternativa X" traz a mesma letra do banco.
registrar("151", "uma-universidade-decidiu-promover-uma-coleta-de-informacoes-que-fornecesse-dados-para-implementar/")
registrar("152", "em-uma-fabrica-de-bebidas-maquina-que-envasa-refrigerantes-e-capaz-de-encher-150-garrafas-de-2-l/")
registrar("154", "no-labirinto-em-um-parque-de-diversoes-representado-pela-malha-quadriculada-encontram-se-sete/")
registrar("155", "taxa-de-inflacao-e-um-indice-que-aponta-em-percentuais-evolucao-media-dos-precos-de-mercadoria/")
registrar("156", "distancia-atual-entre-os-centros-da-terra-e-de-seu-satelite-natural-lua-e-de-384-405-km/")
registrar("157", "renda-de-uma-familia-e-de-r-1-75000-o-dinheiro-e-utilizado-da-seguinte-maneira-alimentacao/")
registrar("158", "os-medicamentos-imediatamente-apos-ingestao-comecam-ser-metabolizados-pelo-organismo/")
registrar("159", "jose-e-antonio-discutiam-qual-dos-dois-teria-mais-chances-de-acertar-na-loteria-jose-tinha-gasto/")
registrar("160", "o-responsavel-por-realizar-uma-avaliacao-em-uma-escola-convocou-alguns-professores-para-elaborar/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
OPER = "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)"
RAZ = "razões e proporções"
PORC = "porcentagem e juros"
DEP = "relações de dependência entre grandezas"
SEQ = "sequências e progressões"
MEDIAS = "medidas de tendência central (médias, moda e mediana)"
DADOS = "representação e análise de dados"
PROB = "noções de probabilidade"
ESC = "grandezas, unidades de medida e escalas"
EXP = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."

F = {
    "151": mc(
        "Uma universidade fez uma coleta de dados para criar ações de recuperação de estudantes que consumiam drogas no campus. O quadro mostra quantos dos 1 000 estudantes usavam cada número de tipos diferentes de droga:\n\n| Tipos de droga | Estudantes | Frequência relativa acumulada |\n|---|---|---|\n| 0 | 140 | 0,14 |\n| 1 | 100 | 0,24 |\n| 2 | 400 | 0,64 |\n| 3 | 80 | 0,72 |\n| 4 | 180 | 0,90 |\n| 5 | 50 | 0,95 |\n| 6 | 50 | 1,00 |\n\nO objetivo era atingir, no mínimo, metade dos usuários de drogas. Mas a universidade decidiu abrir um grupo de apoio só para estudantes que consumissem \"mais de dois tipos diferentes de droga\".\n\nA pergunta: a universidade atingiu seu objetivo?",
        "Usuários de drogas são todos menos os que usam 0 tipos: 1 000 − 140 = **860**.\n\nO gabarito oficial conta o grupo a partir de 2 tipos: 400 + 80 + 180 + 50 + 50 = **760** estudantes. 760 ÷ 860 ≈ 0,88 = **88%**, mais da metade. Resposta **A**.\n\nAtenção: lida ao pé da letra, a expressão \"mais de dois tipos\" deixaria de fora quem usa exatamente 2, e o grupo teria 360 estudantes (360 ÷ 860 ≈ 42%), valor que não aparece nas alternativas. A única alternativa que se obtém com os dados, considerando os usuários de drogas, é a de 88%.",
        {"B": SEM_CONTA,
         "C": SEM_CONTA,
         "D": SEM_CONTA,
         "E": "É 360 ÷ 1 000 = 36%: conta só quem usa 3 ou mais tipos e divide pelo total de estudantes, incluindo os 140 que não usam drogas. A pergunta fala em porcentagem dos alunos envolvidos com drogas."},
        "Quantos estudantes usam drogas (pelo menos 1 tipo)? Quantos usam 2 tipos ou mais? Divida um pelo outro.",
        recs("151"),
        [cl(MAT, EST, DADOS, "Leitura de tabela de frequências"),
         cl(MAT, NUM, PORC, "Porcentagem de um subgrupo")],
        prof("151",
             "calcular a porcentagem do grupo atendido em relação aos usuários de drogas.",
             "o total de usuários sai de uma subtração simples.",
             "a expressão \"mais de dois tipos\" não combina com o gabarito, que inclui quem usa 2 tipos; e dividir pelo total de estudantes, e não pelos usuários, leva a E.",
             "A H30 pede avaliar propostas de intervenção na realidade utilizando conhecimentos de estatística e probabilidade; aqui o passo decisivo é escolher a base certa (os 860 usuários) para avaliar se o grupo atinge metade deles.",
             extra="O gabarito oficial (A, 88%) só sai contando os estudantes com 2 ou mais tipos (760 ÷ 860). Com a leitura literal de \"mais de dois\" (3 ou mais), o grupo seria 360 ÷ 860 ≈ 42% dos usuários, sem alternativa correspondente. Vale discutir com a turma a diferença entre \"mais de dois\" e \"dois ou mais\"."),
        "Peça que os alunos reescrevam o enunciado de modo que ele leve sem ambiguidade aos 88% e comparem com a versão original.",
        "Muitas universidades oferecem serviços de apoio psicológico gratuitos aos seus estudantes.",
        recsp("151"),
        fontes("151")),
    "152": mc(
        "Numa fábrica de bebidas, a máquina de envase enche 150 garrafas de 2 L por minuto e pode funcionar 8 horas por dia sem parar. Para uma encomenda de 198 000 garrafas, ela funciona todos os dias a partir do dia 10, sempre das 8 h às 16 h.\n\nA pergunta: em que dia e hora a máquina termina a tarefa?",
        "Em um dia de trabalho (8 h = 480 min): 150 × 480 = **72 000 garrafas**.\n- Dia 10: 72 000 (total 72 000);\n- dia 11: 72 000 (total 144 000);\n- faltam 198 000 − 144 000 = 54 000 garrafas, que levam 54 000 ÷ 150 = 360 min = **6 h**.\n\nNo dia 12, começando às 8 h, a máquina termina às **14 h**. Resposta **B**.",
        {"A": "Conta só um dia completo (o dia 10) antes do último: até o dia 11 às 14 h seriam 72 000 + 54 000 = 126 000 garrafas, menos que a encomenda.",
         "C": "Conta três dias completos antes do último: até o dia 13 às 14 h seriam 3 × 72 000 + 54 000 = 270 000 garrafas, mais que a encomenda.",
         "D": SEM_CONTA,
         "E": SEM_CONTA},
        "Quantas garrafas a máquina enche em um dia inteiro de trabalho? Quantos dias completos cabem na encomenda, e quanto tempo sobra?",
        recs("152"),
        [cl(MAT, NUM, RAZ, "Produção por unidade de tempo"),
         cl(MAT, GEO, ESC, "Conversão de horas em minutos")],
        prof("152",
             "calcular a produção diária da máquina e localizar o dia e a hora em que a encomenda termina.",
             "as contas dão números inteiros.",
             "o aluno precisa contar os dias a partir do dia 10 (que já é um dia de trabalho) e converter os minutos restantes em horas.",
             "A H16 pede resolver situação-problema envolvendo a variação de grandezas, direta ou inversamente proporcionais; aqui o passo decisivo é usar a proporção entre garrafas e tempo para achar os 360 minutos finais."),
        "Peça que os alunos montem uma tabela dia a dia com a produção acumulada até completar a encomenda.",
        "Linhas de envase automáticas enchem, tampam e rotulam milhares de garrafas por hora nas fábricas de bebidas.",
        recsp("152"),
        fontes("152")),
    "154": mc(
        "Num labirinto de parque, representado por uma malha de quadrados de 1 cm de lado, há sete crianças, marcadas pela inicial do nome: Ana (A), Carol (C), Samanta (S), Denise (D), Roberta (R), Eliana (E) e Larissa (L). Elas só se deslocam na vertical ou na horizontal.\n\nA pergunta: Ana está à mesma distância de Samanta e de quem?",
        "Como só se anda na vertical e na horizontal, a distância é a soma dos quadradinhos andados para os lados e para cima ou para baixo. Contando na malha a partir de Ana:\n- Samanta: 4 para a direita e 1 para baixo = **5 cm**;\n- Denise: 1 para a direita e 4 para baixo = **5 cm**;\n- Carol: 3 cm; Eliana: 6 cm; Larissa: 6 cm; Roberta: 10 cm.\n\nAna está à mesma distância (5 cm) de Samanta e de **Denise**. Resposta **B**.",
        {"A": "Carol está a 3 cm de Ana (3 para a direita, na mesma linha), e não a 5 cm.",
         "C": "Eliana está a 6 cm de Ana (3 para a direita e 3 para baixo).",
         "D": "Larissa está a 6 cm de Ana (1 para a direita e 5 para baixo).",
         "E": "Roberta está a 10 cm de Ana (5 para a direita e 5 para baixo)."},
        "Conte quantos lados de quadradinho Ana anda, só na horizontal e na vertical, até Samanta. Quem está à mesma distância?",
        recs("154"),
        [cl(MAT, GEO, ESC, "Distância em malha quadriculada"),
         cl(MAT, GEO, "características das figuras geométricas planas e espaciais", "Localização no plano")],
        prof("154",
             "medir distâncias numa malha quando o deslocamento é só horizontal e vertical.",
             "basta contar quadradinhos na malha.",
             "o aluno que mede em linha reta (na diagonal) obtém valores diferentes; é preciso respeitar a regra do deslocamento.",
             "A H6 pede interpretar a localização e a movimentação de pessoas/objetos no espaço tridimensional e sua representação no espaço bidimensional; aqui o passo decisivo é somar os deslocamentos horizontal e vertical."),
        "Peça que os alunos usem o mapa de ruas do bairro (quarteirões como malha) para comparar a distância a pé com a distância em linha reta.",
        "Aplicativos de mapa calculam rotas a pé seguindo as ruas, como o deslocamento só horizontal e vertical da questão.",
        recsp("154"),
        fontes("154")),
    "155": mc(
        "Texto do Dieese: a taxa de inflação aponta a evolução média dos preços, mas cada família a sente de um jeito, conforme o peso de cada item no orçamento. Considere um grupo cujos salários crescem 10,0% ao ano, enquanto a inflação, para esse grupo, cresce 6,0% ao ano.\n\nA pergunta: qual será, aproximadamente, o aumento percentual do poder de compra desse grupo em dois anos?",
        "Poder de compra = salário ÷ preços. Em um ano, ele é multiplicado por 1,10 ÷ 1,06 ≈ 1,0377.\n\nEm dois anos: 1,0377² ≈ **1,077**, um aumento de cerca de **7,7%**. Resposta **B**.",
        {"A": "É 10% − 6% = 4%: o ganho de um ano só, e calculado por subtração.",
         "C": "É 2 × (10% − 6%) = 8%: subtrai as taxas e soma os dois anos, sem dividir os fatores.",
         "D": "É 1,10² − 1,06² = 1,21 − 1,1236 ≈ 8,6%: subtrai os aumentos acumulados em vez de dividir os fatores.",
         "E": SEM_CONTA},
        "Se o salário vira 1,10 e os preços viram 1,06, quanto o salário compra a mais? Repita para o segundo ano.",
        recs("155"),
        [cl(MAT, NUM, PORC, "Aumentos sucessivos e poder de compra"),
         cl(MAT, NUM, RAZ, "Razão entre salário e preços")],
        prof("155",
             "calcular a variação do poder de compra dividindo o fator de aumento do salário pelo da inflação, em dois anos.",
             "os dados são poucos e as taxas são constantes.",
             "a tentação é subtrair as taxas (A e C); o aluno precisa ver que o poder de compra é uma razão entre fatores.",
             "A H18 pede avaliar propostas de intervenção na realidade envolvendo variação de grandezas; aqui o passo decisivo é usar a razão 1,10 ÷ 1,06 e elevá-la ao quadrado."),
        "Peça que os alunos simulem o salário e o preço de uma cesta de produtos por dois anos e calculem quantas cestas o salário compra em cada ano.",
        "O IPCA, calculado pelo IBGE, é o índice oficial de inflação do Brasil.",
        recsp("155"),
        fontes("155")),
    "156": mc(
        "A distância entre os centros da Terra e da Lua é de 384 405 km e aumenta 4 cm por ano. O baricentro (centro de gravidade) do sistema está a 1 737 km da superfície da Terra, por dentro dela, e essa distância diminui aos poucos. Daqui a 3 bilhões de anos, ele estará fora da Terra, e a Lua deixará de ser nosso satélite (*Nova Escola*, 2007).\n\nA pergunta: quantos centímetros por ano, em média, o baricentro se aproximará da superfície terrestre até lá?",
        "O baricentro precisa percorrer 1 737 km em 3 bilhões de anos.\n\n1 737 km = 1 737 × 100 000 cm = 173 700 000 cm.\n\n173 700 000 ÷ 3 000 000 000 = **0,0579 cm por ano**. Resposta **A**.",
        {"B": "É 10 vezes o valor certo: erro de uma potência de 10 na conversão de km para cm.",
         "C": "É 100 vezes o valor certo: erro de duas potências de 10 na conversão de km para cm.",
         "D": "É 384 405 km (em cm) ÷ 3 bilhões: usa a distância entre a Terra e a Lua, e não a distância do baricentro à superfície.",
         "E": SEM_CONTA},
        "Que distância o baricentro precisa percorrer até chegar à superfície? Converta para centímetros e divida pelo número de anos.",
        recs("156"),
        [cl(MAT, GEO, ESC, "Conversão de quilômetros em centímetros"),
         cl(MAT, NUM, RAZ, "Taxa média de variação")],
        prof("156",
             "calcular a taxa média anual de aproximação do baricentro, com conversão de unidades.",
             "o enunciado dá diretamente a distância e o tempo.",
             "o texto tem dados que não entram na conta (384 405 km e 4 cm por ano), e a conversão de km para cm com números grandes exige cuidado com as potências de 10.",
             "A H17 pede analisar informações envolvendo a variação de grandezas como recurso para a construção de argumentação; aqui o passo decisivo é selecionar os dados certos (1 737 km e 3 bilhões de anos) entre os do texto."),
        "Peça que os alunos escrevam os números da questão em notação científica e refaçam a divisão.",
        "Os astronautas das missões Apollo deixaram espelhos na Lua, usados até hoje para medir a distância Terra-Lua com raios laser.",
        recsp("156"),
        fontes("156")),
    "157": mc(
        "A renda de uma família é de R$ 1 750,00, assim usada: alimentação R$ 600,00; saúde R$ 300,00; transporte R$ 150,00; educação R$ 350,00; lazer R$ 200,00; gastos eventuais R$ 100,00; poupança R$ 50,00. Em julho, o gasto com alimentação diminuiu 4%, o de transporte aumentou 10% e o de educação aumentou 10%.\n\nA pergunta: para continuar usando os R$ 1 750,00, mantendo as demais despesas, o que a família deve fazer com o valor da poupança?",
        "Variações em reais:\n- alimentação: −4% de 600 = **−24**;\n- transporte: +10% de 150 = **+15**;\n- educação: +10% de 350 = **+35**.\n\nOs gastos aumentam 15 + 35 − 24 = **R$ 26,00**, que saem da poupança: 50 − 26 = 24.\n\nR$ 26 é 26 ÷ 50 = **52%** dos R$ 50. A família deve **diminuí-la em 52%**. Resposta **E**.",
        {"A": SEM_CONTA,
         "B": SEM_CONTA,
         "C": SEM_CONTA,
         "D": "Confunde o valor em reais (R$ 26,00) com a porcentagem; R$ 26 representa 52% dos R$ 50 da poupança."},
        "Calcule em reais quanto cada gasto mudou. Quanto falta no total? Quanto isso representa dos R$ 50 da poupança?",
        recs("157"),
        [cl(MAT, NUM, PORC, "Porcentagem em orçamento familiar"),
         cl(MAT, NUM, OPER, "Saldo de aumentos e reduções")],
        prof("157",
             "calcular em reais as variações dos gastos e expressar o ajuste da poupança em porcentagem.",
             "as porcentagens são simples (4% e 10%).",
             "o aluno precisa transformar R$ 26 em porcentagem da poupança; parar no 26 leva a D.",
             "A H4 pede avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas; aqui o passo decisivo é comparar a variação de R$ 26 com o valor da poupança, e não com a renda."),
        "Peça que os alunos montem um orçamento mensal fictício e simulem o efeito de aumentos e reduções nos gastos sobre a poupança.",
        "A caderneta de poupança é uma das aplicações financeiras mais conhecidas do Brasil.",
        recsp("157"),
        fontes("157")),
    "158": mc(
        "Após a ingestão, um medicamento é metabolizado e sua concentração no sangue diminui (decaimento). A meia-vida é o tempo para o teor cair à metade. Um médico receitou comprimidos de 800 mg, com meia-vida de 6 horas, a cada 12 horas, por 3 dias. Teor acima de 1 520 mg é superdosagem, com risco de intoxicação. O paciente sugeriu tomar de 6 em 6 horas.\n\nA pergunta: tomando de 6 em 6 horas, em quanto tempo o paciente correria o risco de estar intoxicado?",
        "A cada 6 horas o teor cai à metade e o paciente toma mais 800 mg:\n- 0 h: 800 mg;\n- 6 h: 400 + 800 = 1 200 mg;\n- 12 h: 600 + 800 = 1 400 mg;\n- 18 h: 700 + 800 = 1 500 mg;\n- **24 h: 750 + 800 = 1 550 mg**, acima de 1 520 mg.\n\nO risco de intoxicação aparece em **24 horas**. Resposta **B**.",
        {"A": "Em 12 horas o teor é de 1 400 mg, ainda abaixo de 1 520 mg.",
         "C": "Em 24 horas o teor já passa de 1 520 mg; 36 horas é depois do momento do risco.",
         "D": "Em 24 horas o teor já passa de 1 520 mg; 48 horas é depois do momento do risco.",
         "E": "72 horas são os 3 dias do tratamento; o risco aparece bem antes, em 24 horas."},
        "Monte uma tabela de 6 em 6 horas: metade do que havia mais 800 mg. Quando o teor passa de 1 520 mg?",
        recs("158"),
        [cl(MAT, NUM, SEQ, "Sequência com meia-vida e novas doses"),
         cl(MAT, ALG, EXP, "Decaimento exponencial")],
        prof("158",
             "acompanhar, dose a dose, o teor do medicamento no sangue e achar quando passa do limite.",
             "as contas são metades e somas de números redondos.",
             "o aluno precisa entender que o resto da dose anterior se soma à nova; quem considera só a dose nova nunca chega ao limite.",
             "A H4 pede avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas; aqui o passo decisivo é calcular a sequência de teores para sustentar o argumento do médico."),
        "Peça que os alunos refaçam a tabela para o esquema de 12 em 12 horas e verifiquem se o teor ultrapassa 1 520 mg.",
        "As bulas de medicamentos informam a dose e o intervalo entre as doses, que não devem ser alterados sem orientação médica.",
        recsp("158"),
        fontes("158")),
    "159": mc(
        "José gastou R$ 14,00 numa aposta de 7 números na Mega-Sena; Antônio gastou R$ 15,00 em três apostas da Quina, sem repetir números. Eles compararam a chance de José acertar a quadra da Mega-Sena e a de Antônio acertar o terno da Quina. As tabelas da Caixa mostram: na Mega-Sena, aposta de 7 números (R$ 14,00), quadra com probabilidade de 1 em 1 038; na Quina, aposta de 7 números (R$ 5,00), terno com probabilidade de 1 em 261.\n\nA pergunta: qual é a razão entre as probabilidades de acerto de José e de Antônio nos menores prêmios?",
        "José: uma aposta de 7 números na Mega-Sena → probabilidade de **1/1 038** na quadra.\n\nAntônio: R$ 15,00 = três apostas de R$ 5,00, cada uma de 7 números na Quina, sem repetir números → probabilidade de cerca de **3/261** no terno.\n\nRazão José ÷ Antônio = (1/1 038) ÷ (3/261) = 261/(3 × 1 038) = **261/3 114**. Como é menor que 1, **Antônio tem mais chances**. Resposta **A**.",
        {"B": SEM_CONTA,
         "C": "É 1 038/261: inverte a razão e esquece que Antônio fez três apostas; e a conclusão de que José tem mais chances está errada.",
         "D": "É a razão invertida (Antônio ÷ José); a pergunta pede a de José pela de Antônio.",
         "E": "A razão está invertida, e a conclusão também: Antônio é quem tem mais chances."},
        "Quantas apostas de 7 números Antônio fez com R$ 15,00? Qual é a probabilidade de cada um? Divida a de José pela de Antônio.",
        recs("159"),
        [cl(MAT, EST, PROB, "Comparação de probabilidades em loterias"),
         cl(MAT, EST, DADOS, "Leitura de tabelas de probabilidade")],
        prof("159",
             "obter as probabilidades nas tabelas e comparar as chances pela razão entre elas.",
             "as probabilidades já estão prontas nas tabelas.",
             "o aluno precisa descobrir que Antônio fez três apostas de 7 números (R$ 5,00 cada), somar as chances e montar a razão na ordem pedida.",
             "A H29 pede utilizar conhecimentos de estatística e probabilidade como recurso para a construção de argumentação; aqui o passo decisivo é montar a razão José ÷ Antônio e interpretá-la para decidir quem tem mais chances.",
             extra="Somar 3 × (1/261) é uma aproximação aceita pela questão: como as apostas não repetem números, os eventos de acerto são praticamente disjuntos."),
        "Peça que os alunos calculem quantas apostas simples de cada loteria cabem em R$ 30,00 e comparem as chances do menor prêmio.",
        "A Caixa publica na internet a probabilidade de acerto de cada faixa de prêmio das suas loterias.",
        recsp("159"),
        fontes("159")),
    "160": mc(
        "Cada professor deveria elaborar, em média, no mínimo 13 questões por dia durante uma semana. Nos seis primeiros dias, um professor elaborou 15, 12, 11, 12, 13 e 14 questões.\n\nA pergunta: qual é a quantidade mínima de questões que ele deve elaborar no último dia para cumprir a meta?",
        "Média de 13 em 7 dias = total de 7 × 13 = **91 questões**.\n\nNos seis primeiros dias: 15 + 12 + 11 + 12 + 13 + 14 = **77**.\n\nNo último dia: 91 − 77 = **14 questões**. Resposta **D**.",
        {"A": SEM_CONTA,
         "B": SEM_CONTA,
         "C": "É a própria média pedida; mas como nos seis dias ele ficou abaixo dela (77 < 78), precisa compensar no último dia.",
         "E": SEM_CONTA},
        "Para ter média 13 em 7 dias, quantas questões ele precisa no total? Quantas já fez?",
        recs("160"),
        [cl(MAT, EST, MEDIAS, "Média aritmética e valor que falta"),
         cl(MAT, NUM, OPER, "Soma e subtração")],
        prof("160",
             "usar a média para calcular o total necessário e o valor que falta.",
             "os números são pequenos.",
             "C atrai quem repete a média sem fazer as contas.",
             "A H28 pede resolver situação-problema que envolva conhecimentos de estatística e probabilidade; aqui o passo decisivo é transformar a média em total (7 × 13)."),
        "Peça que cada aluno calcule que nota precisa tirar na última prova do bimestre para atingir a média da escola.",
        "Muitas escolas calculam a nota do bimestre como média de várias avaliações, como na questão.",
        recsp("160"),
        fontes("160")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

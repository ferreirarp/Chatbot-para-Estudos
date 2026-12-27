#!/usr/bin/env python3
"""ENEM 2011, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 171 a 180 (Matemática)."""
from base import cl, mc, salvar
from r2011reg_D2_comum import MAT, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 27/12/2026 (endereços da lista docs/status/listas/descomplica_2011_D2.txt).
# Em todas as 10, a frase "A resposta correta da questão N ... é a alternativa X" traz o número certo da questão
# e a letra do gabarito oficial.
registrar("171", "o-grafico-mostra-velocidade-de-conexao-internet-utilizada-em-domicilios-no-brasil/")
registrar("172", "um-tecnico-em-refrigeracao-precisa-revisar-todos-os-pontos-de-saida-de-ar-de-um-escritorio-com-varia/")
registrar("173", "o-termo-agronegocio-nao-se-refere-agricultura-e-pecuaria-pois-atividades-ligadas/")
registrar("174", "o-setor-de-recursos-humanos-de-uma-empresa-vai-realizar-uma-entrevista-com-120-candidatos-uma-vaga/")
registrar("175", "uma-enquete-realizada-em-marco-de-2010-perguntava-aos-internautas-se-eles-acreditavam/")
registrar("176", "cor-de-uma-estrela-tem-relacao-com-temperatura-em-sua-superficie-estrelas-nao-muito-quentes/")
registrar("177", "considere-que-uma-pessoa-decida-investir-uma-determinada-quantia-e-que-lhe-sejam-apresentadas-tres/")
registrar("178", "resistencia-das-vigas-de-de-dado-comprimento-e-diretamente-proporcional-largura-b/")
registrar("179", "uma-empresa-de-telefone-fixa-oferece-dois-planos-aos-seus-clientes-no-plano-k-o-cliente-paga-r-29/")
registrar("180", "uma-industria-fabrica-um-unico-tipo-de-produto-e-sempre-vende-tudo-o-que-produz-o-custo-total-para/")

NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
RAZ = "razões e proporções"
DEP = "relações de dependência entre grandezas"
POT = "porcentagem e juros"
CONT = "princípios de contagem"
FIG = "características das figuras geométricas planas e espaciais"
DADOS = "representação e análise de dados"
PROB = "noções de probabilidade"
GRAF = "gráficos e funções"
FUNC = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
EQ = "equações e inequações"

F = {
    "171": mc(
        "Gráfico de uma pesquisa de 2009 do Comitê Gestor da Internet (CGI) com a porcentagem de domicílios segundo a velocidade de conexão à internet: até 256 kbps, **34%**; entre 256 kbps e 1 Mbps, **20%**; de 1 a 2 Mbps, **15%**; entre 2 e 4 Mbps, **5%**; de 4 a 8 Mbps, **1%**; acima de 8 Mbps, **1%**; não sabe/não responde, **24%**.\n\nA pergunta: escolhendo ao acaso um domicílio pesquisado, qual a chance de ele ter conexão de **pelo menos 1 Mbps**?\n\nA) 0,45\nB) 0,42\nC) 0,30\nD) 0,22\nE) 0,15",
        "\"Pelo menos 1 Mbps\" quer dizer 1 Mbps ou mais. Somam-se as faixas a partir de 1 Mbps:\n15% + 5% + 1% + 1% = **22%**.\n\nEm forma decimal, **0,22**. Resposta **D**.\n\n(As faixas abaixo de 1 Mbps e o grupo \"não sabe/não responde\" ficam de fora.)",
        {"A": "Não corresponde à soma das faixas de 1 Mbps ou mais (22%).",
         "B": "Inclui a faixa entre 256 kbps e 1 Mbps, que fica abaixo de 1 Mbps: 20 + 15 + 5 + 1 + 1 = 42.",
         "C": "Não corresponde à soma das faixas de 1 Mbps ou mais (22%).",
         "E": "Considera só a faixa de 1 a 2 Mbps e esquece as velocidades maiores."},
        "\"Pelo menos 1 Mbps\" inclui todas as faixas de 1 Mbps para cima. Quais barras são essas?",
        recs("171"),
        [cl(MAT, EST, PROB, "Probabilidade a partir de porcentagens"),
         cl(MAT, EST, DADOS, "Leitura de gráfico de barras")],
        prof("171",
             "somar as porcentagens das faixas que atendem à condição \"pelo menos 1 Mbps\".",
             "as porcentagens já estão escritas sobre as barras.",
             "o aluno precisa interpretar \"pelo menos\" e não incluir a faixa que termina em 1 Mbps (B é essa armadilha).",
             "A H28 pede resolver situação-problema que envolva conhecimentos de estatística e probabilidade; aqui o passo decisivo é traduzir \"pelo menos 1 Mbps\" nas quatro barras da direita, sem a de \"não sabe\"."),
        "Peça que os alunos escrevam frases com \"pelo menos\", \"no máximo\" e \"mais de\" e indiquem, para cada uma, quais barras do gráfico entram na conta.",
        "O Comitê Gestor da Internet no Brasil (CGI.br) faz periodicamente a pesquisa TIC Domicílios sobre o acesso à internet nas casas brasileiras.",
        recsp("171"),
        fontes("171")),
    "172": mc(
        "Um técnico precisa revisar os pontos de saída de ar de um escritório. Na figura, cada letra é uma saída de ar e cada segmento é uma tubulação: a linha de cima liga **L, G e F**; L liga-se a K; G liga-se a I; F liga-se a I e a H; I liga-se a H, a K e a J; K liga-se a J; e J liga-se a H.\n\nA pergunta: começando em **K** e terminando em **F**, sem passar mais de uma vez por nenhum ponto (e passando por todos), qual é o caminho?\n\nA) K, I e F\nB) K, J, I, G, L e F\nC) K, L, G, I, J, H e F\nD) K, J, H, I, G, L e F\nE) K, L, G, I, H, J e F",
        "O caminho precisa passar pelos **7 pontos** (K, L, G, I, J, H, F), cada um uma vez, e só por tubulações que existem.\n\nConferindo **C**: K–L, L–G, G–I, I–J, J–H, H–F. Todos esses segmentos existem e nenhum ponto se repete. Resposta **C**.",
        {"A": "Pula vários pontos (L, G, J e H) e não revisa todas as saídas.",
         "B": "Deixa de fora o ponto H; além disso, para ir de L até F é preciso passar de novo por G.",
         "D": "Termina indo de L para F, mas não há tubulação direta: o caminho passaria de novo por G.",
         "E": "Termina indo de J para F, mas não há tubulação ligando J a F."},
        "Teste cada alternativa na figura: os segmentos existem? Todos os pontos aparecem uma única vez?",
        recs("172"),
        [cl(MAT, GEO, FIG, "Percurso em um esquema de pontos e ligações")],
        prof("172",
             "encontrar, num esquema de pontos e ligações, um caminho que passe por todos os pontos uma única vez.",
             "dá para testar cada alternativa seguindo os segmentos com o dedo.",
             "o aluno precisa perceber que ir de L até F obriga a passar de novo por G (D) e conferir se cada ligação existe de fato (E).",
             "A H6 pede interpretar a localização e a movimentação de pessoas/objetos no espaço tridimensional e sua representação no espaço bidimensional; aqui o passo decisivo é seguir o trajeto na planta e checar, segmento por segmento, se a ligação existe."),
        "Peça que os alunos desenhem a planta simplificada da escola com pontos e ligações e procurem um trajeto que passe por todas as salas uma única vez.",
        "A limpeza e a manutenção periódicas dos aparelhos de ar-condicionado ajudam a manter a qualidade do ar em ambientes fechados.",
        recsp("172"),
        fontes("172")),
    "173": mc(
        "Gráfico do CEPEA com a participação percentual do agronegócio no PIB brasileiro, de 1998 a 2008: 21,33 (1998); 22,24; 22,87; 23,26 (2001); 25,31; **28,28 (2003)**; 27,79; 25,83; **23,92 (2006)**; 24,74; 26,46 (2008). Um palestrante ressaltou uma queda da participação e a recuperação posterior.\n\nA pergunta: segundo o gráfico, entre quais anos ocorreu o período de queda?\n\nA) 1998 e 2001\nB) 2001 e 2003\nC) 2003 e 2006\nD) 2003 e 2007\nE) 2003 e 2008",
        "O ponto mais alto é **2003 (28,28%)**. A partir dele, os valores caem ano a ano: 27,79 (2004), 25,83 (2005) e **23,92 (2006)**, o ponto mais baixo depois do pico. Em 2007 (24,74) a participação volta a subir.\n\nA queda vai de **2003 a 2006**. Resposta **C**.",
        {"A": "De 1998 a 2001 a participação cresce, de 21,33% para 23,26%.",
         "B": "De 2001 a 2003 a participação cresce, de 23,26% para 28,28%.",
         "D": "Inclui 2007, quando a participação já voltou a subir (de 23,92% para 24,74%).",
         "E": "Inclui 2007 e 2008, que já são parte da recuperação."},
        "Encontre o ponto mais alto e, depois dele, o ponto em que a curva para de descer.",
        recs("173"),
        [cl(MAT, ALG, GRAF, "Intervalos de crescimento e decrescimento"),
         cl(MAT, EST, DADOS, "Leitura de gráfico de linha")],
        prof("173",
             "identificar num gráfico de linha o intervalo em que os valores diminuem.",
             "os valores estão escritos em cada ponto.",
             "o aluno precisa localizar onde a queda termina: D e E estendem o intervalo para anos de recuperação.",
             "A H20 pede interpretar gráfico cartesiano que represente relações entre grandezas; aqui o passo decisivo é achar o pico (2003) e o vale seguinte (2006)."),
        "Peça que os alunos marquem no gráfico, com cores diferentes, os trechos de subida e de descida e escrevam cada intervalo.",
        "O CEPEA, centro de pesquisa ligado à Esalq/USP, calcula e divulga o PIB do agronegócio brasileiro.",
        recsp("173"),
        fontes("173")),
    "174": mc(
        "Uma empresa vai entrevistar **120 candidatos**. Cada um recebe um número, e a lista é posta em **ordem crescente** para a convocação. Por um defeito, foram gerados números de **5 algarismos distintos**, sem nenhum dígito par.\n\nA pergunta: qual é a ordem de chamada do candidato com o número **75 913**?\n\nA) 24\nB) 31\nC) 32\nD) 88\nE) 89",
        "Os algarismos ímpares são **1, 3, 5, 7 e 9**. Com os 5 distintos, há 5! = 120 números, um para cada candidato.\n\nConte quantos vêm **antes** de 75 913:\n- começando por 1, 3 ou 5: 3 × 4! = 3 × 24 = **72**\n- começando por 71 ou 73: 2 × 3! = 2 × 6 = **12**\n- começando por 751 ou 753: 2 × 2! = 2 × 2 = **4**\n- começando por 759: o menor é 75 913, o próprio número.\n\nAntes dele: 72 + 12 + 4 = **88** números. Logo, 75 913 é o **89º**. Resposta **E**.",
        {"A": "24 é a quantidade de números que começam por um mesmo algarismo (4!), não a posição.",
         "B": "Não corresponde à contagem dos números menores que 75 913.",
         "C": "Não corresponde à contagem dos números menores que 75 913.",
         "D": "88 é a quantidade de números que vêm antes de 75 913; a posição dele é a seguinte, 89."},
        "Conte em blocos: quantos números começam por 1? E por 3, por 5? Depois, entre os que começam por 7, quantos vêm antes de 75 913?",
        recs("174"),
        [cl(MAT, NUM, CONT, "Permutações e ordem crescente")],
        prof("174",
             "contar, em blocos, quantas permutações vêm antes de um número dado.",
             "a contagem por blocos (4!, 3!, 2!) é organizada.",
             "o aluno precisa contar etapa por etapa sem pular casos e lembrar de somar 1 no final (D é a quantidade de números anteriores, não a posição).",
             "A H2 pede identificar padrões numéricos ou princípios de contagem; aqui o passo decisivo é fixar os primeiros algarismos e contar as permutações do restante."),
        "Peça que os alunos listem em ordem todas as permutações de 1, 2 e 3 e depois de 1, 2, 3 e 4, para perceber o padrão dos blocos.",
        "Sorteios eletrônicos costumam usar geradores de números aleatórios; programar a regra errada, como nessa questão, muda os números que podem sair.",
        recsp("174"),
        fontes("174")),
    "175": mc(
        "Uma enquete de março de 2010 perguntou a internautas se as atividades humanas provocam o aquecimento global. Responderam **279** pessoas. O gráfico mostra: SIM, **67%**; NÃO, **25%**; NÃO SEI AVALIAR, **8%**.\n\nA pergunta: quantos internautas responderam \"NÃO\"?\n\nA) Menos de 23\nB) Mais de 23 e menos de 25\nC) Mais de 50 e menos de 75\nD) Mais de 100 e menos de 190\nE) Mais de 200",
        "25% é um quarto do total:\n279 × 0,25 = **69,75**, ou seja, cerca de **70** pessoas.\n\nEsse número está entre 50 e 75. Resposta **C**.",
        {"A": "Não corresponde a 25% de 279 (cerca de 70).",
         "B": "Confunde a porcentagem (25%) com o número de pessoas.",
         "D": "Corresponde ao grupo do SIM (67% de 279 ≈ 187), não ao do NÃO.",
         "E": "Não corresponde a 25% de 279; seria mais de dois terços do total."},
        "25% é a quarta parte. Quanto é um quarto de 279, aproximadamente?",
        recs("175"),
        [cl(MAT, EST, DADOS, "Leitura de gráfico de barras com porcentagens"),
         cl(MAT, NUM, POT, "Porcentagem de um total")],
        prof("175",
             "calcular a quantidade de pessoas correspondente a uma porcentagem do total.",
             "25% é uma fração simples (um quarto), e as alternativas são faixas largas.",
             "o aluno que lê 25% como 25 pessoas marca B.",
             "A H25 pede resolver problema com dados apresentados em tabelas ou gráficos; aqui o passo decisivo é aplicar a porcentagem do gráfico ao total de 279 respostas."),
        "Peça que os alunos façam uma enquete na turma, calculem as porcentagens e montem o gráfico de barras.",
        "Os relatórios do IPCC, o painel científico da ONU sobre o clima, concluem que as atividades humanas são a principal causa do aquecimento global recente.",
        recsp("175"),
        fontes("175")),
    "176": mc(
        "A cor de uma estrela tem relação com a temperatura da sua superfície. A tabela traz dados de estrelas da sequência principal (luminosidade, massa e raio tomando o Sol como unidade; temperatura em kelvin): O5, 40 000 K, luminosidade 5 × 10⁵; **B0, 28 000 K, luminosidade 2 × 10⁴**; A0, 9 900 K, luminosidade 80; **G2 (o Sol), 5 770 K, luminosidade 1**; M0, 3 480 K, luminosidade 0,06.\n\nA pergunta: para uma estrela com temperatura **5 vezes maior** que a do Sol, qual a ordem de grandeza da luminosidade?\n\nA) 20 000 vezes a luminosidade do Sol\nB) 28 000 vezes a luminosidade do Sol\nC) 28 850 vezes a luminosidade do Sol\nD) 30 000 vezes a luminosidade do Sol\nE) 50 000 vezes a luminosidade do Sol",
        "Temperatura da estrela: 5 × 5 770 = **28 850 K**.\n\nO valor mais próximo na tabela é o da classe **B0 (28 000 K)**, cuja luminosidade é 2 × 10⁴ = **20 000** vezes a do Sol.\n\nResposta **A**.",
        {"B": "28 000 é a temperatura da classe B0, em kelvin, não a luminosidade.",
         "C": "28 850 é a temperatura da estrela (5 × 5 770), não a luminosidade.",
         "D": "Não está na tabela; a luminosidade da classe B0 é 2 × 10⁴.",
         "E": "Não corresponde à luminosidade da classe B0 (2 × 10⁴ = 20 000)."},
        "Calcule a temperatura da estrela e procure na tabela a classe com temperatura mais próxima. Qual é a luminosidade dela?",
        recs("176"),
        [cl(MAT, EST, DADOS, "Inferência a partir de tabela"),
         cl(MAT, NUM, "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Notação científica")],
        prof("176",
             "usar a tabela para estimar a luminosidade de uma estrela a partir da temperatura.",
             "a conta é uma só (5 × 5 770) e a classe B0 fica muito perto do resultado.",
             "a luminosidade não cresce na mesma proporção da temperatura (quem multiplica a luminosidade do Sol por 5 erra), e B e C trazem temperaturas no lugar da luminosidade.",
             "A H24 pede utilizar informações expressas em gráficos ou tabelas para fazer inferências; aqui o passo decisivo é localizar na tabela a classe com temperatura próxima de 28 850 K e ler a luminosidade dela."),
        "Peça que os alunos coloquem a temperatura e a luminosidade das cinco classes num gráfico e discutam por que a relação não é uma reta.",
        "O Sol é uma estrela de classe G, de cor amarelada, com temperatura de superfície em torno de 5 800 K.",
        recsp("176"),
        fontes("176")),
    "177": mc(
        "Uma pessoa pode investir uma quantia por um ano em três opções: **A**, 3% ao mês; **B**, 36% ao ano; **C**, 18% ao semestre. Os rendimentos incidem sobre o valor do período anterior (juros compostos). Um quadro dá aproximações de 1,03ⁿ: n = 3, 1,093; n = 6, 1,194; n = 9, 1,305; **n = 12, 1,426**.\n\nA pergunta: qual investimento tem a maior rentabilidade anual?\n\nA) Qualquer um, pois as três rendem 36% ao ano\nB) A ou C, pois ambos rendem 39% ao ano\nC) O investimento A, pois sua rentabilidade anual é maior que as de B e C\nD) O investimento B, pois 36% é maior que 3% e 18%\nE) O investimento C, pois 39% ao ano é maior que os 36% de A e B",
        "Compare tudo no mesmo período, **um ano**:\n- **A:** 12 meses a 3% → 1,03¹² ≈ 1,426 → rende **42,6%**\n- **B:** **36%**\n- **C:** 2 semestres a 18% → 1,18² = 1,3924 → rende cerca de **39,2%**\n\nO investimento A rende mais. Resposta **C**.",
        {"A": "Soma as taxas em vez de compor: 12 × 3% = 36% e 2 × 18% = 36%. Com juros compostos, A e C rendem mais que 36%.",
         "B": "C rende cerca de 39%, mas A rende cerca de 42,6%.",
         "D": "Compara taxas de períodos diferentes (mês, semestre e ano) como se fossem iguais.",
         "E": "Acerta os 39% de C, mas A rende 42,6%, e não 36%."},
        "Converta tudo para um ano. Com juros compostos, 3% ao mês durante 12 meses é 1,03 elevado a 12. O quadro dá esse valor.",
        recs("177"),
        [cl(MAT, NUM, POT, "Juros compostos e taxas equivalentes")],
        prof("177",
             "comparar taxas de juros compostos de períodos diferentes, convertendo-as para um ano.",
             "o quadro já dá 1,03¹², e 1,18² é uma conta curta.",
             "o aluno que soma as taxas (juros simples) acha 36% para as três (A); é preciso compor os períodos.",
             "A H17 pede analisar informações envolvendo a variação de grandezas como recurso para a construção de argumentação; aqui o passo decisivo é levar as três taxas ao mesmo período, compondo os juros."),
        "Peça que os alunos montem uma tabela mês a mês com R$ 1 000 aplicados a 3% ao mês e comparem com 36% ao ano.",
        "A caderneta de poupança é um exemplo de aplicação com juros compostos: o rendimento de cada mês incide sobre o saldo já corrigido.",
        recsp("177"),
        fontes("177")),
    "178": mc(
        "A resistência das vigas de dado comprimento é **diretamente proporcional à largura (b)** e **ao quadrado da altura (d)**, como mostra a figura. A constante de proporcionalidade **k** depende do material.\n\nA pergunta: sendo **S** a resistência, qual expressão representa essa relação?\n\nA) S = k·b·d\nB) S = b·d²\nC) S = k·b·d²\nD) S = k·b/d²\nE) S = k·d²/b",
        "\"Diretamente proporcional\" a uma grandeza significa que ela aparece **multiplicando**, junto com a constante de proporcionalidade.\n\nS é proporcional a **b** e a **d²**, com constante **k**:\nS = k · b · d².\n\nResposta **C**.",
        {"A": "Esquece o quadrado da altura (d²).",
         "B": "Esquece a constante de proporcionalidade k, que depende do material.",
         "D": "Coloca d² dividindo, o que indicaria proporção inversa ao quadrado da altura.",
         "E": "Coloca b dividindo, o que indicaria proporção inversa à largura."},
        "\"Diretamente proporcional\" vira multiplicação. Quem multiplica: k, b e o quê?",
        recs("178"),
        [cl(MAT, NUM, DEP, "Proporcionalidade direta a várias grandezas"),
         cl(MAT, ALG, FUNC, "Expressão algébrica de uma relação")],
        prof("178",
             "traduzir uma relação de proporcionalidade descrita em palavras para uma expressão algébrica.",
             "o texto descreve a relação com todos os elementos.",
             "o aluno precisa lembrar da constante k e do quadrado em d, e não confundir proporção direta com inversa.",
             "A H19 pede identificar representações algébricas que expressem a relação entre grandezas; aqui o passo decisivo é transformar \"diretamente proporcional a b e ao quadrado de d\" em produto com a constante k."),
        "Peça que os alunos calculem quantas vezes a resistência aumenta quando se dobra a largura e quando se dobra a altura da viga.",
        "Por isso, na construção, as vigas costumam ser colocadas com o lado maior na vertical: a altura pesa mais na resistência que a largura.",
        recsp("178"),
        fontes("178")),
    "179": mc(
        "Uma empresa de telefonia fixa oferece dois planos. **Plano K:** R$ 29,90 por 200 minutos mensais e R$ 0,20 por minuto excedente. **Plano Z:** R$ 49,90 por 300 minutos mensais e R$ 0,10 por minuto excedente.\n\nA pergunta: qual gráfico representa o valor pago nos dois planos em função dos minutos usados? As alternativas são cinco gráficos (A a E) com as linhas de K e Z.",
        "Monte cada linha com dois ou três pontos:\n- **K:** fica em 29,90 até **200 min**; depois sobe R$ 0,20 por minuto. Em 300 min: 29,90 + 100 × 0,20 = **49,90**; em 500 min: **89,90**.\n- **Z:** fica em 49,90 até **300 min**; depois sobe R$ 0,10 por minuto. Em 500 min: 49,90 + 200 × 0,10 = **69,90**.\n\nAs linhas se encontram em **300 min, R$ 49,90**, e depois K fica acima de Z, pois sobe mais rápido. É o gráfico **D**.",
        {"A": "Desenha Z sempre acima de K, subindo com a mesma inclinação; as linhas nunca se cruzam, mas K deveria alcançar Z em 300 minutos.",
         "B": "Faz Z começar a subir em 200 minutos, mas Z tem 300 minutos incluídos; as linhas se cruzariam em 400 minutos.",
         "C": "Depois de 300 minutos, desenha Z junto com K, como se o minuto excedente de Z também custasse R$ 0,20.",
         "E": "Faz K começar a subir só em 300 minutos, mas K tem 200 minutos incluídos."},
        "Para cada plano: até quantos minutos o valor fica fixo? Quanto custa cada minuto a mais? Calcule o valor em 300 e em 500 minutos.",
        recs("179"),
        [cl(MAT, ALG, GRAF, "Gráfico de função definida por partes"),
         cl(MAT, NUM, DEP, "Comparação de planos de tarifa")],
        prof("179",
             "construir e reconhecer o gráfico de duas funções definidas por partes (valor fixo e depois crescimento linear).",
             "os valores do eixo vertical estão marcados de 10 em 10 reais, o que facilita conferir os pontos.",
             "o aluno precisa checar onde cada linha começa a subir (200 e 300 minutos) e com que inclinação; cada gráfico errado troca um desses detalhes.",
             "A H15 pede identificar a relação de dependência entre grandezas; aqui o passo decisivo é calcular o valor de cada plano em 300 e 500 minutos e comparar com os gráficos."),
        "Peça que os alunos comparem dois planos reais de celular ou internet e descubram a partir de quanto uso um passa a valer mais a pena que o outro.",
        "Hoje os planos de telefonia costumam combinar franquia de internet e minutos ilimitados; a lógica de valor fixo mais cobrança de excedente continua comum.",
        recsp("179"),
        fontes("179")),
    "180": mc(
        "Uma indústria vende tudo o que produz. O lucro total é **LT(q) = FT(q) − CT(q)**, em que o faturamento é **FT(q) = 5q** e o custo é **CT(q) = 2q + 12**.\n\nA pergunta: qual a quantidade mínima de produtos que a indústria precisa fabricar para **não ter prejuízo**?\n\nA) 0\nB) 1\nC) 3\nD) 4\nE) 5",
        "Lucro: LT(q) = 5q − (2q + 12) = **3q − 12**.\n\n\"Não ter prejuízo\" é ter lucro maior ou igual a zero:\n3q − 12 ≥ 0 → 3q ≥ 12 → **q ≥ 4**.\n\nCom 4 produtos o lucro é zero (sem prejuízo). Resposta **D**.",
        {"A": "Com 0 produtos, o lucro é −12: há prejuízo do custo fixo.",
         "B": "Com 1 produto, o lucro é 3 − 12 = −9: ainda há prejuízo.",
         "C": "Com 3 produtos, o lucro é 9 − 12 = −3: ainda há prejuízo.",
         "E": "Com 5 produtos já há lucro, mas 4 é a quantidade mínima: com 4, o lucro é zero."},
        "Escreva o lucro como 5q menos o custo. Para que valor de q ele deixa de ser negativo?",
        recs("180"),
        [cl(MAT, ALG, EQ, "Inequação do 1.º grau"),
         cl(MAT, ALG, FUNC, "Função lucro")],
        prof("180",
             "montar a função lucro e resolver uma inequação do 1.º grau.",
             "as funções são simples e dá para testar as alternativas.",
             "o aluno precisa interpretar \"não ter prejuízo\" como lucro maior ou igual a zero; quem exige lucro positivo marca 5 (E).",
             "A H21 pede resolver situação-problema cuja modelagem envolva conhecimentos algébricos; aqui o passo decisivo é escrever LT = 3q − 12 e resolver LT ≥ 0."),
        "Peça que os alunos montem uma tabela de faturamento, custo e lucro para q de 0 a 6 e localizem o ponto de equilíbrio.",
        "Na administração, a quantidade em que o lucro é zero se chama ponto de equilíbrio; é uma das primeiras contas de quem abre um negócio.",
        recsp("180"),
        fontes("180")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

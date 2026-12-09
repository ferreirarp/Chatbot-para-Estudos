#!/usr/bin/env python3
"""ENEM 2017, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 141 a 150.

Todas as fichas têm página de resolução publicada. As que ficaram sem link na sessão original
ganharam o link numa rodada posterior de buscas só para links (DES_L, ASS_L, AG_L); as análises
mantêm a conferência por dois caminhos feita antes."""
from base import cl, mc, novo, rec, recp, salvar
from r2017rea_D2_comum import PROVA, inep, registrar

MAT = "Matemática"

D = "https://descomplica.com.br/gabarito-enem/questoes/2017-segunda-aplicacao/segundo-dia/"
# Links da rodada de buscas só de links: páginas cujo título ou resumo identifica a questão
# do ENEM 2017 2ª aplicação/PPL, caderno azul, vistas em resultados de busca.
DES_L = {
    141: D + "uma-empresa-de-entregas-presta-servicos-para-outras-empresas-que-fabricam-e-vendem-produtos/",
    142: D + "duas-amigas-irao-fazer-um-curso-no-exterior-durante-60-dias-e-usarao-mesma-marca-de-xampu/",
    143: D + "no-centro-de-uma-praca-sera-construida-uma-estatua-que-ocupara-um-terreno-quadrado-com-area-de-9/",
    144: D + "uma-industria-tem-um-setor-totalmente-automatizado-sao-quatro-maquinas-iguais-que-trabalham/",
    145: D + "em-alguns-paises-anglo-saxoes-unidade-de-volume-utilizada-para-indicar-o-conteudo-de-alguns/",
    146: D + "uma-aluna-estuda-numa-turma-de-40-alunos-em-um-dia-essa-turma-foi-dividida-em-tres-salas-b-e-c/",
    147: D + "os-computadores-operam-com-dados-em-formato-binario-com-dois-valores-possiveis-apenas-para-cada-d/",
    148: D + "ao-abrir-um-negocio-um-microempresario-descreveu-suas-vendas-em-milhares-de-reais/",
    149: D + "desde-1999-houve-uma-significativa-mudanca-nas-placas-dos-carros-particulares-em-todo-o-brasil/",
    150: D + "figura-traz-o-esboco-da-planta-baixa-de-uma-residencia-algumas-medidas-internas-dos-comodos-estao/",
}
ASS_L = {
    143: "https://plataformaassaad.com.br/questao-143-caderno-azul-do-enem-ppl-2017/",
}
AG_L = {
}
fontes = registrar(DES_L, ASS_L, AG_L)


def sem(caminhos, letra):
    """Frase da análise: há resolução publicada (ver recursos) e a conferência por dois caminhos."""
    return ("**Resolução publicada:** há resolução desta questão (ver recursos); além disso, "
            f"resolvi por dois caminhos ({caminhos}), e ambos levam a {letra}, "
            "igual ao gabarito oficial.\n\n")


F = {
    "141": mc(
        "Plano A: **R$ 500,00 por mês** + R$ 4,00/kg. Plano B: **R$ 200,00 por mês** + R$ 6,00/kg. O fabricante vai contratar por **6 meses** e enviar **650 kg no período todo**. Ele trocou o plano A pelo B.\n\nA pergunta: a decisão foi boa? Por quanto?",
        "**Caminho 1 (custos totais):**\n\n- Plano A: 6 × 500 + 4 × 650 = 3 000 + 2 600 = **R$ 5 600**.\n- Plano B: 6 × 200 + 6 × 650 = 1 200 + 3 900 = **R$ 5 100**.\n\n**Caminho 2 (diferenças):** B economiza 6 × 300 = R$ 1 800 nas taxas fixas e gasta 2 × 650 = R$ 1 300 a mais nos quilos. Saldo: 1 800 − 1 300 = **R$ 500 a favor de B**.\n\nResposta **A**. (Conferido em Python.)",
        {"B": "R$ 1 500,00 de economia não foi reproduzido por nenhum erro comum que eu tenha testado; os dois caminhos dão R$ 500.",
         "C": "R$ 1 000,00 a mais sai de cobrar a taxa fixa uma vez só (500 + 2 600 = 3 100 contra 200 + 3 900 = 4 100), esquecendo que ela é **mensal** (conferido).",
         "D": "R$ 1 300,00 é só o custo extra por quilo (2 × 650); esquece a economia de R$ 1 800 nas taxas fixas (conferido).",
         "E": "R$ 6 000,00 a mais sai de supor 650 kg **por mês** (6 × 650 kg no total): A = 18 600 e B = 24 600 (conferido); o texto diz 650 kg no período."},
        "Calcule o total de cada plano nos 6 meses: taxa fixa × 6 + tarifa × 650.",
        [rec("des141", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Comparação de planos com função afim (taxa fixa + variável)"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Cálculo de custos totais")],
        "**Objetivo:** comparar duas funções afins num contexto de contrato.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** perceber que a taxa fixa é mensal (multiplicar por 6) e que os 650 kg são do período todo; trocar qualquer um desses leva a C ou E (conferidos).\n\n" + sem("custos totais de cada plano e saldo das diferenças fixa e variável", "A") + inep(141),
        "Peça que os alunos encontrem a quantidade de quilos em que os dois planos empatam em 6 meses (900 kg) e façam o gráfico das duas retas.",
        "Planos de celular, internet e frete funcionam com a mesma estrutura de taxa fixa mais variável; comparar o custo total para o uso real é a forma correta de escolher.",
        recp("des141"),
        fontes(141)),
    "142": mc(
        "Duas amigas vão passar **60 dias** fora e dividir o xampu. Uma gasta um frasco em **10 dias**; a outra, em **20 dias**.\n\nA pergunta: qual o número mínimo de frascos que precisam levar?",
        "**Caminho 1 (cada uma separada):** em 60 dias, a primeira gasta 60 ÷ 10 = 6 frascos e a segunda, 60 ÷ 20 = 3 frascos. Total: **9**.\n\n**Caminho 2 (ritmo conjunto):** por dia, juntas gastam 1/10 + 1/20 = 3/20 de frasco. Em 60 dias: 60 × 3/20 = **9 frascos**.\n\nResposta **E**.",
        {"A": "2 = 60 ÷ 30: somou os prazos (10 + 20 dias) como se fosse o tempo de um frasco para as duas (conferido); juntas elas gastam mais rápido, não mais devagar.",
         "B": "4 = 60 ÷ 15: usou a média dos prazos (15 dias) como se fosse o consumo das duas juntas (conferido).",
         "C": "6 é só o consumo da amiga que gasta mais.",
         "D": "8 = 2 × (60 ÷ 15): usou a média de 15 dias para cada uma (conferido); a média de prazos não serve para somar consumos."},
        "Quantos frascos cada uma gastaria sozinha em 60 dias?",
        [rec("des142", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Consumo conjunto: soma de taxas (1/10 + 1/20)"),
         cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Grandezas proporcionais: tempo e quantidade consumida")],
        "**Objetivo:** somar ritmos de consumo.\n\n**O que facilita:** 60 é múltiplo de 10 e de 20.\n\n**O que dificulta:** a tentação de usar a média dos prazos (15 dias), que leva a 4 ou 8 (conferidos).\n\n" + sem("consumo individual somado e taxa conjunta diária", "E") + inep(142),
        "Compare com o problema clássico das torneiras: duas enchendo um tanque juntas. Peça que os alunos formulem um problema do dia a dia com a mesma estrutura.",
        "Embalagens maiores e refis reduzem o lixo plástico; calcular o consumo de uma viagem evita compras desnecessárias.",
        recp("des142"),
        fontes(142)),
    "143": mc(
        "Uma estátua ocupará um terreno **quadrado de 9 m²**. A planta baixa está na escala **1 : 25**.\n\nA pergunta: qual é a área do terreno na planta, em **cm²**?",
        "**Caminho 1 (pelo lado):** lado real = √9 = 3 m = 300 cm. Na planta: 300 ÷ 25 = **12 cm**. Área = 12 × 12 = **144 cm²**.\n\n**Caminho 2 (pela área):** a escala de áreas é o quadrado da escala de comprimentos: 1 : 625. 9 m² = 90 000 cm² → 90 000 ÷ 625 = **144 cm²**.\n\nResposta **A**. (Conferido em Python.)",
        {"B": "225 = 9 × 25: multiplicou a área pela escala, sem converter unidades nem elevar ao quadrado (conferido).",
         "C": "3 600 = 90 000 ÷ 25: aplicou a escala linear (25) diretamente à área; a área se reduz 25² = 625 vezes (conferido).",
         "D": "7 500 = 300 × 25: multiplicou o lado em cm pela escala em vez de dividir (conferido); nem é uma área.",
         "E": "32 400 não foi reproduzido por nenhum erro comum que eu tenha testado; é maior até que a área sem redução dividida pela escala linear."},
        "Ache o lado do quadrado real, converta para cm e reduza 25 vezes; só depois calcule a área.",
        [rec("des143", "correta", "Descomplica"), rec("ass143", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Escala aplicada a área: razão de áreas = quadrado da escala"),
         cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área do quadrado e conversão m² → cm²")],
        "**Objetivo:** aplicar escala linear a uma área.\n\n**O que facilita:** 9 m² dá lado inteiro (3 m).\n\n**O que dificulta:** aplicar a escala direto à área (3 600, C) e converter m² em cm² (fator 10 000), ambos conferidos.\n\n" + sem("redução do lado e razão de áreas 1 : 625", "A") + inep(143),
        "Desenhe em papel quadriculado um quadrado e sua ampliação 2 : 1 e peça que os alunos contem quantos quadradinhos cabem em cada um.",
        "Plantas de imóveis à venda costumam vir em escala 1 : 50 ou 1 : 100; conferir áreas na planta é um cuidado básico na compra.",
        recp("des143", "ass143"),
        fontes(143)),
    "144": mc(
        "Quatro máquinas iguais trabalham juntas jornadas de **6 h** seguidas de **30 min** de manutenção. Precisam produzir **9 000 itens**. Começaram às **8 h** e, em 6 h, fizeram **6 000 itens**. Na manutenção, uma máquina ficou parada. Ao terminar o serviço, as três restantes entram na \"manutenção de esgotamento\".\n\nA pergunta: a que horas essa manutenção começou?",
        "**1. Ritmo:** 6 000 itens ÷ (4 máquinas × 6 h) = **250 itens por máquina por hora**.\n\n**2. Linha do tempo:** 8 h + 6 h = 14 h (fim da jornada); manutenção até **14 h 30 min**.\n\n**3. Falta:** 9 000 − 6 000 = 3 000 itens, com 3 máquinas = 750 itens/h → **4 h** (menos que uma jornada de 6 h, então não há outra pausa).\n\n**4. Fim:** 14 h 30 min + 4 h = **18 h 30 min**.\n\n**Conferência:** 3 máquinas fazem 3/4 do ritmo de 4; para fazer metade do que as 4 fizeram em 6 h, precisam de (6 × 1/2) ÷ (3/4) = 4 h. Resposta **B**.",
        {"A": "16 h 45 min = 14 h 30 min + 2 h 15 min. As 4 máquinas fariam os 3 000 itens em 3 h; quem trata máquinas e tempo como **diretamente** proporcionais faz 3 h × 3/4 = 2 h 15 min (conferido em Python). Com menos máquinas o tempo **aumenta**: 3 h × 4/3 = 4 h.",
         "C": "19 h 50 min não foi reproduzido por nenhum erro comum que eu tenha testado.",
         "D": "21 h 15 min também não foi reproduzido; ficaria quase 3 h depois do término correto.",
         "E": "22 h 30 min = 14 h 30 min + 8 h; 8 h só sairia com metade do ritmo real das máquinas (125 itens/h cada). Não reproduzi um erro comum que leve a isso; os dois caminhos dão 18 h 30 min."},
        "Ache quantos itens uma máquina faz por hora; depois veja quanto tempo 3 máquinas levam para os 3 000 que faltam.",
        [rec("des144", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "relações de dependência entre grandezas", "Grandezas inversamente proporcionais: máquinas × tempo"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Operações com horas e minutos")],
        "**Objetivo:** usar proporcionalidade (direta e inversa) e somar intervalos de tempo.\n\n**O que facilita:** os números dão contas exatas.\n\n**O que dificulta:** lembrar da manutenção de 30 min antes de recomeçar e usar 3 máquinas (não 4) para o restante; quem esquece a pausa chega a 18 h, que não é alternativa.\n\n" + sem("ritmo por máquina por hora e proporção inversa máquinas × tempo", "B") + inep(144),
        "Monte uma linha do tempo do dia das máquinas no quadro e peça que os alunos testem: e se duas máquinas tivessem parado?",
        "Indústrias usam a manutenção preventiva programada para evitar paradas inesperadas; o cálculo de capacidade com máquinas paradas é rotina no planejamento de produção.",
        recp("des144"),
        fontes(144)),
    "145": mc(
        "Uma **onça fluida britânica** vale 28,413 mL; use **28 mL**.\n\nA pergunta: qual é o volume, em **cm³**, de um recipiente de **400 onças fluidas**?",
        "**Caminho 1:** 400 × 28 mL = **11 200 mL**. Como 1 mL = 1 cm³, o volume é **11 200 cm³**.\n\n**Caminho 2 (em litros):** 11 200 mL = 11,2 L; 1 L = 1 dm³ = 1 000 cm³ → 11,2 × 1 000 = **11 200 cm³**.\n\nResposta **A**.",
        {"B": "1 120 é 10 vezes menor que o correto; como 1 mL = 1 cm³, nenhuma conversão certa divide por 10.",
         "C": "112 é 100 vezes menor que o correto; a ordem de grandeza não bate com 400 × 28 mL.",
         "D": "11,2 é o volume em **litros** (dm³), não em cm³.",
         "E": "1,12 é 10 000 vezes menor que o correto; não corresponde a cm³ nem a litros (11,2)."},
        "Quanto vale 1 mL em cm³?",
        [rec("des145", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de unidades de volume: onça fluida, mL e cm³"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Multiplicação com decimais")],
        "**Objetivo:** converter unidades de capacidade e volume.\n\n**O que facilita:** a aproximação para 28 mL e a equivalência 1 mL = 1 cm³.\n\n**O que dificulta:** as alternativas diferem só por potências de 10; um erro de vírgula muda a resposta.\n\n" + sem("conversão direta mL → cm³ e conversão via litro/dm³", "A") + inep(145),
        "Mostre um cubo de 1 cm de aresta e uma seringa de 1 mL; depois um cubo de 10 cm e uma garrafa de 1 L.",
        "Embalagens importadas trazem volumes em onças fluidas (fl oz); a britânica (28,4 mL) é diferente da americana (29,6 mL), o que causa confusão em receitas.",
        recp("des145"),
        fontes(145)),
    "146": mc(
        "Uma turma de 40 alunos foi dividida em três salas: **A (10)**, **B (12)** e **C (18)**. Primeiro sorteia-se uma **sala** e depois um **aluno da sala sorteada**. Uma aluna está na sala C.\n\nA pergunta: qual a probabilidade de ela ser sorteada?",
        "Para ela ser sorteada, duas coisas precisam acontecer, em sequência:\n\n1. sortear a sala C: **1/3**;\n2. sortear ela entre os 18 da sala: **1/18**.\n\nP = 1/3 × 1/18 = **1/54**. Resposta **D**.\n\n**Conferência:** repetindo o sorteio 54 vezes, a sala C sai cerca de 18 vezes, e em cerca de 1 dessas 18 sai a aluna.",
        {"A": "1/3 é só a chance de a sala C ser sorteada.",
         "B": "1/18 é a chance de ela ser sorteada **depois** que a sala C já saiu; falta multiplicar por 1/3.",
         "C": "1/40 seria um sorteio direto entre todos os alunos; aqui o sorteio é em duas etapas e as salas têm tamanhos diferentes.",
         "E": "7/18 = 1/3 + 1/18: somou as probabilidades em vez de multiplicar (conferido)."},
        "São duas etapas que precisam acontecer juntas. O que se faz com as probabilidades: soma ou multiplica?",
        [],  # a página do Descomplica pode marcar outra letra (ver análise): fica só para o professor
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade de eventos sucessivos (princípio multiplicativo)")],
        "**Objetivo:** calcular probabilidade em sorteio de duas etapas.\n\n**O que facilita:** as probabilidades de cada etapa são diretas.\n\n**O que dificulta:** a frase \"sabendo que ela está na sala C\" pode fazer o aluno achar que a sala já foi sorteada (1/18, B).\n\n" + ("**Resolução publicada:** a página do Descomplica (nos recursos do professor) faz a conta 1/3 × 1/18 = 1/54, mas, pelo resumo da busca, o texto indica \"Opção C\"; a página não foi aberta para conferir. Resolvi por dois caminhos (multiplicação das etapas e frequência esperada em 54 sorteios), e ambos levam a D, igual ao gabarito oficial.\n\n") + inep(146),
        "Mostre que, nesse sorteio em duas etapas, um aluno da sala A tem chance 1/30, maior que a da aluna da sala C: o método não é justo. Peça que os alunos proponham um sorteio justo.",
        "Sorteios em etapas aparecem em loterias e programas públicos (como o Minha Casa, Minha Vida); entender as chances de cada etapa ajuda a avaliar se um sorteio é justo.",
        recp("des146"),
        fontes(146)),
    "147": mc(
        "Fabricantes usam 1 GB = 10⁹ bytes; os programas usam 1 GB = 2³⁰ bytes (2¹⁰ = 1 024). Por isso, um disco vendido com 80 GB aparece com cerca de 75 GB.\n\nA pergunta: um disco vendido como **500 GB** aparece no programa com aproximadamente quanto?",
        "**Caminho 1 (conversão exata):** 500 × 10⁹ ÷ 2³⁰ = 500 × 10⁹ ÷ 1 073 741 824 ≈ **466 GB**. O valor mais próximo entre as opções é **468 GB**.\n\n**Caminho 2 (proporção do exemplo):** 80 GB → 75 GB. Então 500 × 75/80 ≈ **468,75 GB**.\n\nResposta **A**. (Conferido em Python.)",
        {"B": "476,8 = 500 ÷ 1,024²: dividiu por 1,024 só duas vezes (de bytes para kB e para MB), esquecendo a terceira (conferido).",
         "C": "488,3 = 500 ÷ 1,024: fez a correção só uma vez (conferido).",
         "D": "500 GB é o valor do fabricante; o programa mostra menos, como o próprio exemplo de 80 → 75 indica.",
         "E": "533,3 = 500 × 80/75: inverteu a proporção do exemplo, aumentando em vez de diminuir (conferido)."},
        "Use o exemplo do texto: se 80 GB vira 75 GB, 500 GB vira quanto?",
        [rec("des147", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Proporção entre GB decimal e GB binário"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Potências de 2 e de 10")],
        "**Objetivo:** converter entre sistemas de prefixos e usar proporção.\n\n**O que facilita:** o próprio texto traz um exemplo (80 → 75) que resolve a questão por regra de três.\n\n**O que dificulta:** quem faz a conversão por potências precisa dividir por 1,024 três vezes; parar antes leva a B ou C (conferidos).\n\n" + sem("conversão exata por 2³⁰ e proporção 75/80 do exemplo", "A") + inep(147),
        "Peça que os alunos comparem a capacidade anunciada de um pendrive com a mostrada pelo computador e expliquem a diferença com os cálculos da questão.",
        "Para acabar com a confusão, criaram-se os prefixos binários (GiB, MiB); sistemas como Linux e macOS já os usam ou adotam a base 10, mas muitos programas ainda misturam os dois.",
        recp("des147"),
        fontes(147)),
    "148": mc(
        "Um microempresário teve vendas que, no **primeiro ano, cresceram de modo linear** e, depois de investir em propaganda, **cresceram de modo exponencial**.\n\nA pergunta: qual gráfico (vendas × tempo, de 0 a 2 anos) descreve melhor essa situação?",
        "Procure um gráfico com duas partes:\n\n- de 0 a 1 ano: **reta** (crescimento linear, taxa constante);\n- de 1 a 2 anos: **curva cada vez mais inclinada para cima** (exponencial).\n\nO gráfico **D** mostra exatamente isso: uma reta suave até 1 ano e, a partir daí, uma curva que sobe cada vez mais rápido. Resposta **D**.",
        {"A": "É uma curva exponencial desde o início; não tem o trecho linear do primeiro ano.",
         "B": "A curva cresce cada vez **mais devagar** (concavidade para baixo): é o oposto de exponencial.",
         "C": "É uma reta nos dois anos: só crescimento linear.",
         "E": "Tem um trecho reto inicial, mas depois cresce **mais devagar** (desacelera), em vez de acelerar."},
        "Qual gráfico é reto até 1 ano e depois \"dispara\" para cima?",
        [rec("des148", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Reconhecimento de crescimento linear e exponencial em gráficos"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função definida por partes")],
        "**Objetivo:** reconhecer o formato dos gráficos linear e exponencial.\n\n**O que facilita:** os cinco gráficos são bem diferentes.\n\n**O que dificulta:** confundir crescimento acelerado (exponencial) com desacelerado (B, E).\n\n" + sem("análise do formato em cada intervalo e eliminação pela concavidade", "D") + inep(148),
        "Monte tabelas com crescimento \"+5 por mês\" e \"×1,2 por mês\" e peça que os alunos façam os gráficos, comparando os formatos.",
        "Crescimentos exponenciais aparecem em juros compostos, epidemias e redes sociais; a pandemia de covid-19 popularizou a ideia de \"curva exponencial\".",
        recp("des148"),
        fontes(148)),
    "149": mc(
        "As placas de carro têm **3 letras** (entre 26) seguidas de **4 algarismos** (0 a 9). **Não** se usam placas com os quatro algarismos iguais a zero.\n\nA pergunta: quantas placas podem ser utilizadas?",
        "**Caminho 1 (por posição):** letras: 26 × 26 × 26 = 26³. Algarismos: 10⁴ combinações, menos a combinação 0000 → **10⁴ − 1**. Pelo princípio multiplicativo: **26³ × (10⁴ − 1)**.\n\n**Caminho 2 (total menos proibidas):** total sem restrição = 26³ × 10⁴. Proibidas: todas as que terminam em 0000, uma para cada trio de letras = 26³. Sobram 26³ × 10⁴ − 26³ = 26³(10⁴ − 1).\n\nResposta **C**.",
        {"A": "Somou letras e algarismos (deveria multiplicar) e usou 9⁴, que proíbe o zero em **qualquer** posição.",
         "B": "9⁴ exclui o zero de todas as posições (placas como ABC-1025 ficariam de fora); só a sequência 0000 é proibida.",
         "D": "Soma em vez de multiplicar: cada trio de letras combina com cada sequência de algarismos.",
         "E": "Subtrai só 1 placa; mas a sequência 0000 aparece com **cada** um dos 26³ trios de letras."},
        "Quantas placas terminam em 0000? Uma só, ou uma para cada combinação de letras?",
        [rec("des149", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Princípio multiplicativo com restrição: placas de veículos")],
        "**Objetivo:** aplicar o princípio multiplicativo com uma restrição.\n\n**O que facilita:** a estrutura letras + algarismos é clássica.\n\n**O que dificulta:** E parece certa (\"tira uma\"), mas a placa proibida se repete para cada trio de letras.\n\n" + sem("contagem por posição e total menos proibidas", "C") + inep(149),
        "Peça que os alunos calculem quantas placas existem no padrão Mercosul (LLLNLNN) e comparem com o padrão antigo.",
        "Desde 2018 o Brasil adota a placa do Mercosul (quatro letras e três números, em ordem mista), que aumentou ainda mais o número de combinações.",
        recp("des149"),
        fontes(149)),
    "150": mc(
        "A planta baixa de uma casa traz medidas **internas**: cozinha 3 m × 4 m, quarto B com 3 m de largura, quarto A com 4,4 m e corredor/banheiro com 2 m de comprimento. Paredes **externas** têm 0,20 m e **internas**, 0,10 m. O IPTU custa **R$ 4,00 por m² de área construída**.\n\nA pergunta: qual é o valor do IPTU?",
        "A área construída inclui as paredes. Medidas externas da casa:\n\n- **Largura:** 0,20 + 3 + 0,10 + 3 + 0,20 = **6,5 m**.\n- **Comprimento** (pela coluna da direita): 0,20 + 4,4 + 0,10 + 2 + 0,10 + 4 + 0,20 = **11 m** (o quarto B tem 4 m, como a cozinha ao lado).\n\nÁrea = 6,5 × 11 = **71,5 m²**. IPTU = 71,5 × 4 = **R$ 286,00**. Resposta **E**.\n\n(Conferido em Python. A coluna da esquerda dá o mesmo total, pois sala + cozinha ocupam a mesma altura.)",
        {"A": "250 ≈ 249,60 = 6 × 10,4 × 4: usou só as medidas internas, sem nenhuma parede (conferido).",
         "B": "R$ 250,80 corresponde a 62,7 m²; não reproduzi essa área com nenhuma combinação coerente de paredes (testei em Python).",
         "C": "R$ 258,64 = 6,1 × 10,6 × 4: incluiu só as paredes **internas** e esqueceu as externas (conferido).",
         "D": "R$ 276,48 = 6,4 × 10,8 × 4: incluiu só as paredes **externas** e esqueceu as internas (conferido)."},
        "Some, numa linha reta de uma parede externa à outra, todos os cômodos e todas as paredes que essa linha atravessa.",
        [rec("des150", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área construída a partir de planta baixa com espessura de paredes"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Operações com decimais")],
        "**Objetivo:** calcular área construída a partir de medidas internas e espessuras de paredes.\n\n**O que facilita:** a casa é um retângulo; basta achar largura e comprimento externos.\n\n**O que dificulta:** contar todas as paredes; esquecer as internas (D) ou as externas (C) gera distratores conferidos.\n\n" + sem("medidas externas pela coluna da direita e pela coluna da esquerda", "E") + inep(150),
        "Dê a planta de um cômodo da escola e peça que os alunos meçam a espessura das paredes e calculem a área útil e a área construída.",
        "Prefeituras usam imagens aéreas e de satélite para atualizar a área construída cadastrada no IPTU; ampliações não declaradas passam a ser cobradas.",
        recp("des150"),
        fontes(150)),
}

salvar(PROVA, F)

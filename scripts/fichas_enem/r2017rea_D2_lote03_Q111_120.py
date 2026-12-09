#!/usr/bin/env python3
"""ENEM 2017, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 111 a 120.

Todas as fichas têm página de resolução publicada. As que ficaram sem link na sessão original
ganharam o link numa rodada posterior de buscas só para links (DES_L, ASS_L, AG_L); as análises
mantêm a conferência por dois caminhos feita antes."""
from base import cl, mc, novo, rec, recp, salvar
from r2017rea_D2_comum import PROVA, inep, registrar

BIO, QUI, FIS = "Biologia", "Química", "Física"

D = "https://descomplica.com.br/gabarito-enem/questoes/2017-segunda-aplicacao/segundo-dia/"
DES = {
    111: D + "os-combustiveis-de-origem-fossil-como-o-petroleo-e-o-gas-natural-geram-um-serio-problema-ambiental/",
    112: D + "especificacoes-de-um-chuveiro-eletrico-sao-potencia-de-4000-w-consumo-maximo-mensal-de-216-kwh/",
    113: D + "o-heredograma-mostra-incidencia-de-uma-anomalia-genetica-em-um-grupo-familiar/",
    114: D + "absorcao-e-o-transporte-de-substancias-toxicas-em-sistemas-vivos-dependem-da-facilidade-com-que/",
    115: D + "atualmente-o-medicamento-de-escolha-para-o-tratamento-da-esquistossomose-causada-por-todas/",
    116: D + "para-estudar-os-cromossomos-e-preciso-observa-los-no-momento-em-que-se-encontram-no-ponto-maximo/",
    117: D + "um-estudante-construiu-um-densimetro-esquematizado-na-figura-utilizando-um-canudinho-e-massa-de/",
    119: D + "pesquisadores-avaliaram-qualidade-da-agua-potavel-distribuida-em-cidades-brasileiras/",
}
ASS = {
    113: "https://plataformaassaad.com.br/?p=22941",
    115: "https://plataformaassaad.com.br/?p=22949",
    116: "https://plataformaassaad.com.br/?p=22953",
}
P = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
AG = {
    113: P + "biologia/genetica-1/17-enem-ppl-2017-o-heredograma-mostra-a-incidencia-de-uma-anomalia-genetica-em-um-grupo-familiar.php",
    115: P + "biologia/programas-de-saude-1/15-enem-2017-ppl-atualmente-o-medicamento-de-escolha-para-o-tratamento-da-esquistossomose-causada-por-todas-as.php",
    116: P + "biologia/citologia-1/17-enem-2017-ppl-para-estudar-os-cromossomos-e-preciso-observa-los-no-momento-em-que-se-encontram-no-ponto-maximo.php",
}
# Links da rodada de buscas só de links: páginas cujo título ou resumo identifica a questão
# do ENEM 2017 2ª aplicação/PPL, caderno azul, vistas em resultados de busca.
DES_L = {
    118: D + "capacidade-de-uma-bateria-com-acumuladores-tal-como-usada-no-sistema-eletrico-de-um-automovel/",
    120: D + "os-polimeros-sao-materiais-amplamente-utilizados-na-sociedade-moderna-alguns-deles-na-fabricacao-de/",
}
ASS_L = {
    118: "https://plataformaassaad.com.br/?p=22961",
    120: "https://plataformaassaad.com.br/?p=22972",
}
AG_L = {
    120: P + "quimica/polimeros/02-enem-ppl-2017-os-polimeros-sao-materiais-amplamente-utilizados-na-sociedade-moderna-alguns-deles-na.php",
}
fontes = registrar(DES | DES_L, ASS | ASS_L, AG | AG_L)

# índice da prova no Descomplica (apareceu nas buscas desta sessão): usado quando não há página da questão

F = {
    "111": mc(
        "O quadro traz cinco combustíveis com suas massas molares: metano CH₄ (16 g/mol), acetileno C₂H₂ (26), etano C₂H₆ (30), propano C₃H₈ (44) e butano C₄H₁₀ (58).\n\nA pergunta: queimando completamente **58 g** de cada um, qual emite **mais CO₂**?",
        "Cada átomo de carbono do combustível vira uma molécula de CO₂. Então basta calcular quantos **mols de carbono** há em 58 g de cada um:\n\n| Combustível | mols em 58 g | mols de CO₂ |\n|---|---|---|\n| Metano | 58/16 = 3,63 | 3,63 |\n| Acetileno | 58/26 = 2,23 | × 2 = **4,46** |\n| Etano | 58/30 = 1,93 | × 2 = 3,87 |\n| Propano | 58/44 = 1,32 | × 3 = 3,95 |\n| Butano | 58/58 = 1 | × 4 = 4,00 |\n\nO **acetileno** gera mais CO₂ (cerca de 196 g). Ele tem a maior proporção de carbono na massa (24 de 26 g/mol). Resposta **E**. (Contas conferidas em Python.)",
        {"A": "Etano: 3,87 mol de CO₂ (conferido), menos que o acetileno.",
         "B": "Butano: 4,00 mol de CO₂ (conferido). É a armadilha: tem mais carbonos **por molécula**, mas a comparação é por **massa igual**, e em 58 g há só 1 mol de butano.",
         "C": "Metano: 3,63 mol de CO₂ (conferido), o **menor** valor; é o que menos emite por grama.",
         "D": "Propano: 3,95 mol de CO₂ (conferido), quase igual ao butano e abaixo do acetileno."},
        "Compare massas iguais: qual combustível tem mais carbono por grama?",
        [rec("des111", "correta", "Descomplica"), rec("efeito_estufa", "dica", "Wikipédia")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "CO₂ emitido por massa igual de diferentes combustíveis"),
         cl(QUI, "Energias Químicas no Cotidiano", "Impactos ambientais de combustíveis fosseis", "Hidrocarbonetos e emissão de CO₂")],
        "**Objetivo:** comparar emissões de CO₂ por estequiometria com massa fixa.\n\n**O que facilita:** não é preciso balancear tudo; basta contar carbonos.\n\n**O que dificulta:** a armadilha é escolher o butano (B), que tem mais carbonos por molécula; com 58 g ele rende 4,00 mol de CO₂, contra 4,46 mol do acetileno (conferido). A diferença é pequena, então a conta precisa ser feita.\n\n" + inep(111),
        "Peça que os alunos calculem o percentual em massa de carbono de cada combustível e mostrem que a ordem do percentual é a mesma da emissão de CO₂.",
        "O gás natural (principalmente metano) é chamado de \"combustível de transição\" porque emite menos CO₂ por energia gerada que o carvão e o petróleo, embora vazamentos de metano anulem parte dessa vantagem.",
        recp("des111", "efeito_estufa"),
        fontes(111)),
    "112": mc(
        "Um chuveiro de **4 000 W** gastou em um mês **21,6 kWh**, sempre com vazão de **3 L/min**. Dados: c da água = 4 200 J/(kg·°C); densidade = 1 kg/L.\n\nA pergunta: de quanto foi, aproximadamente, a variação de temperatura da água?",
        "**Caminho 1 (por minuto):** em 1 minuto o chuveiro fornece 4 000 W × 60 s = 240 000 J a 3 kg de água:\n\nΔT = 240 000 ÷ (3 × 4 200) ≈ **19 °C**.\n\n**Caminho 2 (no mês):** tempo de uso = 21,6 kWh ÷ 4 kW = 5,4 h = 324 min → água = 324 × 3 = 972 kg. Energia = 21,6 × 3,6 × 10⁶ = 7,776 × 10⁷ J.\n\nΔT = 7,776 × 10⁷ ÷ (972 × 4 200) ≈ **19 °C**.\n\nResposta **B**. (Conferido em Python: 19,05 °C.)",
        {"A": "16 °C não foi reproduzido por nenhum erro comum de conversão (testei em Python as combinações dos dados); fica abaixo dos 19 °C a que chegam as duas contas corretas.",
         "C": "37 °C parece a temperatura do banho (próxima à do corpo), não a **variação**; nenhuma conta com os dados leva a esse valor.",
         "D": "57 °C = 240 000 ÷ 4 200: usou a energia de 1 minuto como se aquecesse só 1 kg de água, esquecendo os 3 kg (conta conferida).",
         "E": "60 °C não foi reproduzido por nenhum erro comum; é três vezes maior que o resultado correto e daria água a cerca de 80 °C, perigosa para o banho."},
        "Escolha um intervalo de tempo (1 minuto, por exemplo) e iguale a energia do chuveiro ao calor recebido pela água desse minuto.",
        [rec("des112", "correta", "Descomplica")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Capacidade calorífica e calor específico", "Aquecimento da água no chuveiro: P·Δt = m·c·ΔT"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Conversão de kWh em joule e tempo de uso")],
        "**Objetivo:** relacionar potência elétrica, vazão e aquecimento.\n\n**O que facilita:** resolver \"por minuto\" dispensa o consumo mensal (ele é redundante).\n\n**O que dificulta:** muitas conversões (kWh→J, h→min, L→kg). A armadilha conferida é esquecer a massa de 3 kg e chegar a 57 °C (D). Resolvi pelos dois caminhos acima, e ambos dão 19 °C.\n\n" + inep(112),
        "Meça a vazão do chuveiro da escola (ou de casa) com um balde e um cronômetro e calcule quanto ele aquece a água com a potência da etiqueta.",
        "O chuveiro elétrico responde por boa parte do consumo residencial no Brasil e pesa no pico de demanda do fim da tarde; aquecedores solares de água reduzem esse consumo.",
        recp("des112"),
        fontes(112)),
    "113": mc(
        "O heredograma mostra: casal 1 (normal) × 2 (afetada) com filhos 5, 6 e 7 normais; casal 3 (afetado) × 4 (normal) com filhos 8 e 9 normais. O casal **7 × 8** (ambos normais) tem os filhos **10** (normal), **11** (afetada), 12 e 13 (normais).\n\nA pergunta: qual a probabilidade de o indivíduo **10** ser portador do alelo da anomalia?",
        "**1. Tipo de herança:** 7 e 8 são normais e têm uma filha afetada (11). Então o alelo é **recessivo**. E é **autossômico**: se fosse ligado ao X, a filha afetada exigiria pai afetado, e o pai (7) é normal.\n\n**2. Genótipos dos pais:** 7 e 8 são **Aa** (confirmado também porque 7 tem mãe afetada e 8 tem pai afetado).\n\n**3. Filho 10:** Aa × Aa dá AA : Aa : Aa : aa. Como 10 é **normal**, o aa está descartado. Sobram 3 possibilidades, 2 delas portadoras: **2/3 ≈ 67%**.\n\nResposta **D**.",
        {"A": "0% supõe que quem é normal não carrega o alelo; mas um heterozigoto (Aa) é normal e portador.",
         "B": "25% é a chance de um filho de Aa × Aa ser **afetado** (aa), não portador.",
         "C": "50% é a chance de Aa entre **todos** os filhos possíveis; esquece que já se sabe que 10 é normal, o que elimina o aa.",
         "E": "75% é a chance de um filho ser **normal** (AA ou Aa), não de ser portador."},
        "Você já sabe que o 10 não tem a anomalia. Entre os genótipos possíveis de um filho normal, quantos carregam o alelo?",
        [rec("des113", "correta", "Descomplica"), rec("ass113", "analise", "Plataforma Assaad"), rec("ag113", "dica", "Projeto Agatha")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Heredograma de herança autossômica recessiva: probabilidade condicional 2/3"),
         cl("Matemática", "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade condicional em genética")],
        "**Objetivo:** identificar herança autossômica recessiva e calcular probabilidade condicional.\n\n**O que facilita:** o padrão \"pais normais, filha afetada\" é clássico.\n\n**O que dificulta:** esquecer que o indivíduo 10 é sabidamente normal leva a 50% (C); é o erro mais comum nesse tipo de questão.\n\n" + inep(113),
        "Faça o quadro de Punnett Aa × Aa no quadro, risque a casa aa e peça que os alunos contem as casas restantes; repita a pergunta para o indivíduo 12.",
        "O aconselhamento genético usa exatamente esse cálculo para casais com histórico familiar de doenças recessivas, como a fibrose cística e a anemia falciforme, triadas no teste do pezinho.",
        recp("des113", "ass113", "ag113", "teste_pezinho"),
        fontes(113)),
    "114": mc(
        "Para prever se uma substância atravessa membranas, usa-se o **coeficiente de partição octan-1-ol:água**: K = C(octanol) / C(água). Foram testados benzeno, butano, éter dietílico, fluorobutano e metanol.\n\nA pergunta: qual poluente teve K **tendendo a zero**?",
        "K tende a zero quando a concentração no octanol é quase nula: a substância fica quase toda na **água**. Isso acontece com a substância mais **polar**, capaz de fazer **ligações de hidrogênio** com a água.\n\nO **metanol** (CH₃OH) é pequeno e tem o grupo –OH: mistura-se com a água em qualquer proporção. As outras substâncias são apolares ou pouco polares e preferem o octanol. Resposta **D**.",
        {"A": "O éter dietílico tem um oxigênio, mas cadeias carbônicas maiores e nenhum –OH; é pouco solúvel em água e se distribui bem no octanol.",
         "B": "O fluorobutano tem uma ligação C–F polar, mas a cadeia de quatro carbonos domina: é pouco solúvel em água.",
         "C": "O benzeno é um hidrocarboneto **apolar**: concentra-se no octanol (K alto).",
         "E": "O butano é um hidrocarboneto **apolar**: praticamente insolúvel em água (K alto)."},
        "K → 0 quer dizer que a substância \"gosta\" mais de qual fase? Qual das cinco faz ligações de hidrogênio com a água?",
        [rec("des114", "correta", "Descomplica")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Polaridade e partição octanol/água"),
         cl(QUI, "Água", "Solubilidade", "Solubilidade de compostos orgânicos em água")],
        "**Objetivo:** relacionar polaridade e forças intermoleculares à distribuição entre fases.\n\n**O que facilita:** o metanol é o único álcool da lista.\n\n**O que dificulta:** interpretar a fração: K → 0 significa C(octanol) muito pequeno, isto é, preferência pela água. Quem inverte a fração escolhe um hidrocarboneto.\n\n" + inep(114),
        "Misture óleo e água num tubo e adicione um pouco de álcool e, em outro tubo, um pouco de gasolina ou removedor: observe em qual fase cada um fica.",
        "O coeficiente de partição (log Kow) é usado por agências ambientais para prever a bioacumulação: substâncias com K alto tendem a se acumular na gordura dos animais.",
        recp("des114", "bioacumulacao"),
        fontes(114)),
    "115": mc(
        "O **praziquantel** é o remédio usado contra a esquistossomose. O uso em larga escala e repetido em áreas endêmicas tem **selecionado linhagens resistentes** do verme *Schistosoma*.\n\nA pergunta: qual é o mecanismo dessa seleção?",
        "É **seleção natural**. Numa população de vermes já existe variação: alguns, por mutações ao acaso, são menos afetados pelo remédio. O medicamento **não cria** a resistência; ele mata os sensíveis.\n\nOs resistentes **sobrevivem e se reproduzem mais**, deixando descendentes que herdam essa característica. Com tratamentos repetidos, a proporção de resistentes cresce. Resposta **D**.",
        {"A": "Ideia lamarckista: a resistência não é \"adquirida\" pelo contato com o remédio; ela já existia por variação genética.",
         "B": "O verme não passa o medicamento aos filhos; o que passa são os **genes** que conferem resistência.",
         "C": "Não há transmissão de resistência por contato entre vermes (como se fosse contágio); ela é herdada pelos descendentes.",
         "E": "Os vermes resistentes não eliminam os sensíveis; quem os elimina é o **medicamento**. \"Os mais fortes\" é uma visão equivocada da seleção."},
        "O remédio cria a resistência ou só \"escolhe\" quem já era resistente?",
        [rec("des115", "correta", "Descomplica"), rec("ass115", "analise", "Plataforma Assaad"), rec("ag115", "dica", "Projeto Agatha"),
         rec("selecao_natural", "dica", "Wikipédia")],
        [cl(BIO, "Origem e evolução da vida", "Teoria sintética da evolução", "Seleção de vermes resistentes ao praziquantel"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Esquistossomose e tratamento em massa")],
        "**Objetivo:** explicar resistência a medicamentos pela seleção natural.\n\n**O que facilita:** é um tema clássico (igual à resistência de bactérias a antibióticos).\n\n**O que dificulta:** A e B usam o raciocínio lamarckista de \"adquirir\" resistência, muito intuitivo para os alunos.\n\n" + inep(115),
        "Simule a seleção com feijões de duas cores misturados (sensíveis e resistentes): a cada \"dose\", retire 90% dos sensíveis e duplique os que sobraram; registre a proporção em cada geração.",
        "Pesquisadores acompanham com preocupação a perda de eficácia do praziquantel, único remédio amplamente usado contra a esquistossomose; há esforços para desenvolver vacinas e novos fármacos.",
        recp("des115", "ass115", "ag115", "selecao_natural", "esquistossomose"),
        fontes(115)),
    "116": mc(
        "A foto de microscópio mostra células da raiz de cebola em diferentes etapas do ciclo celular, numeradas de 1 a 5. Para estudar os cromossomos, eles precisam estar no **ponto máximo de condensação**.\n\nA pergunta: qual número mostra a melhor etapa para esse estudo?",
        "Pela imagem:\n\n- **1:** núcleo homogêneo, sem cromossomos visíveis (intérfase);\n- **2:** núcleo granulado, cromatina começando a condensar (prófase);\n- **3:** cromossomos bem definidos, grossos e escuros, reunidos no centro da célula (**metáfase**);\n- **4:** cromossomos sendo puxados para os polos (anáfase);\n- **5:** dois blocos escuros nos extremos (telófase).\n\nA condensação máxima ocorre na **metáfase**, por isso ela é usada para montar cariótipos. Resposta **C** (número 3).",
        {"A": "Na intérfase (1) a cromatina está descondensada: os cromossomos não são visíveis individualmente.",
         "B": "Na prófase (2) a condensação apenas começou; os cromossomos ainda estão finos e emaranhados.",
         "D": "Na anáfase (4) as cromátides estão se separando e se sobrepõem; a condensação já foi máxima na etapa anterior.",
         "E": "Na telófase (5) os cromossomos estão amontoados nos polos e começam a descondensar."},
        "Em qual fase os cromossomos ficam mais grossos e alinhados no meio da célula?",
        [rec("des116", "correta", "Descomplica"), rec("ass116", "analise", "Plataforma Assaad"), rec("ag116", "dica", "Projeto Agatha")],
        [cl(BIO, "Moléculas, células e tecidos", "Divisão celular", "Mitose em raiz de cebola: metáfase e condensação máxima"),
         cl(BIO, "Moléculas, células e tecidos", "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Cromatina e cromossomos")],
        "**Objetivo:** reconhecer as fases da mitose numa fotomicrografia.\n\n**O que facilita:** o texto diz qual é o critério (condensação máxima).\n\n**O que dificulta:** distinguir a metáfase da anáfase na foto; em 4 os cromossomos já estão divergindo.\n\n" + inep(116),
        "Prepare lâminas de ponta de raiz de cebola (esmagamento com orceína acética) e peça que os alunos contem células em cada fase para estimar a duração relativa de cada etapa.",
        "O cariótipo, feito com células em metáfase, ainda é usado no diagnóstico pré-natal de alterações como a síndrome de Down, ao lado de testes de DNA no sangue materno.",
        recp("des116", "ass116", "ag116", "down"),
        fontes(116)),
    "117": mc(
        "Um densímetro de canudinho e massa de modelar foi calibrado: na **água** ele flutua com a superfície na **marca A** (mais baixa) e no **etanol**, na **marca B** (mais alta).\n\nA pergunta: entre vinagre, leite integral, gasolina, soro fisiológico e álcool comercial (92,8 °GL), qual amostra fica **entre A e B**?",
        "Quanto **menos denso** o líquido, mais o densímetro afunda (a marca de flutuação sobe no canudo). Água (1,0 g/cm³) → marca A; etanol (cerca de 0,79 g/cm³) → marca B.\n\nFicar entre A e B exige densidade **entre a do etanol e a da água**. O **álcool comercial 92,8 °GL** é uma mistura de etanol com um pouco de água: sua densidade fica nessa faixa (por volta de 0,81 g/cm³). Resposta **E**.",
        {"A": "O vinagre é uma solução aquosa de ácido acético, um pouco **mais densa** que a água: a marca fica abaixo de A.",
         "B": "A gasolina pura é **menos densa** que o etanol (cerca de 0,75 g/cm³): o densímetro afundaria além da marca B.",
         "C": "O leite integral é um pouco **mais denso** que a água (cerca de 1,03 g/cm³): marca abaixo de A.",
         "D": "O soro fisiológico (água com 0,9% de NaCl) é ligeiramente **mais denso** que a água: marca abaixo de A."},
        "Qual amostra é uma mistura de água com etanol?",
        [rec("des117", "correta", "Descomplica")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Empuxo", "Densímetro: flutuação e densidade do líquido"),
         cl(QUI, "Materiais, suas propriedades e usos", "Propriedades de materiais", "Densidade de misturas e controle de qualidade de combustíveis")],
        "**Objetivo:** relacionar a profundidade de flutuação à densidade e ordenar líquidos do cotidiano.\n\n**O que facilita:** o álcool comercial é obviamente uma mistura de água e etanol.\n\n**O que dificulta:** é preciso saber que a gasolina é menos densa que o etanol; quem acha que ela fica \"entre\" marca B.\n\n" + inep(117),
        "Construa o densímetro com a turma e teste água pura, água com sal e água com álcool; peça que expliquem por que a marca sobe ou desce.",
        "Postos de combustível são obrigados a ter densímetro na bomba de etanol: a densidade fora da faixa indica adulteração com água.",
        recp("des117"),
        fontes(117)),
    "118": mc(
        "Uma bateria de **12 V e 100 Ah** fornece 12 J por coulomb. Um gerador de **600 W** (resistência interna desprezível) é ligado a ela.\n\nA pergunta: quanto tempo leva para recarregá-la completamente?",
        "**Caminho 1 (energia):** energia armazenada = 12 V × 100 Ah = **1 200 Wh**. Tempo = 1 200 Wh ÷ 600 W = **2 h**.\n\n**Caminho 2 (corrente):** o gerador entrega I = P/U = 600 ÷ 12 = **50 A**. Para repor 100 Ah: 100 Ah ÷ 50 A = **2 h**.\n\nResposta **B**. (Conferido em Python também em joules: 12 × 100 × 3 600 = 4,32 × 10⁶ J; ÷ 600 W = 7 200 s = 2 h.)",
        {"A": "0,5 h = 600 ÷ 1 200: inverteu a divisão (potência ÷ energia), conta conferida.",
         "C": "12 h = 1 200 ÷ 100: dividiu a energia pela capacidade em Ah, o que não dá tempo (conta conferida); 12 é só a tensão.",
         "D": "50 h = 600 ÷ 12: calculou a corrente (50 A) e a tomou como se fosse o tempo (conferido).",
         "E": "100 h é o tempo para repor 100 Ah com corrente de apenas 1 A; ignora a potência do gerador."},
        "Ah × V dá energia em Wh. Quanto tempo uma potência de 600 W leva para fornecer essa energia?",
        [rec("des118", "correta", "Descomplica"), rec("ass118", "correta", "Plataforma Assaad")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Capacidade de bateria (Ah) e tempo de recarga"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Carga elétrica e corrente elétrica", "Ampère-hora como unidade de carga")],
        "**Objetivo:** usar a capacidade em Ah e a potência para calcular tempo de recarga.\n\n**O que facilita:** os números são redondos (1 200 ÷ 600).\n\n**O que dificulta:** misturar Ah, V e W; cada alternativa errada vem de uma divisão trocada (conferidas em Python).\n\n**Resolução publicada:** há resolução desta questão (ver recursos); além disso, resolvi por dois caminhos diferentes (energia em Wh e corrente em A), e os dois dão 2 h, igual ao gabarito oficial.\n\n" + inep(118),
        "Leve uma bateria de carro (ou a etiqueta de uma) e um carregador; peça que os alunos calculem o tempo de recarga com a corrente do carregador e comparem com o manual.",
        "Carros elétricos têm baterias medidas em kWh (de 40 a 100 kWh); o mesmo raciocínio (energia ÷ potência do carregador) explica por que carregadores rápidos de 150 kW reduzem a recarga para menos de uma hora.",
        recp("des118", "ass118"),
        fontes(118)),
    "119": mc(
        "Em águas potáveis de cidades brasileiras foram encontradas cafeína, atrazina, triclosan, benzo[a]pireno e dipirona sódica. A presença pode ser testada por uma **reação ácido-base com hidróxido de sódio (NaOH)**.\n\nA pergunta: qual dessas substâncias dará resultado positivo nessa análise?",
        "O NaOH é uma base: só reage (neutralização) com uma substância que tenha **caráter ácido**. Olhando as estruturas, o **triclosan** tem uma hidroxila ligada diretamente ao anel aromático: é um **fenol**. Fenóis são ácidos fracos e reagem com NaOH, formando o sal (fenóxido) e água.\n\nResposta **C**.",
        {"A": "A cafeína tem amidas e nitrogênios com caráter básico, sem H ácido para reagir com NaOH.",
         "B": "A atrazina tem grupos amina (N–H) e anel com nitrogênios: caráter básico, não ácido.",
         "D": "O benzo[a]pireno é um hidrocarboneto aromático: não tem grupo ácido.",
         "E": "A dipirona sódica **já é um sal de sódio** (o grupo sulfonato está como –SO₃⁻ Na⁺): não tem mais H ácido para neutralizar."},
        "Procure nas estruturas um –OH ligado diretamente a um anel benzênico.",
        [rec("des119", "correta", "Descomplica")],
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Fenol: caráter ácido e reação com NaOH"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição e tratamento de água", "Contaminantes emergentes na água potável")],
        "**Objetivo:** identificar a função orgânica com caráter ácido numa lista de estruturas.\n\n**O que facilita:** o fenol do triclosan é o único grupo ácido livre.\n\n**O que dificulta:** a dipirona tem enxofre e oxigênios (lembra ácido sulfônico), mas já está na forma de sal de sódio.\n\n" + inep(119),
        "Compare em laboratório a dissolução de fenol (ou de um comprimido de paracetamol) em água e em solução de NaOH, discutindo a formação do sal.",
        "Triclosan, cafeína e fármacos são chamados de contaminantes emergentes: aparecem na água em quantidades mínimas e ainda não têm limite na legislação de potabilidade; o triclosan foi restringido em sabonetes nos EUA em 2016.",
        recp("des119"),
        fontes(119)),
    "120": mc(
        "A figura mostra monômeros de polímeros de adição: acrilamida (CH₂=CH–CONH₂), cloreto de vinila (CH₂=CHCl), estireno, etileno e propileno.\n\nA pergunta: qual dos homopolímeros formados é **solúvel em água**?",
        "**Caminho 1 (polaridade):** para se dissolver em água, o polímero precisa de grupos polares que façam **ligações de hidrogênio** com ela. Só a acrilamida tem um grupo assim: a **amida** (–CONH₂), com N–H e C=O. Os outros monômeros são hidrocarbonetos (etileno, propileno, estireno) ou têm apenas um C–Cl pouco polar.\n\n**Caminho 2 (cotidiano):** polietileno, polipropileno e poliestireno são usados em embalagens e potes justamente por **não** se dissolverem em água; o PVC é usado em canos de água. Sobra a **poliacrilamida**, usada como floculante no tratamento de água e em géis.\n\nResposta **D**.",
        {"A": "Polietileno é uma longa cadeia de CH₂, totalmente apolar: insolúvel (sacolas, garrafas).",
         "B": "Poliestireno tem anéis benzênicos apolares: insolúvel (isopor, copos descartáveis).",
         "C": "Polipropileno também é hidrocarboneto apolar: insolúvel (potes, tampas).",
         "E": "O PVC tem cloro, mas a cadeia é pouco polar e não faz ligações de hidrogênio: é usado em tubulações de água justamente por ser insolúvel."},
        "Qual monômero tem um grupo capaz de fazer ligações de hidrogênio com a água?",
        [rec("des120", "correta", "Descomplica"), rec("ass120", "correta", "Plataforma Assaad"), rec("ag120", "correta", "Projeto Agatha"), rec("polimero", "dica", "Wikipédia")],
        [cl(QUI, "Compostos de Carbono", "Noções básicas sobre polímeros", "Polímeros de adição e solubilidade em água"),
         cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Ligações de hidrogênio e grupo amida")],
        "**Objetivo:** prever solubilidade de polímeros pela estrutura do monômero.\n\n**O que facilita:** quatro dos cinco polímeros são plásticos do dia a dia que não se dissolvem em água.\n\n**O que dificulta:** o PVC tem átomo eletronegativo (Cl) e pode parecer polar o bastante. Obs.: a figura chama o cloreto de vinila de \"cloropropeno\"; o nome sistemático correto é cloroeteno, o que não altera a resposta.\n\n**Resolução publicada:** há resolução desta questão (ver recursos); além disso, resolvi por dois caminhos (polaridade do monômero e uso cotidiano dos polímeros), e ambos levam à poliacrilamida, igual ao gabarito oficial.\n\n" + inep(120),
        "Mostre o gel de uma fralda descartável (poliacrilato, parente da poliacrilamida) absorvendo água e compare com um pedaço de sacola plástica.",
        "A poliacrilamida é usada no tratamento de água e esgoto como floculante; a preocupação ambiental é com resíduos do monômero acrilamida, considerado provavelmente cancerígeno.",
        recp("des120", "ass120", "ag120", "polimero"),
        fontes(120)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2015, 2ª aplicação, 1º dia (caderno 9): fichas das questões 61 a 70 (Ciências da Natureza)."""
from base import cl, mc, salvar
from r2015rea_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 19/12/2026).
registrar(61, "os-calcarios-sao-materiais-compostos-por-carbonato-de-calcio-que-podem-atuar-como-sorventes/", AS + "25989",
          AG + "quimica/reacoes-inorganicas/09-enem-ppl-2015-os-calcarios-sao-materiais-compostos-por-carbonato-de-calcio-que-podem-atuar.php")
registrar(62, "uma-enzima-foi-retirada-de-um-dos-orgaos-sistema-digestorio-de-um-cachorro-e-apos-ser-purificada/", AS + "25996")
registrar(63, "observacoes-astronomicas-indicam-que-no-centro-de-nossa-galaxia-via-lactea-provavelmente-exista/", AS + "26002",
          AG + "fisica/gravitacao/05-enem-2015-ppl-observacoes-astronomicas-indicam-que-no-centro-de-nossa-galaxia-a-via-lactea-provavelmente.php")
registrar(64, "superbacterias-respondem-por-um-numero-crescente-de-infeccoes-e-mortes-em-todo-o-mundo/")
registrar(65, "em-altos-fornos-siderurgicos-temperaturas-acima-de-600-c-sao-mensuradas-por-meio-de-pirometros/", AS + "26012",
          AG + "fisica/ondulatoria-2/03-enem-2015-ppl-em-altos-fornos-siderurgicos-as-temperaturas-acima-de-600-c-sao-mensuradas.php")
registrar(66, "fenilcetonuria-e-uma-doenca-hereditaria-autossomica-recessiva-associada-mutacao-gene-pah/", AS + "26015")
registrar(67, "num-sistema-de-freio-convencional-rodas-carro-travam-e-os-pneus-derrapam-no-solo/", AS + "26018",
          AG + "fisica/dinamica/13-enem-2015-ppl-num-sistema-de-freio-convencional-as-rodas-do-carro-travam-e-os-pneus-derrapam-no-solo-caso-a-forca.php")
registrar(68, "cinco-industrias-de-ramos-diferentes-foram-instaladas-ao-longo-curso-de-um-rio-o-descarte/", AS + "26021",
          AG + "quimica/ph/02-enem-ppl-2015-cinco-industrias-de-ramos-diferentes-foram-instaladas-ao-longo-do-curso-de-um-rio-o-descarte.php")
registrar(69, "o-poliacido-latico-ou-pla-e-um-material-de-interesse-tecnologico-por-ser-um-polimero-biodegradavel/", AS + "26025")
registrar(70, "o-aluminio-e-um-metal-bastante-versatil-pois-partir-dele-podem-se-confeccionar-materiais/", AS + "26029",
          AG + "quimica/eletroquimica/05-enem-ppl-2015-o-aluminio-e-um-metal-bastante-versatil-pois-a-partir-dele-podem-se-confeccionar-materiais.php")

REPQ = "Representação das transformações químicas"
TQ = "Transformações Químicas"
REL = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
AGUA = "Água"
EQ = "Transformação Química e Equilíbrio"
CARB = "Compostos de Carbono"
TQE = "Transformações Químicas e Energia"
IDS = "Identidade dos seres vivos"
MCT = "Moléculas, células e tecidos"
ORI = "Origem e evolução da vida"
HER = "Hereditariedade e diversidade da vida"
QV = "Qualidade de vida das populações humanas"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
UNI = "A Mecânica e o funcionamento do Universo"
OND = "Oscilações, ondas, óptica e radiação"
TERM = "O calor e os fenômenos térmicos"

F = {
    "61": mc(
        "Calcários (carbonato de cálcio) podem retirar SO₂, um poluente, dos gases de chaminés. As etapas são: CaCO₃ → (calor) CaO + CO₂; e CaO + SO₂ + ½ O₂ → sal de cálcio.\n\nA pergunta: qual é a fórmula desse sal de cálcio?",
        "Some os átomos do lado esquerdo da segunda equação: Ca: 1; S: 1; O: 1 (do CaO) + 2 (do SO₂) + 1 (do ½ O₂) = 4. O produto tem, portanto, 1 Ca, 1 S e 4 O: **CaSO₄** (sulfato de cálcio). Resposta **B**.",
        {"A": "CaSO₃ (sulfito de cálcio) seria o produto sem o ½ O₂; a equação tem esse oxigênio extra, então sobra um O.",
         "C": "CaS₂O₈ tem dois átomos de enxofre, mas só entra um SO₂ na equação.",
         "D": "CaSO₂ tem só 2 oxigênios; os reagentes somam 4.",
         "E": "CaS₂O₇ também tem dois enxofres, incompatível com a equação."},
        "Conte os átomos de cada elemento do lado dos reagentes na segunda equação. O sal precisa ter exatamente os mesmos átomos.",
        recs(61),
        [cl(QUI, REPQ, "Balanceamento de equações químicas", "Conservação dos átomos na dessulfurização com calcário"),
         cl(QUI, REL, "Poluição atmosférica", "Remoção de SO₂ com CaO: formação de CaSO₄")],
        prof(61,
             "deduzir a fórmula de um produto pela conservação dos átomos numa equação.",
             "basta contar os átomos dos reagentes.",
             "A atrai quem conhece a reação CaO + SO₂ → CaSO₃ e esquece o ½ O₂ da equação."),
        "Peça que os alunos montem os reagentes com bolinhas de massinha (Ca, S, O) e vejam que fórmula sai. Depois discuta a origem do SO₂ e a chuva ácida.",
        "Usinas termelétricas a carvão e algumas indústrias usam calcário para \"lavar\" os gases e reduzir a emissão de SO₂; o gesso (CaSO₄) formado pode ser aproveitado na construção civil.",
        recsp(61),
        fontes(61)),
    "62": mc(
        "Uma enzima purificada de um órgão do sistema digestório de um cachorro foi colocada em três tubos: 1) carne; 2) macarrão; 3) banha. Todos receberam HCl (pH ≈ 2) e ficaram a 37 °C por duas horas. Só houve digestão no tubo 1.\n\nA pergunta: de que órgão a enzima foi retirada?",
        "A enzima digeriu só a **carne** (proteína), não o macarrão (amido) nem a banha (gordura), e funcionou em pH ácido, por volta de 2. Essas são as características da **pepsina**, produzida no **estômago**, onde o suco gástrico tem ácido clorídrico. Resposta **C**.",
        {"A": "O fígado produz a bile, que não é enzima e não digere proteínas.",
         "B": "As enzimas do pâncreas atuam no intestino, em meio levemente básico; e digerem também amido e gorduras.",
         "D": "A vesícula biliar só armazena a bile; não produz enzimas.",
         "E": "As enzimas que atuam no intestino delgado trabalham em pH próximo do neutro ou levemente básico, não em pH 2."},
        "Duas pistas: a enzima só digeriu proteína e funcionou em ácido forte. Qual órgão da digestão é muito ácido?",
        recs(62),
        [cl(BIO, IDS, "Embriologia, anatomia e fisiologia humana", "Digestão de proteínas no estômago: pepsina e pH ácido"),
         cl(BIO, MCT, "Aspectos bioquímicos das estruturas celulares", "Especificidade de enzimas e pH ótimo")],
        prof(62,
             "identificar a pepsina gástrica pela especificidade de substrato e pelo pH ótimo.",
             "a digestão só da carne e o pH 2 apontam para o estômago.",
             "B atrai porque o pâncreas é o grande produtor de enzimas; o aluno precisa usar o pH para descartá-lo."),
        "Faça o experimento com pedaços de clara de ovo cozida, suco de abacaxi (que tem uma protease) e vinagre, comparando com e sem ácido.",
        "O uso prolongado de remédios que reduzem a acidez do estômago, como o omeprazol, é discutido por médicos porque o ácido gástrico participa da digestão das proteínas.",
        recsp(62),
        fontes(62)),
    "63": mc(
        "No centro da Via Láctea deve haver um buraco negro com massa de milhares de massas solares. Para estimá-la, observa-se um objeto em órbita circular uniforme ao redor dele, medindo o período T e o raio R da órbita. A força resultante (centrípeta) é igual à força gravitacional do buraco negro sobre o objeto.\n\nA pergunta: qual é a massa do buraco negro em função de T, R e G?",
        "Iguale as duas forças: m·v²/R = G·M·m/R². A velocidade de uma órbita circular é v = 2πR/T, então v² = 4π²R²/T². Substituindo: m·4π²R/T² = G·M·m/R². Cortando m e isolando M: **M = 4π²R³/(G·T²)**. Resposta **D**.",
        {"A": "4π²R²/(GT²) sai de escrever a força gravitacional como GMm/R (com R em vez de R²). A unidade também denuncia o erro: o resultado sai em kg/m, não em kg.",
         "B": "π²R³/(2GT²) sai de dois erros juntos: usar v = πR/T (meia volta por período) e a força centrípeta mv²/(2R) (com o diâmetro).",
         "C": "2π²R³/(GT²) sai de usar a força centrípeta com o diâmetro, mv²/(2R), em vez de mv²/R.",
         "E": "π²R⁵/(GT²) não sai de nenhum erro simples conferido aqui, e a unidade mostra que está errado: R⁵/(GT²) dá kg·m², não kg."},
        "Escreva as duas forças, iguale e troque v por 2πR/T. Confira: a unidade do resultado precisa ser de massa.",
        recs(63),
        [cl(FIS, UNI, "Lei da Gravitação Universal", "Massa de um buraco negro a partir da órbita de um corpo"),
         cl(FIS, MOV, "Noção de força centrípeta e sua quantificação", "Força gravitacional como resultante centrípeta")],
        prof(63,
             "deduzir a massa do corpo central igualando a força centrípeta à gravitacional.",
             "o enunciado já diz que as duas forças são iguais.",
             "a álgebra tem várias passagens; erros comuns (força gravitacional com R, força centrípeta com o diâmetro) geram A, B e C. A análise das unidades elimina A e E."),
        "Peça que a turma use a mesma fórmula com os dados da órbita da Terra (R ≈ 1,5×10¹¹ m, T = 1 ano) para estimar a massa do Sol e conferir com o valor tabelado.",
        "O Prêmio Nobel de Física de 2020 reconheceu, entre outros, pesquisadores que mediram órbitas de estrelas no centro da Via Láctea e confirmaram a presença de um objeto supermassivo, Sagittarius A*, fotografado em 2022 pelo Event Horizon Telescope.",
        recsp(63),
        fontes(63)),
    "64": mc(
        "Texto da *Ciência Hoje*: superbactérias resistem a quase todos os antibióticos. Num paciente, uma população bacteriana pode ter principalmente bactérias sensíveis aos antibióticos usuais e um número pequeno de superbactérias resistentes. As alternativas são gráficos da densidade das bactérias sensíveis (I) e resistentes (II) ao longo de 7 dias de tratamento.\n\nA pergunta: que gráfico representa o comportamento das bactérias durante uma semana de tratamento com um antibiótico comum?",
        "No início, as sensíveis (I) são a maioria e as resistentes (II) são poucas. O antibiótico mata as sensíveis, cuja população cai. As resistentes sobrevivem e, com menos competição, se multiplicam. O gráfico certo mostra **I caindo e II subindo**, até as resistentes passarem a predominar: é o gráfico **B**. Resposta **B**.",
        {"A": "Em A as duas populações crescem; o antibiótico comum mataria as sensíveis.",
         "C": "C troca os papéis: mostra as sensíveis crescendo e as resistentes diminuindo, o oposto do esperado.",
         "D": "Em D as resistentes ficam constantes; sem as sensíveis competindo, elas tendem a crescer.",
         "E": "Em E as sensíveis ficam constantes, como se o antibiótico não agisse sobre elas."},
        "O antibiótico comum mata quem? E quem sobra para se multiplicar?",
        recs(64),
        [cl(BIO, ORI, "Teoria sintética da evolução", "Seleção de bactérias resistentes a antibióticos"),
         cl(BIO, QV, "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Superbactérias e uso de antibióticos")],
        prof(64,
             "interpretar a seleção natural de bactérias resistentes durante um tratamento com antibiótico.",
             "o texto explica que as resistentes são poucas no início e as sensíveis são a maioria.",
             "C é o distrator forte, pois tem o mesmo formato de B com as legendas trocadas; o aluno precisa ler a legenda de cada curva."),
        "Simule a seleção com feijões de duas cores num saco: \"o antibiótico\" retira a cada rodada 80% dos feijões de uma cor e os sobreviventes se duplicam. Registre num gráfico.",
        "A Organização Mundial da Saúde considera a resistência aos antimicrobianos uma das maiores ameaças à saúde pública, e no Brasil antibióticos só podem ser vendidos com retenção da receita.",
        recsp(64),
        fontes(64)),
    "65": mc(
        "Em altos-fornos, temperaturas acima de 600 °C são medidas por pirômetros óticos, sem contato. Dentro do aparelho, um filamento é aquecido até ter a mesma cor do objeto observado; então, a temperatura conhecida do filamento é igual à do objeto.\n\nA pergunta: que propriedade da radiação eletromagnética é avaliada nesse processo?",
        "O pirômetro compara **cores**. A cor da luz emitida por um corpo quente depende da sua temperatura (vermelho, laranja, amarelo, branco à medida que esquenta), e a cor da luz corresponde à sua **frequência**. Resposta **C**.",
        {"A": "A amplitude está ligada à intensidade (o brilho), não à cor.",
         "B": "Coerência é a sincronia entre ondas (como no laser); não é o que se compara pela cor.",
         "D": "A intensidade (o brilho) depende também da distância e do tamanho do objeto; o aparelho compara a cor.",
         "E": "Todas as ondas eletromagnéticas têm a mesma velocidade no vácuo; ela não muda com a cor."},
        "O aparelho iguala a cor do filamento à cor do objeto. Que grandeza da onda determina a cor da luz?",
        recs(65),
        [cl(FIS, OND, "Período, frequência, ciclo", "Cor da luz e frequência: pirômetro óptico"),
         cl(FIS, TERM, "Conceitos de calor e de temperatura", "Medição de temperatura pela radiação emitida")],
        prof(65,
             "relacionar a cor de um corpo incandescente à frequência da radiação emitida.",
             "o texto enfatiza a comparação de cores.",
             "D atrai porque um corpo mais quente também brilha mais; o aluno precisa ver que o critério do aparelho é a cor."),
        "Mostre a variação de cor do filamento de uma lâmpada incandescente com um dimmer, ou a chama de um fogão (azul e amarela), e relacione com a temperatura.",
        "Termômetros infravermelhos sem contato, muito usados durante a pandemia de covid-19, também medem a temperatura a partir da radiação emitida pelo corpo.",
        recsp(65),
        fontes(65)),
    "66": mc(
        "A fenilcetonúria é uma doença autossômica recessiva causada por mutação no gene PAH. Uma mulher portadora da mutação tem três filhos normais com um homem normal cujo pai tinha fenilcetonúria pela mesma mutação.\n\nA pergunta: qual é a probabilidade de a quarta criança desse casal ter fenilcetonúria?",
        "A mulher é portadora: **Aa**. O homem é normal, mas seu pai era doente (aa) e lhe passou obrigatoriamente um alelo **a**; logo, ele também é **Aa**. Cruzamento Aa × Aa: 1/4 AA, 2/4 Aa, **1/4 aa**. Cada filho é um evento independente, então os três filhos normais não mudam a chance. A probabilidade é **25%**. Resposta **C**.",
        {"A": "0% seria se um dos pais não tivesse o alelo; os dois são portadores.",
         "B": "12,5% (1/8) sai de multiplicar 1/4 por 1/2, como se fosse preciso também acertar o sexo da criança; a doença é autossômica e o sexo não importa.",
         "D": "50% seria o resultado de um cruzamento Aa × aa; o homem é normal, portanto não é aa.",
         "E": "75% é a chance de a criança **não** ter a doença (AA ou Aa)."},
        "O pai do homem era doente (aa). Que alelo ele passou obrigatoriamente para o filho? E os três filhos normais mudam a chance do próximo?",
        recs(66),
        [cl(BIO, HER, "Princípios básicos que regem a transmissão de características hereditárias", "Herança autossômica recessiva: fenilcetonúria"),
         cl(BIO, HER, "Aconselhamento genético", "Probabilidade de filho afetado em casal heterozigoto")],
        prof(66,
             "calcular a probabilidade de um descendente afetado a partir de genealogia com herança autossômica recessiva.",
             "o enunciado diz que a mulher é portadora; basta deduzir o genótipo do homem.",
             "os três filhos normais distraem e levam alguns a achar que a chance mudou; B atrai quem multiplica por 1/2 sem motivo; E é a chance de a criança ser normal."),
        "Monte o heredograma da família com a turma e faça o quadro de Punnett. Depois peça que joguem duas moedas (uma por genitor) várias vezes e comparem a frequência de \"aa\" com 25%.",
        "O teste do pezinho, feito em todos os recém-nascidos no SUS, identifica a fenilcetonúria logo nos primeiros dias, e a dieta com pouca fenilalanina evita os danos da doença.",
        recsp(66),
        fontes(66)),
    "67": mc(
        "No freio comum, se a força no pedal for grande, as rodas travam e os pneus derrapam; o ABS evita o travamento e mantém o atrito estático máximo. Borracha no concreto: μe = 1,0 e μc = 0,75. Dois carros a 108 km/h começam a frear no mesmo ponto, numa estrada horizontal; o carro 1 tem ABS (atrito estático máximo) e o carro 2 trava as rodas (atrito cinético). g = 10 m/s².\n\nA pergunta: quais são as distâncias d₁ e d₂ até parar?",
        "1) 108 km/h = 108 ÷ 3,6 = 30 m/s. 2) A força de atrito é a resultante: μ·m·g = m·a, então a = μ·g. Carro 1: a = 10 m/s²; carro 2: a = 7,5 m/s². 3) Torricelli: 0 = v² − 2·a·d, então d = v²/(2a). Carro 1: 900 ÷ 20 = **45 m**; carro 2: 900 ÷ 15 = **60 m**. Resposta **A**.",
        {"B": "B troca os valores: o carro com ABS tem atrito maior, desacelera mais e para em distância menor (45 m), não maior.",
         "C": "90 m e 120 m saem de esquecer o 2 de Torricelli (d = v²/a em vez de v²/(2a)).",
         "D": "5,8×10² m e 7,8×10² m saem de não converter 108 km/h para m/s: 108² ÷ 20 ≈ 583 m e 108² ÷ 15 ≈ 778 m.",
         "E": "E traz os mesmos números de D (sem conversão de unidade) e ainda com a ordem trocada."},
        "Primeiro passe a velocidade para m/s. Depois: a desaceleração é μ·g. Qual carro tem μ maior e, portanto, para antes?",
        recs(67),
        [cl(FIS, MOV, "Força de atrito, força peso, força normal de contato e tração", "Atrito estático e cinético: freio ABS"),
         cl(FIS, MOV, "Casos especiais de movimentos e suas regularidades observáveis", "Movimento uniformemente variado: distância de frenagem")],
        prof(67,
             "calcular distâncias de frenagem com atrito estático e cinético usando Torricelli.",
             "os dados são diretos e as contas são simples.",
             "esquecer a conversão de km/h para m/s leva a D; esquecer o 2 de Torricelli leva a C; quem não percebe que μ maior significa frear em menos espaço marca B."),
        "Peça que a turma calcule a distância de frenagem a 60, 80 e 100 km/h e discuta por que a distância cresce muito mais que a velocidade.",
        "Desde 2014 os carros novos vendidos no Brasil são obrigados a sair de fábrica com freios ABS e airbags frontais.",
        recsp(67),
        fontes(67)),
    "68": mc(
        "Cinco indústrias ficam ao longo de um rio, e o pH (a 25 °C) foi medido em vários pontos: antes da 1ª indústria, 5,5; entre a 1ª e a 2ª, 5,5; entre a 2ª e a 3ª, 7,5; entre a 3ª e a 4ª, 7,0; entre a 4ª e a 5ª, 7,0; depois da 5ª, 6,5.\n\nA pergunta: qual indústria descarta um efluente com características básicas?",
        "Um efluente básico faz o pH **subir**. O único aumento acontece depois da **segunda** indústria: de 5,5 para 7,5 (acima de 7, básico). Depois da 3ª o pH cai para 7,0 (essa adiciona algo ácido); a 4ª não muda o pH; a 5ª o baixa para 6,5. Resposta **B**.",
        {"A": "Depois da primeira indústria, o pH continua 5,5: o efluente dela não alterou a acidez.",
         "C": "Depois da terceira, o pH cai de 7,5 para 7,0: o efluente dela é ácido, não básico.",
         "D": "Depois da quarta, o pH fica em 7,0: efluente sem efeito ácido ou básico.",
         "E": "Depois da quinta, o pH cai para 6,5: efluente ácido."},
        "Compare o pH antes e depois de cada indústria. Qual delas faz o pH subir?",
        recs(68),
        [cl(QUI, EQ, "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Leitura da variação do pH ao longo de um rio"),
         cl(QUI, REL, "Poluição e tratamento de água", "Efluentes industriais ácidos e básicos")],
        prof(68,
             "interpretar a variação do pH para identificar a fonte de um efluente básico.",
             "a tabela é curta e só um ponto mostra aumento do pH.",
             "o aluno pode marcar a indústria cujo trecho seguinte tem pH ≥ 7 (C ou D) sem comparar com o ponto anterior; o que importa é a variação."),
        "Meça com fita de pH ou repolho roxo amostras de água, vinagre e água com sabão, e simule \"indústrias\" que acrescentam essas substâncias a um \"rio\".",
        "A Resolução CONAMA 430/2011 fixa limites de pH para o lançamento de efluentes nos corpos d'água, entre outros parâmetros.",
        recsp(68),
        fontes(68)),
    "69": mc(
        "O poli(ácido lático), PLA, é um polímero biodegradável e bioabsorvível produzido a partir do ácido lático. A figura mostra o ácido lático (que tem um grupo –OH e um grupo –COOH) se polimerizando numa cadeia em que as unidades se ligam por –O–C(=O)–.\n\nA pergunta: que tipo de polímero de condensação se forma?",
        "Cada ácido lático tem um grupo álcool (–OH) e um grupo ácido carboxílico (–COOH). O –OH de uma molécula reage com o –COOH da outra, liberando água (condensação) e formando a ligação **–O–CO–**, que é o grupo **éster**. Uma cadeia de muitas ligações éster é um **poliéster**. Resposta **A**.",
        {"B": "Polivinilas (como o PVC) se formam por adição de monômeros com dupla ligação C=C, não por condensação.",
         "C": "Poliamidas (como o náilon) têm ligações –CO–NH–, que exigem nitrogênio; o ácido lático não tem nitrogênio.",
         "D": "Poliuretanas têm o grupo –NH–CO–O–, que também contém nitrogênio.",
         "E": "Policarbonatos têm o grupo –O–CO–O– (carbonato), com dois oxigênios ligados ao mesmo carbono da carbonila; não é o caso do PLA."},
        "Ácido carboxílico + álcool formam que função orgânica? Agora imagine isso se repetindo ao longo de uma cadeia.",
        recs(69),
        [cl(QUI, CARB, "Noções básicas sobre polímeros", "Poliéster de condensação: PLA"),
         cl(QUI, CARB, "Estrutura e propriedades de compostos orgânicos oxigenados", "Formação de ésteres entre ácido e álcool")],
        prof(69,
             "identificar a ligação éster formada na polimerização por condensação do ácido lático.",
             "a figura mostra a ligação –O–CO– na cadeia.",
             "C atrai quem associa \"condensação\" ao náilon; o aluno precisa notar a ausência de nitrogênio."),
        "Mostre a reação de esterificação simples (ácido acético + etanol) e peça que a turma desenhe a reação se repetindo com uma molécula que tem os dois grupos.",
        "O PLA é usado em filamentos de impressoras 3D e em embalagens compostáveis, e também em fios de sutura absorvíveis pelo organismo.",
        recsp(69),
        fontes(69)),
    "70": mc(
        "O alumínio é obtido da bauxita, purificada e dissolvida em criolita fundida (Na₃AlF₆) e eletrolisada a cerca de 1 000 °C. O ânodo é de barras de grafita; o cátodo é uma caixa de ferro coberta de grafita. Há liberação de CO₂, formado pela reação de um produto da eletrólise com o material dos eletrodos. Reação global: 2 Al₂O₃(l) + 3 C(s) → 4 Al(l) + 3 CO₂(g). As alternativas distribuem entre cátodo e ânodo as reações Al³⁺ + 3e⁻ → Al; 2 O²⁻ → O₂ + 4e⁻; C + O₂ → CO₂.\n\nA pergunta: quais reações ocorrem no cátodo e no ânodo?",
        "No **cátodo** ocorre **redução** (ganho de elétrons): Al³⁺ + 3e⁻ → Al, que produz o alumínio líquido. No **ânodo** ocorre **oxidação** (perda de elétrons): 2 O²⁻ → O₂ + 4e⁻. O oxigênio formado reage com a grafita do próprio ânodo: C + O₂ → CO₂, por isso as barras de grafita se desgastam. Resposta **A**.",
        {"B": "B inverte os eletrodos: põe a redução do alumínio no ânodo, onde ocorre oxidação.",
         "C": "C põe a oxidação do O²⁻ no cátodo; no cátodo só ocorre redução.",
         "D": "D põe a queima do carbono no cátodo; o O₂ é formado no ânodo e reage com a grafita do ânodo.",
         "E": "E põe a oxidação no cátodo e a redução do Al³⁺ no ânodo, trocando os dois processos."},
        "Lembre: no cátodo ocorre redução; no ânodo, oxidação. Qual reação ganha elétrons? Onde se forma o O₂ que queima a grafita?",
        recs(70),
        [cl(QUI, TQE, "Eletrólise", "Eletrólise ígnea da alumina: reações no cátodo e no ânodo"),
         cl(QUI, REL, "Mineração e Metalurgia", "Produção do alumínio a partir da bauxita")],
        prof(70,
             "identificar as semirreações de redução e oxidação na eletrólise ígnea da alumina.",
             "as alternativas usam sempre as mesmas três equações; basta distribuí-las corretamente.",
             "o aluno precisa lembrar que o cátodo é o polo da redução e perceber que a queima da grafita acontece no ânodo, onde o O₂ é produzido."),
        "Mostre com uma tabela simples \"cátodo = redução, ânodo = oxidação\" e peça que os alunos classifiquem cada equação contando os elétrons. Depois discuta o alto consumo de energia da produção de alumínio e a importância da reciclagem de latas.",
        "O Brasil recicla quase todas as latas de alumínio para bebidas, o que economiza grande parte da energia que seria gasta na eletrólise da alumina.",
        recsp(70),
        fontes(70)),
}

salvar(PROVA, F)

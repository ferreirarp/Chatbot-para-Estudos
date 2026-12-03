#!/usr/bin/env python3
"""ENEM 2025, reaplicação, 2º dia (caderno 7): fichas das questões 121 a 130."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
SEM_RES = ("**Resoluções publicadas:** não foram encontradas resoluções publicadas desta questão da reaplicação "
           "nas buscas desta sessão; a resolução acima foi feita e conferida aqui.")

novo("led", "Diodo emissor de luz (LED)", "https://pt.wikipedia.org/wiki/Diodo_emissor_de_luz", "wikipedia")
novo("lei_ohm", "Lei de Ohm", "https://pt.wikipedia.org/wiki/Lei_de_Ohm", "wikipedia")
novo("piezo", "Piezoeletricidade", "https://pt.wikipedia.org/wiki/Piezoeletricidade", "wikipedia")
novo("oscilador_cristal", "Oscilador de cristal", "https://pt.wikipedia.org/wiki/Oscilador_de_cristal", "wikipedia")
novo("entalpia", "Entalpia", "https://pt.wikipedia.org/wiki/Entalpia", "wikipedia")
novo("energia_ligacao", "Energia de dissociação de ligação", "https://pt.wikipedia.org/wiki/Energia_de_dissocia%C3%A7%C3%A3o_de_liga%C3%A7%C3%A3o", "wikipedia")
novo("titulacao", "Titulação", "https://pt.wikipedia.org/wiki/Titula%C3%A7%C3%A3o", "wikipedia")
novo("sindrome_down", "Síndrome de Down", "https://pt.wikipedia.org/wiki/S%C3%ADndroma_de_Down", "wikipedia")
novo("aneuploidia_w", "Aneuploidia", "https://pt.wikipedia.org/wiki/Aneuploidias", "wikipedia")
novo("poluicao_luminosa", "Poluição luminosa", "https://pt.wikipedia.org/wiki/Polui%C3%A7%C3%A3o_luminosa", "wikipedia")
novo("bioluminescencia", "Bioluminescência", "https://pt.wikipedia.org/wiki/Bioluminesc%C3%AAncia", "wikipedia")
novo("feijao_gm", "Feijão geneticamente modificado", "https://pt.wikipedia.org/wiki/Feij%C3%A3o_geneticamente_modificado", "wikipedia")
novo("mosaico_dourado", "Vírus do mosaico dourado do feijoeiro", "https://pt.wikipedia.org/wiki/Mosaico_dourado", "wikipedia")
novo("escorpiao_amarelo", "Escorpião-amarelo", "https://pt.wikipedia.org/wiki/Escorpi%C3%A3o-amarelo", "wikipedia")
novo("escorpionismo", "Escorpionismo", "https://pt.wikipedia.org/wiki/Escorpionismo", "wikipedia")
novo("circuito_serie", "Circuito em série", "https://pt.wikipedia.org/wiki/Circuito_em_s%C3%A9rie", "wikipedia")
novo("resistencia", "Resistência elétrica (potência e efeito Joule)", "https://pt.wikipedia.org/wiki/Resist%C3%AAncia_el%C3%A9trica", "wikipedia")
novo("pwr", "Reator de água pressurizada", "https://pt.wikipedia.org/wiki/Reator_de_%C3%A1gua_pressurizada", "wikipedia")
novo("angra", "Central Nuclear Almirante Álvaro Alberto (Angra)", "https://pt.wikipedia.org/wiki/Central_Nuclear_Almirante_%C3%81lvaro_Alberto", "wikipedia")
novo("fukushima", "Acidente nuclear de Fukushima I", "https://pt.wikipedia.org/wiki/Acidente_nuclear_de_Fukushima_I", "wikipedia")

F = {
    "121": mc(
        "Para saber se um aparelho silencioso está ligado, coloca-se um **LED em paralelo** com ele. O aparelho tem R = 300 Ω e funciona em **12 V**. O LED deve operar em **3 V**, por isso leva um **resistor de proteção Rₚ em série**. O gráfico corrente × tensão do LED mostra que, em **3 V**, a corrente é de **10 mA**.\n\nA pergunta: qual deve ser o valor de Rₚ?",
        "**1. Corrente do LED:** no gráfico, em 3 V → **10 mA = 0,01 A**.\n\n**2. Tensão no resistor:** o ramo do LED está em paralelo com a fonte, então recebe 12 V. O LED fica com 3 V; sobram 12 − 3 = **9 V** para Rₚ.\n\n**3. Lei de Ohm:** Rₚ = U / i = 9 / 0,01 = **900 Ω**.\n\nResposta **B**.",
        {"A": "1 200 Ω = 12 V / 0,01 A: usou a tensão inteira da fonte, esquecendo que 3 V ficam no LED.",
         "C": "300 Ω é a resistência do aparelho R, que está em outro ramo; ou 3 V / 0,01 A, que é a \"resistência\" do próprio LED.",
         "D": "0,9 Ω = 9 / 10: usou a corrente em miliampère sem converter para ampère.",
         "E": "0,3 Ω combina dois erros: usou 3 V e não converteu os 10 mA."},
        "Em série, as tensões **se dividem**: U(fonte) = U(LED) + U(resistor). E sempre converta **mA → A** (÷ 1 000) antes de usar U = R·i.",
        [rec("led", "correta"), rec("lei_ohm", "D")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Resistor de proteção em série com LED"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Leitura da curva i × U de um componente não ôhmico")],
        "**Objetivo:** dimensionar um resistor de proteção lendo a curva característica de um LED.\n\n**O que facilita:** o ponto (3 V; 10 mA) cai exatamente numa linha da grade do gráfico.\n\n**O que dificulta:** perceber que o resistor fica só com 9 V e converter mA para A; o aparelho R = 300 Ω é um distrator.\n\n**Dados do INEP:** habilidade H5; difícil.\n\n" + SEM_RES,
        "Monte (ou simule num simulador on-line de circuitos) um LED com resistores diferentes em série numa bateria de 9 V. Os alunos medem o brilho e calculam a corrente em cada caso, e veem o que acontece sem o resistor (o LED queima).",
        "LEDs indicadores estão em quase todo aparelho eletrônico. Como consomem pouca energia, também substituíram lâmpadas comuns em semáforos, painéis e iluminação pública.",
        recp("led", "lei_ohm")),
    "122": mc(
        "Relógios de quartzo usam um cristal que **gera pulsos elétricos quando é pressionado** e **vibra quando recebe corrente elétrica**. Essa propriedade se chama **piezoeletricidade**. O cristal do relógio vibra 32 768 vezes por segundo.\n\nA pergunta: que outro aparelho funciona com base na mesma propriedade?",
        "A piezoeletricidade transforma **pressão mecânica em sinal elétrico** (e vice-versa). Num **microfone piezoelétrico**, as ondas sonoras são variações de pressão no ar; elas fazem o cristal vibrar, e ele produz uma **tensão elétrica** que acompanha o som. É o mesmo efeito do relógio, usado ao contrário. Resposta **D**.",
        {"A": "A bateria do celular gera corrente por **reações químicas** (oxirredução), não por pressão em cristais.",
         "B": "O micro-ondas aquece com **ondas eletromagnéticas** produzidas por um magnetron; não usa piezoeletricidade.",
         "C": "O LED emite luz quando elétrons atravessam um semicondutor (eletroluminescência). Não depende de pressão.",
         "E": "O ventilador usa um **motor elétrico**, que gira por efeito magnético da corrente."},
        "**Piezo** vem do grego e quer dizer \"apertar\". Piezoeletricidade = **apertar → eletricidade**. Pense em microfones, acendedores de fogão \"de clique\" e sensores de pressão.",
        [rec("piezo", "correta"), rec("oscilador_cristal", "dica")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Carga elétrica e corrente elétrica", "Piezoeletricidade: pressão mecânica gera tensão elétrica"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Ondas em diferentes meios de propagação", "Microfone: som (onda de pressão) convertido em sinal elétrico")],
        "**Objetivo:** reconhecer a mesma propriedade física em aplicações tecnológicas diferentes.\n\n**O que facilita:** o texto define piezoeletricidade com clareza (pressão ↔ eletricidade).\n\n**O que dificulta:** saber que existe microfone piezoelétrico; quem pensa só em \"aparelhos eletrônicos\" pode escolher qualquer alternativa.\n\n**Dados do INEP:** H6; dificílima.\n\n" + SEM_RES,
        "Desmonte (com cuidado) um acendedor de fogão de clique ou mostre um vídeo: a faísca sai de um cristal piezoelétrico apertado de repente. Depois, peça que os alunos classifiquem aparelhos pela transformação de energia que fazem.",
        "Pisos piezoelétricos que geram eletricidade com os passos de pedestres já foram testados em estações e eventos. A tecnologia também está em sensores de airbag e em equipamentos de ultrassom médico.",
        recp("piezo", "oscilador_cristal")),
    "123": mc(
        "A reação H₂ (g) + Cl₂ (g) → 2 HCl (g) **libera 43 kcal**. Um estudante quer calcular essa variação de entalpia **a partir de dados tabelados** dos reagentes e do produto.\n\nA pergunta: que dados ele consultou?",
        "Uma forma de calcular o ΔH de uma reação entre gases é pelas **energias de ligação**:\n- **quebrar** ligações (H–H e Cl–Cl) **absorve** energia;\n- **formar** ligações (H–Cl) **libera** energia.\n\nΔH ≈ (energia para quebrar) − (energia liberada ao formar). Se forma mais do que quebra, a reação libera calor, como aqui. Resposta **E**.",
        {"A": "Densidade relaciona massa e volume. Não diz nada sobre a energia das ligações.",
         "B": "Calor latente é a energia de **mudança de estado** (fusão, vaporização). Na reação, tudo continua gasoso.",
         "C": "Volume molar indica o volume de 1 mol de gás. Serve para cálculos de quantidade, não de energia.",
         "D": "Calor específico mede quanto calor é preciso para **aquecer** uma substância. Não informa a energia liberada numa reação."},
        "Para calcular ΔH há três caminhos clássicos: **energias de ligação**, **entalpias de formação** e **Lei de Hess**. Se o enunciado fala em dados dos reagentes e produtos, pense nos dois primeiros.",
        [rec("energia_ligacao", "correta"), rec("entalpia", "dica")],
        [cl(QUI, "Transformações Químicas e Energia", "Entalpia", "Cálculo do ΔH por energias de ligação"),
         cl(QUI, "Transformações Químicas e Energia", "Calor de reação", "Reação exotérmica H₂ + Cl₂ → 2 HCl")],
        "**Objetivo:** identificar que grandeza tabelada permite calcular a entalpia de uma reação.\n\n**O que facilita:** a única alternativa que fala de energia \"química\" é a E.\n\n**O que dificulta:** B e D também envolvem calor e atraem quem associa \"entalpia\" a \"calor\" de forma genérica.\n\n**Dados do INEP:** H21; difícil.\n\n" + SEM_RES,
        "Faça com a turma o cálculo completo com uma tabela de energias de ligação (H–H, Cl–Cl, H–Cl) e compare com o valor do enunciado. Discuta por que o resultado por energias de ligação é sempre uma **estimativa**.",
        "A reação entre hidrogênio e cloro é usada industrialmente para produzir ácido clorídrico. Ela pode ser explosiva com luz forte, por isso é feita em condições controladas.",
        recp("energia_ligacao", "entalpia")),
    "124": mc(
        "Leite fresco deve ter acidez titulável entre **14 °D e 18 °D** (graus Dornic). Para uma amostra de **10 mL**, cada **0,1 mL** de NaOH gasto = **1 °D**. Foram testadas cinco amostras de **5 mL**, com estes volumes gastos:\n- A1: 0,90 mL\n- A2: 0,65 mL\n- A3: 1,40 mL\n- A4: 1,00 mL\n- A5: 0,10 mL\n\nA pergunta: qual amostra atende ao padrão?",
        "A regra vale para **10 mL**, mas as amostras têm **5 mL** (metade). Para comparar, dobre o volume gasto, como se a amostra tivesse 10 mL, e converta: cada 0,1 mL = 1 °D. Na prática, **°D = volume (mL) × 20**.\n- A1: 0,90 × 20 = **18 °D** ✔ (dentro de 14 a 18)\n- A2: 0,65 × 20 = 13 °D (abaixo)\n- A3: 1,40 × 20 = 28 °D (acima)\n- A4: 1,00 × 20 = 20 °D (acima)\n- A5: 0,10 × 20 = 2 °D (abaixo)\n\nResposta **A**.",
        {"B": "A2 dá 13 °D, abaixo do mínimo. Quem esquece de dobrar acha 6,5 °D (ainda fora); quem dobra certo vê que falta pouco, mas não chega a 14.",
         "C": "A3 dá 28 °D: leite ácido demais, sinal de fermentação por bactérias.",
         "D": "A4 dá 20 °D. Quem **esquece de dobrar** (amostra de 5 mL) acha 10 °D; quem dobra acha 20 °D. Nos dois casos, fora da faixa.",
         "E": "A5 dá 2 °D, muito abaixo; pode indicar adulteração (por exemplo, adição de água ou de substância alcalina)."},
        "Quando a regra é dada para uma quantidade e a amostra tem outra, **ajuste a proporção primeiro**. Aqui: 5 mL é metade de 10 mL, então o volume gasto vale o dobro em °D.",
        [rec("titulacao", "correta")],
        [cl(QUI, "Água", "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Titulação ácido-base: acidez Dornic do leite"),
         cl(QUI, "Água", "Concentração das soluções", "Proporção entre volume de amostra e volume de titulante"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química nos alimentos", "Controle de qualidade do leite")],
        "**Objetivo:** aplicar uma regra de conversão (volume de titulante → °D) ajustando a proporção da amostra.\n\n**O que facilita:** as contas são simples.\n\n**O que dificulta:** perceber que a regra é para 10 mL e as amostras têm 5 mL. Sem dobrar, **nenhuma** amostra cai na faixa (A1 daria 9 °D), o que deveria fazer o aluno desconfiar. A concentração do NaOH (0,111 mol/L) não precisa ser usada.\n\n**Dados do INEP:** H7; dificílima.\n\n" + SEM_RES,
        "Faça uma titulação demonstrativa com leite, fenolftaleína e uma solução diluída de NaOH (ou use um vídeo). Depois, repita com leite deixado fora da geladeira por um dia e compare os volumes gastos.",
        "A acidez Dornic é usada por laticínios para aceitar ou recusar o leite do produtor. Fraudes no leite, como adição de água ou de substâncias para mascarar a acidez, já foram alvo de operações policiais no Brasil.",
        recp("titulacao")),
    "125": mc(
        "Na **anáfase I** da meiose, um par de cromossomos homólogos **pode não se separar**. Isso forma gametas com número errado de cromossomos. Se um desses gametas for fecundado, pode surgir uma **trissomia do cromossomo 21** (síndrome de Down).\n\nA pergunta: quantos cromossomos tinha o gameta irregular que gerou a pessoa com Down?",
        "Gametas humanos normais têm **23** cromossomos (n = 23). Se o par 21 não se separa, um gameta fica com os **dois** cromossomos 21: 23 + 1 = **24**. Ao se juntar com um gameta normal (23), forma-se um zigoto com 24 + 23 = **47** cromossomos, com **três** cromossomos 21. Resposta **C**.",
        {"A": "Um gameta com 22 cromossomos é o \"outro lado\" da mesma falha: ficou **sem** o cromossomo 21. Fecundado, daria monossomia (45), não Down.",
         "B": "23 é o número de um gameta **normal**.",
         "D": "45 é o número de um **zigoto** com monossomia, não de um gameta.",
         "E": "47 é o número do **indivíduo** com Down (célula do corpo), não do gameta."},
        "Diferencie sempre **gameta** (n = 23) de **célula do corpo** (2n = 46). Trissomia no indivíduo (47) vem de um gameta com **24**.",
        [rec("sindrome_down", "correta"), rec("aneuploidia_w", "dica")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Mutações gênicas e cromossômicas", "Não disjunção na meiose I e trissomia do 21"),
         cl(BIO, "Moléculas, células e tecidos", "Divisão celular", "Meiose: número de cromossomos dos gametas")],
        "**Objetivo:** relacionar uma falha na meiose ao número de cromossomos do gameta e do zigoto.\n\n**O que facilita:** é um tema clássico.\n\n**O que dificulta:** confundir o número do gameta (24) com o do indivíduo (47), que também está nas alternativas.\n\n**Dados do INEP:** H13; difícil.\n\n" + SEM_RES,
        "Represente a meiose com cordões de cores diferentes (um par para cada cromossomo). Simule a não disjunção do par 21 e peça que os alunos contem os cromossomos em cada gameta e no zigoto formado com um gameta normal.",
        "A chance de não disjunção aumenta com a idade materna, e por isso o pré-natal oferece exames de rastreamento. O Dia Internacional da Síndrome de Down é 21/3, data que faz referência aos três cromossomos 21.",
        recp("sindrome_down", "aneuploidia_w", "down")),
    "126": mc(
        "A **poluição luminosa** prejudica vaga-lumes. Num experimento hipotético, cinco espécies começaram com **2 000 indivíduos** cada, a 20 m de um holofote. Depois de um ano, a tabela deu, para cada espécie, as taxas de **natalidade (N)**, **mortalidade (M)**, **imigração (I)** e **emigração (E)**.\n\nA pergunta: qual espécie foi **mais afetada**?",
        "A variação da população é: **ΔP = N − M + I − E**.\n- Espécie 1: 400 − 1 000 + 100 − 200 = **−700**\n- Espécie 2: 300 − 400 + 200 − 700 = **−600**\n- Espécie 3: 300 − 900 + 70 − 160 = **−690**\n- Espécie 4: 100 − 300 + 100 − 200 = **−300**\n- Espécie 5: 300 − 750 + 200 − 650 = **−900**\n\nA espécie 5 perdeu mais indivíduos (de 2 000 para 1 100). Resposta **E**.",
        {"A": "A espécie 1 tem a **maior mortalidade** (1 000), mas também a maior natalidade; o saldo dela (−700) é menor que o da 5.",
         "B": "A espécie 2 tem a maior emigração (700), mas compensa em parte com natalidade e imigração; o saldo é −600.",
         "C": "A espécie 3 perdeu 690, menos que a 5.",
         "D": "A espécie 4 tem a menor natalidade (100), mas foi a que **menos** perdeu (−300)."},
        "Não olhe uma coluna só. População muda por **quatro** taxas: entra por **nascimento e imigração**, sai por **morte e emigração**. Faça o saldo de cada uma.",
        [rec("din_pop", "correta"), rec("poluicao_luminosa", "dica"), rec("bioluminescencia", "B")],
        [cl(BIO, "Ecologia e ciências ambientais", "Dinâmica de populações", "Saldo populacional: natalidade, mortalidade, imigração e emigração"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Poluição luminosa e insetos bioluminescentes")],
        "**Objetivo:** calcular a variação de populações a partir das quatro taxas demográficas.\n\n**O que facilita:** as contas são somas e subtrações.\n\n**O que dificulta:** a tentação de escolher pela coluna mais \"chamativa\": maior mortalidade (A) ou menor natalidade (D). A coluna \"fator afetado pela luz\" é distrator.\n\n**Dados do INEP:** H17; difícil.\n\n" + SEM_RES,
        "Use a mesma lógica para a população da cidade dos alunos com dados do IBGE: nascimentos, óbitos e migração. Peça que discutam qual fator mais pesa na variação.",
        "Pesquisadores apontam a iluminação artificial como uma das causas do declínio de insetos, incluindo vaga-lumes, que usam a luz para encontrar parceiros. Iluminação pública direcionada para baixo e com menos luz azul reduz o problema.",
        recp("din_pop", "poluicao_luminosa", "bioluminescencia")),
    "127": mc(
        "Em 2011, foi aprovado o primeiro organismo transgênico feito totalmente no Brasil: um **feijão resistente ao mosaico dourado**, doença causada por vírus e transmitida pela mosca-branca. Segundo o texto, inseriu-se no DNA da planta uma sequência que produz uma **proteína Rep não funcional**, parecida com a proteína Rep que o vírus usa para se **replicar**.\n\nA pergunta: por que isso protege o feijão?",
        "Pela descrição do texto: a planta passa a **produzir a proteína Rep \"defeituosa\"**. Quando o vírus entra na célula, a versão defeituosa atrapalha o papel da Rep verdadeira e o vírus **não consegue se replicar**. Sem replicação, não há doença. Resposta **E**.",
        {"A": "A planta não passa a fabricar \"proteínas de resistência\" genéricas. Ela fabrica uma versão defeituosa de uma proteína **do vírus**.",
         "B": "É o contrário: o gene inserido faz a planta **produzir** a Rep não funcional, não inibir sua síntese.",
         "C": "O alvo é o **vírus**, não o inseto. A mosca-branca continua podendo pousar na planta.",
         "D": "Não há resposta contra a mosca-branca; a proteção atua na replicação do vírus dentro da célula da planta."},
        "Leia o mecanismo **no próprio texto** e procure a alternativa que o repete com outras palavras. Aqui: proteína Rep não funcional → vírus não se replica.",
        [rec("feijao_gm", "correta"), rec("mosaico_dourado", "C"), rec("rnai", "analise")],
        [cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Feijão transgênico resistente ao mosaico dourado"),
         cl(BIO, "Identidade dos seres vivos", "Vírus, procariontes e eucariontes", "Replicação viral depende de proteínas próprias do vírus")],
        "**Objetivo:** interpretar o mecanismo de resistência de uma planta transgênica descrito no texto.\n\n**O que facilita:** a resposta está quase escrita no enunciado.\n\n**O que dificulta:** C e D atraem quem confunde o vírus com o inseto transmissor.\n\n**Para o professor:** descrições do feijão da Embrapa (por exemplo, na Wikipédia) atribuem a resistência a RNA interferente, que silencia o gene do vírus. O enunciado descreve o mecanismo de outra forma; para responder, vale o que o texto diz.\n\n**Dados do INEP:** H19; difícil.\n\n" + SEM_RES,
        "Use o feijão da Embrapa como estudo de caso de biotecnologia pública: peça que os grupos pesquisem quem desenvolveu, como foi aprovado (CTNBio) e quais os argumentos a favor e contra o plantio.",
        "O feijão resistente ao mosaico dourado foi aprovado pela CTNBio em 2011. Como a mosca-branca transmite o vírus, a resistência pode reduzir o uso de inseticidas nas lavouras.",
        recp("feijao_gm", "mosaico_dourado", "rnai")),
    "128": mc(
        "Algumas espécies de escorpião se reproduzem **sem parceiro** e se multiplicam muito rápido, como o **escorpião-amarelo**, comum nas cidades.\n\nA pergunta: como acontece essa reprodução rápida?",
        "O escorpião-amarelo (*Tityus serrulatus*) se reproduz por **partenogênese**: a fêmea produz **óvulos que se desenvolvem em embriões sem serem fecundados**. Não precisa de macho, e cada fêmea já gera filhotes que também são fêmeas capazes de se reproduzir. Por isso a população cresce rápido. Resposta **B**.",
        {"A": "Fragmentação (um pedaço do corpo regenera um indivíduo novo) acontece em planárias e estrelas-do-mar, não em escorpiões.",
         "C": "Esporos são típicos de fungos, musgos e samambaias, não de animais.",
         "D": "Divisão em duas partes iguais (divisão binária) é típica de bactérias e protozoários.",
         "E": "Divisão do núcleo formando várias células de uma vez (divisão múltipla) ocorre em alguns protozoários, como o causador da malária."},
        "Reprodução **sem parceiro** em **animal complexo** (escorpião, abelha, alguns lagartos)? Pense em **partenogênese**: óvulo vira embrião sem fecundação.",
        [rec("escorpiao_amarelo", "correta"), rec("escorpionismo", "dica")],
        [cl(BIO, "Identidade dos seres vivos", "Tipos de ciclo de vida", "Partenogênese no escorpião-amarelo"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Escorpiões urbanos e acidentes com animais peçonhentos")],
        "**Objetivo:** identificar o tipo de reprodução assexuada de um animal urbano de importância em saúde pública.\n\n**O que facilita:** \"sem a necessidade de um parceiro\" e \"embriões sem fecundação\" se ligam diretamente.\n\n**O que dificulta:** saber que partenogênese existe em escorpiões; as outras formas de reprodução assexuada são mais lembradas.\n\n**Dados do INEP:** H13; dificuldade mediana.\n\n" + SEM_RES,
        "Monte um quadro de tipos de reprodução assexuada (divisão binária, brotamento, fragmentação, esporulação, partenogênese) com um exemplo de cada. Depois, discuta por que uma espécie partenogenética coloniza rápido um ambiente novo.",
        "Os acidentes com escorpiões cresceram muito no Brasil nas últimas décadas e superam os com serpentes. Manter quintais limpos, vedar ralos e não acumular entulho são as principais formas de prevenção.",
        recp("escorpiao_amarelo", "escorpionismo")),
    "129": mc(
        "A rede elétrica não aguenta um aquecedor de água sozinho. A solução foi ligar **dois aquecedores idênticos em série**. Assim, a água leva um tempo **t** para ferver.\n\nA pergunta: se a rede aguentasse **um** aquecedor só, quanto tempo levaria para ferver a mesma água?",
        "Cada aquecedor tem resistência R. A tensão da rede (U) é a mesma nos dois casos.\n- **Dois em série:** R(total) = 2R → P(série) = U² / 2R.\n- **Um só:** P(um) = U² / R = **o dobro** de P(série).\n\nA energia para ferver a água é a mesma. Como energia = potência × tempo, com o **dobro da potência** o tempo cai pela **metade**: **t/2**. Resposta **D**.",
        {"A": "4t seria o tempo se a potência caísse para um quarto; é o contrário do que acontece com um aquecedor só.",
         "B": "2t inverte o raciocínio: um aquecedor sozinho tem **mais** potência que os dois em série, então aquece **mais rápido**.",
         "C": "O tempo só seria o mesmo se a potência fosse igual, mas ela dobra.",
         "E": "t/4 viria de achar que a potência quadruplica. Em série, a resistência dobra; a potência só cai pela metade, não para um quarto."},
        "Com **tensão fixa**, use **P = U²/R**: mais resistência = **menos** potência. Resistores em série somam resistência e, por isso, aquecem **menos**.",
        [rec("circuito_serie", "correta"), rec("resistencia", "dica")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Efeito Joule", "Associação em série reduz a potência dissipada (P = U²/R)"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Energia = potência × tempo")],
        "**Objetivo:** comparar a potência de resistores em série e isolados sob a mesma tensão e relacionar com o tempo de aquecimento.\n\n**O que facilita:** não há números; basta raciocinar com proporções.\n\n**O que dificulta:** a intuição de que \"dois aquecedores aquecem mais rápido que um\" leva a B ou C. Pelos dados do INEP, foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H5; impossível (a faixa mais alta da escala de dificuldade).\n\n" + SEM_RES,
        "Use lâmpadas incandescentes iguais (ou um simulador): uma lâmpada sozinha × duas em série na mesma tomada. O brilho mais fraco das duas em série mostra, sem contas, que a potência caiu.",
        "Chuveiros elétricos têm posições \"verão\" e \"inverno\" justamente mudando a resistência: a posição de mais calor usa **menor** resistência, o que surpreende muitos estudantes.",
        recp("circuito_serie", "resistencia")),
    "130": mc(
        "O esquema mostra uma usina nuclear. No **reator**, a fissão aquece uma água pressurizada. A **bomba I** faz essa água quente **circular** entre o reator e o gerador de vapor, onde ela entrega calor para outra água, que vira vapor e move a turbina.\n\nA pergunta: se a **bomba I** parar, o que acontece?",
        "A água que passa pela bomba I tem duas funções: **levar o calor** até o gerador de vapor e, ao fazer isso, **resfriar o reator**. Se ela para de circular, o calor da fissão continua sendo produzido mas **não é retirado**. O resultado é o **aquecimento do reator**, a situação mais perigosa numa usina nuclear. Resposta **A**.",
        {"B": "Sem o calor chegando ao gerador de vapor, produz-se **menos** vapor, e a turbina gira **menos**, não mais.",
         "C": "O ambiente aquático recebe calor do condensador (bomba III). Com a usina produzindo menos vapor, ele até aquece menos, mas isso não é o efeito principal da falha.",
         "D": "A bomba I não está ligada ao condensador; quem leva água dele é a bomba II.",
         "E": "O combustível não é consumido mais rápido porque a bomba parou. O problema é o calor se acumular."},
        "Em esquemas de usinas, siga **o caminho do calor**: de onde ele vem, quem o transporta e para onde vai. Se o transporte para, o calor **se acumula na fonte**.",
        [rec("pwr", "correta"), rec("angra", "dica"), rec("fukushima", "analise")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Máquinas térmicas", "Usina nuclear: circuito primário de resfriamento do reator"),
         cl(QUI, "Energias Químicas no Cotidiano", "Vantagens e desvantagens do uso de energia nuclear", "Falha de resfriamento e risco de superaquecimento")],
        "**Objetivo:** interpretar o esquema de uma usina e prever o efeito da falha de um componente.\n\n**O que facilita:** o texto descreve a função de cada bomba.\n\n**O que dificulta:** o esquema tem muitos elementos; é preciso perceber que a bomba I é a que retira calor do reator.\n\n**Dados do INEP:** H8; difícil.\n\n" + SEM_RES,
        "Peça que os alunos tracem com cores diferentes os três circuitos de água do esquema (primário, secundário e de resfriamento) e respondam, para cada bomba, o que acontece se ela falhar.",
        "Em Fukushima (2011), o tsunami cortou a energia das bombas de resfriamento, e os reatores superaqueceram. No Brasil, Angra 1 e Angra 2 usam reatores de água pressurizada, o mesmo tipo do esquema.",
        recp("pwr", "angra", "fukushima")),
}

salvar(PROVA, F)

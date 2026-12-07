#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 131 a 140."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-2-10-11-2024-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2024"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/segundo-dia/{s}/"
QC = "https://www.qconcursos.com/questoes-do-enem/questoes/{s}"
APT = "https://aprovatotal.com.br/?p=54486"
DS = {
    131: "o-circuito-que-o-estudante-pode-montar-para-que-ambos-os-leds-fiquem-acesos-e-cada-um-seja",
    132: "uma-caixa-decorativa-utiliza-duas-pequenas-lampadas-l1-6-v-9-w-e-l2-12-v-18-w",
    133: "o-biogas-e-uma-alternativa-energetica-muito-importante-pois-alem-de-reduzir-dependencia-por",
    134: "o-metodo-que-retira-o-mercurio-de-uma-area-contaminada-impedindo-sua-entrada-na-cadeia-alimentar-e",
    135: "bauxita-contem-alumina-al2-o3-que-e-materia-prima-para-producao-aluminio-al",
    136: "lente-objetiva-ser-selecionada-pela-estudante-e",
    137: "o-valor-correto-da-media-das-notas-desse-estudante-e",
    138: "o-numero-de-possibilidades-diferentes-que-esse-funcionario-tem-para-cadastrar-sua-senha-e",
    139: "o-artesao-efetuara-compra-na-loja",
    140: "os-conceitos-de-joao-e-felipe-foram-respectivamente",
}
for n, s in DS.items():
    novo(f"desc{n}", f"Questão {n}: resolução (Descomplica)", DESC.format(s=s), "comentario")
for n in (131, 132, 135, 137, 140):
    novo(f"ass{n}", f"Questão {n}: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
for n in (132, 133, 135, 138, 139, 140):
    novo(f"pol{n}", f"Questão {n}: resolução (Poliedro Resolve)", POL.format(n=n), "comentario")
novo("qc132", "Questão 132: gabarito comentado (QConcursos)", QC.format(s="5ee1dd06-d8"), "comentario")
novo("qc136", "Questão 136: gabarito comentado (QConcursos)", QC.format(s="5eeceb0a-d8"), "comentario")
novo("aprova", "Gabarito comentado do ENEM 2024 (Aprova Total)", APT, "comentario")

novo("led", "Diodo emissor de luz (LED)", "https://pt.wikipedia.org/wiki/Diodo_emissor_de_luz", "wikipedia")
novo("diodo", "Diodo semicondutor", "https://pt.wikipedia.org/wiki/Diodo_semicondutor", "wikipedia")
novo("wheatstone", "Ponte de Wheatstone", "https://pt.wikipedia.org/wiki/Ponte_de_Wheatstone", "wikipedia")
novo("potenciometro", "Potenciômetro (divisor de tensão)", "https://pt.wikipedia.org/wiki/Potenci%C3%B4metro", "wikipedia")
novo("biogas", "Biogás", "https://pt.wikipedia.org/wiki/Biog%C3%A1s", "wikipedia")
novo("biodigestor", "Biodigestor anaeróbico", "https://pt.wikipedia.org/wiki/Biodigestor_anaer%C3%B3bico", "wikipedia")
novo("fitoextracao", "Processo de fitoextração", "https://pt.wikipedia.org/wiki/Processo_de_fitoextra%C3%A7%C3%A3o", "wikipedia")
novo("hiperacumuladora", "Hiperacumuladora (plantas que acumulam metais)", "https://pt.wikipedia.org/wiki/Hiperacumuladora", "wikipedia")
novo("fitotecnologia", "Fitotecnologia", "https://pt.wikipedia.org/wiki/Fitotecnologia", "wikipedia")
novo("alcicla", "Alcicla (reciclagem de alumínio; 1 kg reciclado poupa 5 kg de bauxita)", "https://pt.wikipedia.org/wiki/Alcicla", "wikipedia")
novo("lata_al", "Lata de alumínio", "https://pt.wikipedia.org/wiki/Lata_de_alum%C3%ADnio", "wikipedia")
novo("unid_comp", "Unidades de comprimento (inclui o micrômetro)", "https://pt.wikipedia.org/wiki/Unidades_de_comprimento", "wikipedia")
novo("media", "Média aritmética", "https://pt.wikipedia.org/wiki/M%C3%A9dia_aritm%C3%A9tica", "wikipedia")
novo("pfc", "Princípio fundamental da contagem", "https://pt.wikipedia.org/wiki/Princ%C3%ADpio_fundamental_da_contagem", "wikipedia")
novo("combinatoria", "Combinatória (arranjos)", "https://pt.wikipedia.org/wiki/An%C3%A1lise_combinat%C3%B3ria", "wikipedia")
novo("porcentagem", "Porcentagem", "https://pt.wikipedia.org/wiki/Porcento", "wikipedia")
novo("ponto_perc", "Ponto percentual", "https://pt.wikipedia.org/wiki/Ponto_percentual", "wikipedia")

F = {
    "131": mc(
        "O LED só deixa a corrente passar num sentido (o da seta do símbolo) e só acende se receber pelo menos sua **tensão de funcionamento**. O estudante tem: bateria de **4,5 V**, dois LEDs de **3,0 V** e **Imáx = 1,0 mA**, e dois resistores de **1,5 kΩ**.\n\nA pergunta: qual circuito deixa os **dois LEDs acesos**, cada um com **1,0 mA**?",
        "Monte um \"ramo\" com **um resistor em série com um LED**, ligado direto na bateria:\n- o LED fica com 3,0 V;\n- sobram 4,5 − 3,0 = **1,5 V** no resistor;\n- corrente no ramo: i = U/R = 1,5 V ÷ 1.500 Ω = **0,001 A = 1,0 mA**. Exatamente Imáx.\n\nCom **dois ramos iguais em paralelo** (cada LED com seu resistor), os dois recebem 1,0 mA, desde que os LEDs estejam no **sentido permitido** (do + para o −). É o circuito **B**.",
        {"A": "Um único resistor alimenta os dois LEDs em paralelo. Os LEDs ficam com 3,0 V e o resistor com 1,5 V, o que dá 1,0 mA **no total**, dividido entre os dois: cerca de 0,5 mA em cada. Acendem, mas não com Imáx.",
         "C": "A montagem dos ramos está certa, mas os LEDs estão **invertidos** em relação ao sentido da corrente. Não conduzem e não acendem.",
         "D": "Os dois LEDs estão em série: juntos precisariam de 3,0 + 3,0 = 6,0 V, mais do que os 4,5 V da bateria. Não acendem.",
         "E": "Repete o arranjo de A (um resistor para os dois) e ainda põe os LEDs **invertidos**: não acendem."},
        "Para cada LED: confira **sentido** (seta do + para o −), **tensão** (sobra para o resistor = fonte − LED) e **corrente** (i = U/R no resistor em série com ele).",
        [rec("led", "correta"), rec("diodo", "C"), rec("ass131", "analise", "Plataforma Assaad"), rec("desc131", "correta", "Descomplica")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Resistor limitador de corrente em série com LED; ramos em paralelo"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Corrente no resistor: (4,5 − 3,0) V ÷ 1,5 kΩ = 1,0 mA")],
        "**Objetivo:** dimensionar um circuito com LEDs combinando sentido de condução, tensão de funcionamento e lei de Ohm.\n\n**O que facilita:** os números foram escolhidos para dar 1,0 mA exato no arranjo certo.\n\n**O que dificulta:** são três condições ao mesmo tempo; a alternativa A acende os LEDs (o que atrai), mas com metade da corrente. As diferenças entre os desenhos (sentido do triângulo) são sutis.\n\n**Observação:** no banco de questões, parte do enunciado (valores de tensão, corrente e resistência) está só nas imagens; a ficha foi feita pela imagem da prova.\n\n**Dados do INEP:** H5 (dimensionar circuitos ou dispositivos elétricos de uso cotidiano); dificuldade muito alta (nota 753).",
        "Monte com os alunos um circuito em protoboard com pilhas, LED e resistor (kits de eletrônica básica são baratos). Mostre o que acontece ao inverter o LED e ao tirar o resistor (com cuidado: o LED pode queimar). Depois calculem juntos o resistor ideal.",
        "A troca de lâmpadas comuns por LEDs em casas e na iluminação pública reduziu bastante o consumo de energia; dentro de cada lâmpada de LED há um circuito que limita a corrente, com a mesma ideia do resistor da questão.",
        recp("led", "diodo"),
        (DESC.format(s=DS[131]), ASS.format(n=131), APT)),
    "132": mc(
        "Duas lâmpadas em série, **L₁ (6 V – 9 W)** e **L₂ (12 V – 18 W)**, ligadas a uma bateria. Em paralelo com a bateria há um fio resistivo **QR** de 48 cm, dividido em seis partes iguais pelos pontos A, B, C, D e E. Um amperímetro sai do ponto **P**, entre as lâmpadas, e sua outra ponta (S) pode ser ligada em qualquer desses pontos do fio. L₁ está do lado de Q e L₂ do lado de R.\n\nA pergunta: em que ponto ligar S para que as duas lâmpadas funcionem **exatamente** com seus valores nominais?",
        "**1. As lâmpadas combinam em série?** Corrente nominal = P/U:\n- L₁: 9 ÷ 6 = **1,5 A**; L₂: 18 ÷ 12 = **1,5 A**. Iguais: em série, as duas podem funcionar juntas, com 6 V em L₁ e 12 V em L₂ (total 18 V). A tensão se divide na proporção **1 : 2**.\n\n**2. O fio QR é um divisor de tensão:** a tensão cai uniformemente ao longo dele. Para L₁ ficar com 1/3 da tensão total, o ponto ligado a P deve estar a **1/3 do comprimento**, a partir de Q: 48 ÷ 3 = **16 cm**.\n\n**3. Localizar:** cada segmento tem 48 ÷ 6 = 8 cm. 16 cm a partir de Q = dois segmentos = ponto **B**.\n\nNesse ponto, P e B ficam no mesmo potencial: o amperímetro marca **zero** e as lâmpadas funcionam como especificado (é uma ponte de Wheatstone equilibrada). Resposta **B**.",
        {"A": "O ponto A fica a 8 cm de Q (1/6 do fio): L₁ ficaria com 1/6 da tensão e L₂ com 5/6. A proporção não seria 1 : 2.",
         "C": "O ponto C é o meio do fio: daria a mesma tensão às duas lâmpadas (1 : 1). Mas L₂ precisa do dobro da tensão de L₁.",
         "D": "O ponto D fica a 2/3 do fio a partir de Q: inverte a proporção, dando 12 V a L₁ e 6 V a L₂. L₁ queimaria e L₂ ficaria fraca.",
         "E": "O ponto E fica a 5/6 do fio: L₁ ficaria com tensão cinco vezes maior que L₂, muito longe do especificado."},
        "Fio homogêneo ligado a uma fonte é um **divisor de tensão**: a tensão é proporcional ao comprimento. Descubra a fração de tensão que cada lâmpada precisa e converta em comprimento.",
        [rec("wheatstone", "correta"), rec("potenciometro", "dica"), rec("ass132", "analise", "Plataforma Assaad"), rec("desc132", "correta", "Descomplica"), rec("pol132", "D", "Poliedro"), rec("qc132", "analise", "QConcursos")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Ponte de Wheatstone equilibrada com fio resistivo (divisor de tensão)"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Corrente nominal P/U de lâmpadas em série"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Resistência elétrica e resistividade", "Resistência (e tensão) proporcional ao comprimento do fio")],
        "**Objetivo:** usar potência nominal, associação em série e divisão de tensão num fio resistivo.\n\n**O que facilita:** as correntes nominais são iguais (1,5 A), e a proporção 1 : 2 cai exatamente num ponto marcado.\n\n**O que dificulta:** o circuito é pouco comum no ensino médio, e o papel do amperímetro (marcar zero) confunde. Quem pensa em \"metade\" marca C; quem mede a partir de R marca D.\n\n**Observação:** no banco de questões, parte do enunciado está só nas imagens (frases cortadas entre as figuras); a ficha foi feita pela imagem da prova.\n\n**Dados do INEP:** H5 (dimensionar circuitos ou dispositivos elétricos de uso cotidiano); faixa de dificuldade \"impossível\" no item (nota 763).",
        "Com um potenciômetro (ou um lápis de grafite riscado no papel), uma pilha e um multímetro, mostre que a tensão medida cresce proporcionalmente à distância ao longo da trilha. Depois proponha o problema da questão com lâmpadas de lanterna.",
        "Controles de volume e dimmers usam potenciômetros, que são exatamente um \"fio resistivo\" com um contato deslizante, como o fio QR da questão.",
        recp("wheatstone", "potenciometro"),
        (DESC.format(s=DS[132]), ASS.format(n=132), POL.format(n=132), QC.format(s="5ee1dd06-d8"))),
    "133": mc(
        "O biogás de uma criação de porcos tem **70% de metano** em volume (CH₄: 16 g/mol; volume molar 22 L/mol). Num gerador, **1 m³ de biogás** substitui **0,59 L de etanol** (46 g/mol; densidade 0,78 g/mL).\n\nA pergunta: que massa de metano substitui **10 mol de etanol**?",
        "**1. Quantos mol de etanol há em 0,59 L?**\nmassa = 590 mL × 0,78 g/mL ≈ **460 g**; n = 460 ÷ 46 = **10 mol**. Ou seja, 1 m³ de biogás substitui exatamente os 10 mol pedidos.\n\n**2. Quanto metano há em 1 m³ de biogás?**\nV(CH₄) = 70% de 1.000 L = **700 L**; n = 700 ÷ 22 ≈ **31,8 mol**.\n\n**3. Massa de metano:** 31,8 × 16 ≈ **509 g ≈ 510 g**. Resposta **C**.",
        {"A": "Não encontramos uma conta com os dados do enunciado que leve a 300 g. O valor correto é cerca de 509 g; 300 g corresponde a pouco mais da metade do metano contido em 1 m³ de biogás.",
         "B": "Não encontramos uma conta com os dados do enunciado que leve a 400 g. Ele também não corresponde à massa de etanol (cerca de 460 g) nem à de metano (cerca de 509 g).",
         "D": "590 é o número que aparece no volume de etanol (0,59 L = 590 mL), não uma massa de metano. Quem copia esse número sem fazer a conversão chega aqui.",
         "E": "720 g é o que sai esquecendo que só **70%** do biogás é metano: 1.000 L ÷ 22 × 16 ≈ 727 g."},
        "Ache primeiro a **equivalência** dada (1 m³ de biogás ↔ 0,59 L de etanol) em mol de etanol. Muitas vezes ela já corresponde à quantidade pedida, e o resto é converter volume de gás em massa.",
        [rec("biogas", "enunciado"), rec("biodigestor", "dica"), rec("desc133", "analise", "Descomplica"), rec("pol133", "E", "Poliedro"), rec("aprova", "correta", "Aprova Total")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Conversões entre volume de gás, mol e massa (metano e etanol)"),
         cl(QUI, "Energias Químicas no Cotidiano", "Biomassa", "Biogás de dejetos suínos substituindo etanol na geração de energia")],
        "**Objetivo:** encadear densidade, massa molar, volume molar e porcentagem em volume.\n\n**O que facilita:** a conta de etanol dá exatamente 10 mol, o que confirma o caminho.\n\n**O que dificulta:** são muitas conversões em sequência; esquecer os 70% leva a E. Conferimos em Python os valores de cada etapa e das alternativas D e E; não encontramos origem para A e B.\n\n**Dados do INEP:** H25 (caracterizar materiais ou substâncias, identificando etapas, rendimentos ou implicações biológicas, sociais, econômicas ou ambientais de sua obtenção ou produção); dificuldade muito alta (nota 752).",
        "Monte com a turma um \"mapa de conversões\" no quadro: L de etanol → g (densidade) → mol (massa molar); m³ de biogás → L de CH₄ (70%) → mol (volume molar) → g. Os alunos preenchem as setas com a operação certa.",
        "Biodigestores em granjas de suínos do Sul do Brasil transformam dejetos em biogás para gerar eletricidade e calor; além da energia, o processo reduz a emissão de metano para a atmosfera.",
        recp("biogas", "biodigestor"),
        (DESC.format(s=DS[133]), POL.format(n=133), APT)),
    "134": mc(
        "A **fitorremediação** usa plantas para limpar solos contaminados. A figura mostra cinco formas: **fitoestabilização** (imobiliza o poluente junto às raízes), **fitovolatilização** (passa o poluente para uma forma volátil, que vai para o ar), **fitodegradação** (enzimas degradam contaminantes **orgânicos**), **fitoestimulação** (estimula microrganismos que degradam contaminantes **orgânicos**) e **fitoextração** (as raízes absorvem o poluente e ele se acumula na parte aérea).\n\nA pergunta: qual método **retira** o mercúrio do local e impede que ele entre na cadeia alimentar?",
        "O mercúrio é um **metal**: não é degradado (não vira outra coisa menos tóxica) como um composto orgânico. Para tirá-lo do solo é preciso **removê-lo fisicamente**.\n\nNa **fitoextração**, plantas que acumulam o metal crescem no local, absorvem o mercúrio pelas raízes e o guardam na parte aérea. Depois, essa **biomassa é colhida e retirada** (e descartada de forma segura). O mercúrio sai da área e não fica disponível para animais que comeriam as plantas ali. Resposta **E**.",
        {"A": "Na fitoestabilização o mercúrio fica **imobilizado no solo**, junto às raízes: não é retirado da área e continua lá.",
         "B": "A fitovolatilização tira o mercúrio do solo, mas o lança no **ar**, de onde ele pode voltar ao ambiente (por chuva, por exemplo) e entrar na cadeia alimentar.",
         "C": "A fitodegradação vale para contaminantes **orgânicos**, que as enzimas conseguem quebrar. Mercúrio é um elemento químico e não pode ser \"degradado\".",
         "D": "A fitoestimulação estimula microrganismos que degradam contaminantes **orgânicos**; não remove metais."},
        "**Metal não se degrada**: só se imobiliza, se transfere ou se **retira**. Para tirar de vez do local, a planta tem de acumular o metal e depois ser colhida.",
        [rec("fitoextracao", "correta"), rec("hiperacumuladora", "analise"), rec("mercurio", "enunciado"), rec("fitotecnologia", "dica"), rec("desc134", "analise", "Descomplica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Tecnologias ambientais", "Fitorremediação de metais: fitoextração do mercúrio"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Mercúrio como metal não degradável e risco de entrada na cadeia alimentar")],
        "**Objetivo:** escolher a técnica de fitorremediação adequada a um contaminante metálico.\n\n**O que facilita:** o quadro define cada técnica; as definições de fitodegradação e fitoestimulação falam em contaminantes **orgânicos**.\n\n**O que dificulta:** a fitovolatilização parece \"tirar\" o mercúrio, mas só o transfere para o ar; e o aluno precisa perceber que mercúrio não é orgânico.\n\n**Dados do INEP:** H27 (avaliar propostas de intervenção no meio ambiente aplicando conhecimentos químicos, observando riscos ou benefícios); faixa de dificuldade \"impossível\" no item (nota 772).",
        "Dê a cada grupo um contaminante (mercúrio, chumbo, petróleo, pesticida) e peça que escolham a técnica de fitorremediação e justifiquem: ele é metal ou orgânico? Pode ser degradado? Para onde vai depois?",
        "A contaminação por mercúrio do garimpo em terras indígenas da Amazônia, como a Terra Yanomami, é tema de estudos da Fiocruz; o metal se acumula nos peixes e chega às pessoas pela alimentação.",
        recp("fitoextracao", "hiperacumuladora", "mercurio", "fiocruz_yanomami"),
        (DESC.format(s=DS[134]),)),
    "135": mc(
        "Para produzir **10 kg de alumínio** são necessários **50 kg de bauxita** (ou seja, 5 kg de bauxita por kg de alumínio). Em 2020, o Brasil vendeu **4,0 × 10⁵ toneladas** de latas e reciclou **97,4%** delas. Considere a lata como alumínio puro.\n\nA pergunta: quanta bauxita deixou de ser extraída graças à reciclagem?",
        "**1. Alumínio reciclado:** 0,974 × 4,0 × 10⁵ t ≈ **3,9 × 10⁵ t**.\n\n**2. Bauxita poupada:** cada tonelada de alumínio reciclado evita 5 t de bauxita (50 ÷ 10).\n3,9 × 10⁵ × 5 ≈ **1,95 × 10⁶ t**.\n\nO valor mais próximo é **1,9 × 10⁶ t**. Resposta **D**.",
        {"A": "1,0 × 10⁴ t é aproximadamente a massa de latas **não** recicladas (2,6% de 4,0 × 10⁵ t ≈ 1,04 × 10⁴ t). A pergunta é sobre a bauxita poupada pela parte reciclada.",
         "B": "3,9 × 10⁵ t é a massa de **alumínio** reciclado. Faltou converter em bauxita (multiplicar por 5).",
         "C": "Não encontramos uma conta com os dados que leve a 5,0 × 10⁵ t. O resultado correto é quase quatro vezes maior.",
         "E": "2,0 × 10⁷ t sai de multiplicar 4,0 × 10⁵ por **50** (usar os 50 kg de bauxita sem dividir pelos 10 kg de alumínio). A proporção certa é 5 para 1."},
        "Transforme a informação do texto numa **razão simples** antes de calcular: 50 kg de bauxita para 10 kg de alumínio = **5 para 1**.",
        [rec("alcicla", "correta"), rec("lata_al", "enunciado"), rec("ass135", "analise", "Plataforma Assaad"), rec("desc135", "B", "Descomplica"), rec("pol135", "E", "Poliedro")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Mineração e Metalurgia", "Bauxita poupada pela reciclagem de latas de alumínio"),
         cl(QUI, "Representação das transformações químicas", "Aspectos quantitativos das transformações químicas", "Proporção em massa bauxita : alumínio e porcentagem de reciclagem")],
        "**Objetivo:** aplicar porcentagem e proporção de massas a um contexto de reciclagem.\n\n**O que facilita:** as contas são simples (porcentagem e multiplicação por 5).\n\n**O que dificulta:** a notação científica e a ordem de grandeza das alternativas; parar no alumínio reciclado leva a B; usar 50 em vez de 5 leva a E. Conferimos em Python as origens de A, B e E; não achamos conta que leve a C.\n\n**Dados do INEP:** H26 (avaliar implicações sociais, ambientais e/ou econômicas na produção ou no consumo de recursos energéticos ou minerais, identificando transformações químicas ou de energia envolvidas nesses processos); dificuldade alta (nota 639).",
        "Proponha que os alunos estimem quantas latas a escola descarta por mês e calculem a bauxita poupada se todas fossem recicladas (uma lata tem cerca de 13 a 15 g). Discuta também a economia de energia da reciclagem.",
        "O Brasil está há anos entre os países com maiores índices de reciclagem de latas de alumínio, segundo a Abralatas; boa parte da coleta é feita por catadores e cooperativas.",
        recp("alcicla", "lata_al"),
        (DESC.format(s=DS[135]), ASS.format(n=135), POL.format(n=135))),
    "136": mc(
        "O olho humano enxerga, sem ajuda, objetos a partir de **100 micrômetros** (1 µm = 10⁻³ mm). Uma hemácia mede **0,007 mm**. O microscópio tem uma **ocular de 10×** e objetivas de **2×, 10×, 15×, 1,1× e 1,4×** (lentes I a V). A ampliação final é o **produto** ocular × objetiva.\n\nA pergunta: qual a objetiva de **menor ampliação** que ainda permite ver a hemácia?",
        "**1. Mesma unidade:** 0,007 mm = 0,007 × 1.000 µm = **7 µm**.\n\n**2. Ampliação mínima total:** a imagem precisa ter pelo menos 100 µm: 100 ÷ 7 ≈ **14,3 vezes**.\n\n**3. Objetiva mínima:** como a ocular já amplia 10×, a objetiva precisa ampliar pelo menos 14,3 ÷ 10 ≈ **1,43×**.\n\n**4. Escolher:** entre as objetivas, a menor que é ≥ 1,43 é a de **2×** (lente I): 10 × 2 = 20 vezes → imagem de 140 µm. Resposta **A**.",
        {"B": "A lente II (10×) também permite ver a hemácia (imagem de 700 µm), mas não é a de **menor** ampliação que funciona.",
         "C": "A lente III (15×) funciona, mas amplia mais do que o necessário; a pergunta pede a menor possível.",
         "D": "Com a lente IV: 10 × 1,1 = 11 vezes → imagem de 77 µm, menor que 100 µm. Não dá para ver.",
         "E": "Com a lente V: 10 × 1,4 = 14 vezes → imagem de 98 µm, ainda abaixo de 100 µm. É a armadilha: fica muito perto, mas não alcança."},
        "Converta tudo para a **mesma unidade** antes de dividir. Depois, \"menor que funciona\" = o menor valor que passa do mínimo calculado (cuidado com quem fica perto, mas abaixo).",
        [rec("microscopio", "correta"), rec("unid_comp", "dica"), rec("desc136", "analise", "Descomplica"), rec("qc136", "E", "QConcursos")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Ampliação mínima de microscópio: razão entre tamanho visível e tamanho real"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão entre milímetro e micrômetro")],
        "**Objetivo:** converter unidades e usar a ampliação como fator multiplicativo para escolher a menor opção viável.\n\n**O que facilita:** os números são simples.\n\n**O que dificulta:** a conversão mm → µm (definida no texto de forma pouco usual, 1 µm = 10⁻³ mm) e a lente V, que chega a 98 µm, quase no limite.\n\n**Dados do INEP:** H13 (avaliar o resultado de uma medição na construção de um argumento consistente); dificuldade alta (nota 831, na escala de Matemática).",
        "Se a escola tiver microscópio, mostre sangue em lâmina preparada com objetivas diferentes. Sem microscópio, peça que os alunos calculem o tamanho da imagem da hemácia com cada objetiva (77 µm, 98 µm, 140 µm...) e marquem numa tabela quais passam do limite de 100 µm.",
        "Exames de sangue (hemograma) contam e medem hemácias com aparelhos automáticos, mas a observação ao microscópio ainda é usada para confirmar alterações como anemias.",
        recp("microscopio", "unid_comp"),
        (DESC.format(s=DS[136]), QC.format(s="5eeceb0a-d8"))),
    "137": mc(
        "Um estudante fez 4 provas. Para calcular a média, somou as notas e dividiu, **por engano, por 5**. A média que ele obteve ficou **1 unidade menor** que a correta.\n\nA pergunta: qual é a média correta?",
        "Chame a soma das notas de **S**.\n- Média correta: S/4.\n- Média errada: S/5.\n\nA errada é 1 a menos: S/4 − S/5 = 1.\nCom denominador comum 20: 5S/20 − 4S/20 = 1 → S/20 = 1 → **S = 20**.\n\nMédia correta = 20 ÷ 4 = **5** (a errada foi 20 ÷ 5 = 4; diferença 1, confere). Resposta **B**.",
        {"A": "4 é a média **errada** (20 ÷ 5). A pergunta pede a correta.",
         "C": "6 seria a média correta mais 1, como se a diferença fosse somada à média certa em vez de subtraída da errada. Com média 6, a soma seria 24 e a média errada 4,8: diferença de 1,2, não 1.",
         "D": "19 não é uma média possível com essas condições. Ele fica a 1 da soma das notas (20), mas não encontramos uma conta específica que leve a esse valor.",
         "E": "21 também não satisfaz a condição: com média 21, a soma seria 84 e a média errada 16,8 (diferença 4,2). Não encontramos uma conta específica que leve a esse valor."},
        "Dê nome ao que você não sabe (**soma S**) e escreva a frase do enunciado como equação. Depois **confira** substituindo o valor encontrado.",
        [rec("media", "correta"), rec("ass137", "A", "Plataforma Assaad"), rec("desc137", "analise", "Descomplica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média aritmética com divisor errado"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação do 1º grau com frações: S/4 − S/5 = 1")],
        "**Objetivo:** modelar uma situação de média com uma equação do 1º grau.\n\n**O que facilita:** a equação é curta e os números são pequenos.\n\n**O que dificulta:** responder com a média errada (A) ou com a soma (próxima de D e E). Conferimos em Python as alternativas A e C; para D e E não encontramos origem.\n\n**Dados do INEP:** H28 (resolver situação-problema que envolva conhecimentos de estatística e probabilidade); dificuldade mediana (nota 710, na escala de Matemática).",
        "Peça que os alunos inventem quatro notas que somem 20 (por exemplo, 4, 5, 5, 6) e calculem as duas médias, conferindo a diferença de 1. Depois, desafie: se a diferença fosse 2, qual seria a média correta?",
        "Erros de divisor são comuns em planilhas: dividir pelo total de linhas em vez do número de dados preenchidos muda médias de notas, preços ou índices.",
        recp("media"),
        (DESC.format(s=DS[137]), ASS.format(n=137))),
    "138": mc(
        "Num teclado de telefone, cada tecla mostra o número e, nos toques seguintes, as letras dela (tecla 2: 2, A, B, C). A senha tem **2 algarismos distintos** seguidos de **3 letras diferentes**, nessa ordem. O funcionário só pode usar as teclas **1, 2, 5, 7 e 0** (e as letras delas).\n\nA pergunta: quantas senhas diferentes ele pode criar?",
        "**1. Letras disponíveis:** tecla 1 e tecla 0 não têm letras; tecla 2 = ABC (3); tecla 5 = JKL (3); tecla 7 = PQRS (4). Total: **10 letras**.\n\n**2. Algarismos:** 5 opções (1, 2, 5, 7, 0), distintos e em ordem: 5 × 4 = **20**.\n\n**3. Letras:** 3 diferentes, em ordem: 10 × 9 × 8 = **720**.\n\n**4. Princípio multiplicativo:** 20 × 720 = **14.400**. Resposta **B**.",
        {"A": "11.520 é igual a 16 × 720: as letras (720) estão certas, mas só 16 combinações de algarismos. Não identificamos uma regra do enunciado que leve a 16; com 5 algarismos e sem repetição são 5 × 4 = 20.",
         "C": "18.000 = 25 × 720: conta os algarismos **com repetição** (5 × 5). O enunciado exige algarismos distintos.",
         "D": "312.000 = 20 × 26 × 25 × 24: usa as **26 letras** do alfabeto. Só as letras das teclas permitidas (10) podem ser usadas.",
         "E": "390.000 = 25 × 26 × 25 × 24: comete os dois erros (algarismos com repetição e 26 letras)."},
        "Antes de multiplicar, **conte exatamente** quantos elementos estão disponíveis em cada posição (aqui: 5 algarismos e 10 letras) e observe se pode repetir.",
        [rec("pfc", "correta"), rec("combinatoria", "dica"), rec("desc138", "analise", "Descomplica"), rec("pol138", "D", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Senha com algarismos e letras distintos: princípio multiplicativo")],
        "**Objetivo:** aplicar o princípio fundamental da contagem com restrições (distintos, conjunto limitado de símbolos).\n\n**O que facilita:** o método é direto depois de contar as letras.\n\n**O que dificulta:** ler a figura para contar só as letras das teclas permitidas (e notar que 1 e 0 não têm letras). Conferimos em Python os produtos das alternativas C, D e E; para A (16 × 720) não encontramos de onde viria o 16.\n\n**Dados do INEP:** H3 (resolver situação-problema envolvendo conhecimentos numéricos); dificuldade alta (nota 766, na escala de Matemática).",
        "Peça que os alunos montem o \"esqueleto\" da senha com 5 tracinhos e escrevam embaixo de cada um quantas opções existem. Depois mudem as regras (pode repetir? pode usar todas as teclas?) e vejam como o total muda.",
        "Senhas com mais tipos de caracteres e mais posições aumentam muito o número de combinações, o que dificulta ataques de tentativa e erro; por isso serviços pedem letras, números e símbolos.",
        recp("pfc", "combinatoria"),
        (DESC.format(s=DS[138]), POL.format(n=138))),
    "139": mc(
        "Um enfeite usa **2 unidades do componente X** e **1 do componente Y**. Preços: loja I (X = R$ 3,00; Y = R$ 1,00); loja II (X = R$ 2,00; Y = R$ 4,00). O artesão compra tudo numa loja só e escolhe a de menor custo por enfeite.\n\nA pergunta: em qual loja ele compra e por quê?",
        "Calcule o custo de **um enfeite** em cada loja:\n- Loja I: 2 × 3,00 + 1 × 1,00 = **R$ 7,00**.\n- Loja II: 2 × 2,00 + 1 × 4,00 = **R$ 8,00**.\n\nA loja I é mais barata, com R$ 7,00 por enfeite. Resposta **A**.",
        {"B": "R$ 4,00 é a soma de **uma** unidade de cada componente na loja I (3 + 1). O enfeite leva duas unidades de X.",
         "C": "R$ 6,00 é a soma de uma unidade de cada componente na loja II (2 + 4). Além de errar a quantidade, a loja II não é a mais barata.",
         "D": "A loja I tem o componente mais barato (Y a R$ 1,00), mas a decisão deve ser pelo **custo total** do enfeite, não por um preço isolado.",
         "E": "X é mais barato na loja II, mas Y é muito mais caro lá. Somando tudo, a loja II fica R$ 1,00 mais cara por enfeite."},
        "Compare **o custo do produto completo**, multiplicando cada preço pela quantidade usada. Preço unitário isolado engana.",
        [rec("desc139", "analise", "Descomplica"), rec("pol139", "E", "Poliedro"), rec("porcentagem", "dica")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Custo total com quantidades diferentes de cada item"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de tabela de preços para tomada de decisão")],
        "**Objetivo:** comparar custos totais a partir de uma tabela de preços.\n\n**O que facilita:** contas de uma linha.\n\n**O que dificulta:** as alternativas D e E trazem argumentos que parecem razoáveis (menor preço anunciado, componente mais usado mais barato), mas não substituem a conta. Foi uma das questões mais fáceis de Matemática.\n\n**Dados do INEP:** H26 (analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos); dificuldade fácil (nota 565, na escala de Matemática).",
        "Traga folhetos de dois mercados e uma \"receita\" (por exemplo, 2 kg de arroz e 1 kg de feijão). Os alunos descobrem onde a compra completa sai mais barata e discutem por que a promoção de um item só pode enganar.",
        "Aplicativos de comparação de preços ajudam o consumidor, mas a comparação só vale para a lista completa de compras, como na questão.",
        recp("porcentagem"),
        (DESC.format(s=DS[139]), POL.format(n=139))),
    "140": mc(
        "Numa maratona de 200 questões, o conceito depende da porcentagem P de acertos: insatisfatório (P < 50), regular (50 ≤ P < 60), bom (60 ≤ P < 75), muito bom (75 ≤ P < 90), excelente (90 ≤ P ≤ 100). **João acertou 75%**. **Felipe acertou 30% a menos que a quantidade de questões que João acertou.**\n\nA pergunta: quais os conceitos de João e Felipe?",
        "**João:** 75% está na faixa **75 ≤ P < 90** → **muito bom** (o 75 entra nessa faixa, não em \"bom\"). Ele acertou 0,75 × 200 = **150 questões**.\n\n**Felipe:** 30% a menos que **150** (a quantidade de João): 150 − 0,30 × 150 = 150 − 45 = **105 questões**.\nEm porcentagem: 105 ÷ 200 = **52,5%** → faixa 50 ≤ P < 60 → **regular**.\n\nResposta **B**.",
        {"A": "\"Bom\" para Felipe aparece quando se subtraem **30 questões** em vez de 30%: 150 − 30 = 120 acertos = 60%, que já é \"bom\".",
         "C": "\"Insatisfatório\" sai de subtrair **30 pontos percentuais**: 75% − 30% = 45%. Mas o texto fala em 30% **da quantidade** de João (30% de 150).",
         "D": "Classifica João como \"bom\". Com 75% ele está no limite inferior de \"muito bom\" (75 ≤ P < 90), não em \"bom\" (que vai até menos de 75).",
         "E": "Comete os dois erros: João como \"bom\" e Felipe com 45% (75 − 30)."},
        "\"**30% a menos que X**\" = X × 0,7. Não é o mesmo que tirar 30 unidades nem 30 pontos percentuais. E confira os sinais ≤ e < nos limites das faixas.",
        [rec("porcentagem", "correta"), rec("ponto_perc", "C"), rec("ass140", "analise", "Plataforma Assaad"), rec("desc140", "correta", "Descomplica"), rec("pol140", "D", "Poliedro")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Redução percentual sobre uma quantidade × pontos percentuais"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Classificação em faixas com limites ≤ e <")],
        "**Objetivo:** aplicar uma redução percentual sobre a quantidade correta e classificar em faixas.\n\n**O que facilita:** os números são redondos.\n\n**O que dificulta:** a expressão \"30% a menos que a quantidade\" separa quem calcula 30% de 150 (certo) de quem subtrai 30 pontos percentuais (C) ou 30 questões (A). O limite \"75\" também confunde (D e E). Conferimos em Python as origens de A e C.\n\n**Dados do INEP:** H4 (avaliar a razoabilidade de um resultado numérico na construção de argumentos sobre afirmações quantitativas); dificuldade mediana (nota 708, na escala de Matemática).",
        "Escreva no quadro três frases: \"30% a menos que 150\", \"30 a menos que 150\" e \"30 pontos percentuais a menos que 75%\". Os alunos calculam as três e veem que dão resultados diferentes. Use manchetes de jornal com \"pontos percentuais\" como exemplo real.",
        "Notícias sobre juros, inflação e desemprego usam com frequência \"pontos percentuais\"; confundir com \"por cento\" muda completamente a interpretação dos números.",
        recp("porcentagem", "ponto_perc"),
        (DESC.format(s=DS[140]), ASS.format(n=140), POL.format(n=140))),
}

if __name__ == "__main__":
    salvar(PROVA, F)

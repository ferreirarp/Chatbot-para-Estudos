#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 131 a 140 (a 138 foi anulada)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/segundo-dia/{s}/"
OBJ = "https://curso-objetivo.br/vestibular/resolucao_comentada/enem/2021/2dia/enem2021_2dia.pdf"
ANGLO = "https://angloresolve.plurall.net/hotsite/anglo_answer/answered_questions/9062028/0/0/0/resolucao.pdf"

# Endereços que apareceram nas buscas desta sessão
SLUG = {
    131: "de-acordo-com-o-eletrocardiograma-apresentado-qual-foi-o-numero-de-batimentos-cardiacos-por-minuto",
    132: "essa-e-uma-doenca-hereditaria-de-carater",
    133: "essa-bateria-e-adequada-para-o-funcionamento-de-qual-dispositivo-eletronico",
    134: "e-necessario-correcao-da-medida-instrumento-pois-um-aumento-na-temperatura-promove-oa",
    135: "um-exemplo-desse-polimero-e-representado-pela-estrutura",
    136: "potencia-p7-escrita-na-forma-apb-e-b-sao-inteiros-positivos-e",
    137: "projecao-ortogonal-sobre-o-plano-solo-trajeto-percorrido-por-esse-visitante-e-representada-p",
    138: "qual-expressao-determina-quantidade-de-paineis-diferentes-que-cbf-podera-montar",
    139: "com-base-nessas-informacoes-gerencia-decidiu-incluir-no-cardapio-o-lanche-de-tipo",
    140: "nas-condicoes-apresentadas-os-representantes-desse-supermercado-avaliam-que-receberao-no-ano-segui",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} da prova azul do 2º dia do ENEM 2021 (Descomplica)", DESC.format(s=s), "comentario")
for n in (132, 133):
    novo(f"ass{n}", f"Questão {n}, caderno azul do ENEM 2021, dia 2 (Plataforma Assaad)",
         f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2021-dia-2/", "comentario")
novo("obj21", "Resolução comentada do 2º dia do ENEM 2021 (Curso Objetivo)", OBJ, "comentario")
novo("anglo21b", "Resolução comentada do ENEM 2021, 2º dia (Anglo Resolve)", ANGLO, "comentario")
novo("pmc_lal", "Lysosomal Acid Lipase Deficiency: Report of Five Cases across the Age Spectrum (PMC, em inglês)",
     "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5828415/", "artigo")
novo("agatha_dilat", "Dilatação: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/termologia/dilatacao.php", "comentario")
novo("ufrgs_polcond", "Polímeros condutores eletrônicos (LAPOL, UFRGS)", "https://www.ufrgs.br/lapol/?p=472", "artigo")
novo("agatha_polimeros", "Polímeros: questões do ENEM (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/quimica-2/organica/polimeros.php", "comentario")
novo("tm_aurea", "O que é e como calcular a proporção áurea (Toda Matéria)",
     "https://www.todamateria.com.br/o-que-e-e-como-calcular-a-proporcao-aurea/", "artigo")
novo("agatha_proj", "Projeção ortogonal: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/espacial/projecao-ortogonal.php", "comentario")
novo("profez137", "O Atomium: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/matematica/o-atomium-representado-na-imagem-e-um-dos-principais-pontos-turisticos-de-bruxelas-ele-foi-2", "comentario")
novo("nsc138", "Enem 2021: questão sobre a Copa do Brasil que cita o Criciúma é anulada (NSC Total)",
     "https://www.nsctotal.com.br/noticias/enem-2021-questao-sobre-a-copa-do-brasil-que-cita-o-criciuma-e-anulada", "artigo")
novo("est138", "Enem 2021 tem questão do segundo dia de prova anulada (Estratégia Vestibulares)",
     "https://vestibulares.estrategia.com/portal/noticias/enem-2021-questao-segundo-dia-de-prova-anulada", "artigo")
novo("bde138", "A questão dos times: matemática no Enem 2021 (Blog do Enem)",
     "https://blogdoenem.com.br/a-questao-dos-times-matematica-enem-2021/", "artigo")
novo("ufrgs_tri", "Avaliar e TRI: material do PIBID Matemática (UFRGS)",
     "https://www.ufrgs.br/pibid-mat2020/wp-content/uploads/2022/03/13_avaliar_e_tri_terceiro_ano_EM_final.pdf", "apostila")


def fontes(n, *extra):
    return (DESC.format(s=SLUG[n]),) + extra


F = {
    "131": mc(
        "O eletrocardiograma (ECG) registra os sinais elétricos do coração ao longo do tempo. No gráfico, cada quadradinho da malha corresponde a **0,2 s** na horizontal, e os picos altos (um por batimento) aparecem a intervalos regulares.\n\nA pergunta: quantos batimentos por minuto teve o paciente?",
        "**1. Período:** entre dois picos consecutivos há **5 quadradinhos** de 0,2 s: T = 5 × 0,2 = **1,0 s** por batimento.\n\n**2. Frequência:** 1 batimento por segundo × 60 s = **60 batimentos por minuto**. Resposta **B**.",
        {"A": "30 bpm corresponderia a um batimento a cada 2 s, ou seja, 10 quadradinhos: é o que se obtém medindo a distância entre picos **alternados** (pulando um batimento).",
         "C": "100 bpm exigiria um intervalo de 0,6 s (3 quadradinhos). Não identificamos um erro comum de leitura que leve exatamente a esse valor; o gráfico mostra 5 quadradinhos entre picos.",
         "D": "120 bpm sai de ler cada quadradinho como **0,1 s**: 5 × 0,1 = 0,5 s por batimento → 120 por minuto.",
         "E": "180 bpm exigiria um batimento a cada 0,33 s, menos de 2 quadradinhos; não bate com o gráfico nem com um paciente saudável em repouso."},
        "Frequência = 1/período. Meça o período entre **dois picos seguidos** e converta para minuto (× 60).",
        [rec("desc131", "correta", "Descomplica"), rec("obj21", "analise", "Curso Objetivo")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Frequência cardíaca a partir do período no eletrocardiograma"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de escala em gráfico periódico")],
        "**Objetivo:** extrair período e frequência de um gráfico periódico.\n\n**O que facilita:** a escala (0,2 s) está indicada no gráfico.\n\n**O que dificulta:** contar os quadradinhos com cuidado e lembrar de converter segundos em minutos. Ler o quadrado como 0,1 s leva a 120 (D, conferido).\n\n**Dados do INEP:** H1 (reconhecer características ou propriedades de fenômenos ondulatórios ou oscilatórios); mediana.",
        "Peça que os alunos meçam o próprio pulso por 15 s e multipliquem por 4. Depois, com um ECG impresso (ou imagem), calculem a frequência pelo intervalo entre picos e comparem.",
        "Relógios e pulseiras inteligentes estimam a frequência cardíaca e alguns já fazem um ECG simplificado de uma derivação, usando o mesmo princípio de medir o intervalo entre batimentos.",
        recp("desc131", "obj21"),
        fontes(131, OBJ)),
    "132": mc(
        "A **deficiência de lipase ácida lisossômica** é hereditária e ligada a um gene do cromossomo 10. Os pais podem não saber que são portadores até nascer o primeiro filho afetado. Quando os dois pais são portadores, há **uma chance em quatro** de o bebê nascer com a doença.\n\nA pergunta: qual é o caráter da doença?",
        "Duas pistas:\n- **Pais sem a doença têm filho doente**: os pais carregam um alelo \"escondido\", que não se manifesta neles.\n- **1 em 4**: é o resultado clássico do cruzamento **Aa × Aa**, que dá 1 AA : 2 Aa : 1 **aa**. Só o aa (25%) manifesta a doença.\n\nIsso caracteriza herança **recessiva** (autossômica, pois o gene está no cromossomo 10). Resposta **A**.",
        {"B": "Se fosse dominante, quem tem o alelo manifestaria a doença; os pais portadores seriam doentes, e não \"descobririam\" só com o filho.",
         "C": "Na codominância o heterozigoto mostra as duas características ao mesmo tempo; o texto descreve portadores sem a doença.",
         "D": "Herança poligênica envolve vários genes somando efeitos (como altura e cor da pele) e não produz a proporção simples de 1 em 4.",
         "E": "Polialelia é a existência de mais de dois alelos para um gene (como no sistema ABO); o texto não traz essa informação."},
        "Pais normais + filho afetado + 1/4 = **recessiva** (Aa × Aa).",
        [rec("desc132", "correta", "Descomplica"), rec("ass132", "analise", "Plataforma Assaad"), rec("pmc_lal", "dica", "PMC")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Herança autossômica recessiva: proporção 1/4 no cruzamento Aa × Aa"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Aconselhamento genético", "Pais portadores e risco de filho afetado")],
        "**Objetivo:** identificar o padrão de herança por pais portadores e proporção 1/4.\n\n**O que facilita:** é o exemplo de manual da primeira lei de Mendel.\n\n**O que dificulta:** pouco; o nome da doença e a referência em inglês podem intimidar.\n\n**Dados do INEP:** H13 (reconhecer mecanismos de transmissão da vida); fácil.",
        "Use moedas: cada aluno joga duas moedas (cara = A, coroa = a), representando os gametas de dois pais Aa. A turma soma os resultados e vê aparecer a proporção de cerca de 1/4 de aa.",
        "Doenças recessivas raras são mais frequentes em populações com muitos casamentos entre parentes; o teste do pezinho ampliado e o aconselhamento genético ajudam no diagnóstico precoce.",
        recp("desc132", "ass132", "pmc_lal"),
        fontes(132, "https://plataformaassaad.com.br/questao-132-caderno-azul-do-enem-2021-dia-2/")),
    "133": mc(
        "Um quadro dá a força eletromotriz (fem) necessária a cinco aparelhos: I relógio de parede (1,2 a 1,5 V); II celular (3,5 a 3,8 V); III câmera digital (7,5 a 7,8 V); IV carrinho de controle remoto (10,5 a 10,9 V); V notebook (19,5 a 20,0 V). Uma bateria é feita com **três pilhas de lítio-iodo em série**, nas condições-padrão:\n- I₂ + 2 e⁻ → 2 I⁻ E° = +0,54 V\n- Li⁺ + e⁻ → Li E° = −3,05 V\n\nA pergunta: para qual aparelho a bateria serve?",
        "**1. Uma pilha:** o iodo (maior E°) sofre redução e o lítio oxida. ΔE° = E°(cátodo) − E°(ânodo) = 0,54 − (−3,05) = **3,59 V**.\n\n**2. Três em série:** as fem se somam: 3 × 3,59 = **10,77 V**.\n\n**3.** 10,77 V está na faixa de 10,5 a 10,9 V: **carrinho de controle remoto (IV)**. Resposta **D**.",
        {"A": "A faixa de 1,2–1,5 V só seria alcançada **dividindo** a fem de uma pilha por 3 (3,59 ÷ 3 ≈ 1,2 V), como se a associação em série dividisse a tensão.",
         "B": "3,59 V é a fem de **uma** pilha só, que cai na faixa do celular. A bateria tem três pilhas em série.",
         "C": "7,5–7,8 V sai de **somar** os potenciais com o sinal errado: |0,54 + (−3,05)| = 2,51 V por pilha; × 3 = 7,53 V.",
         "E": "19,5–20 V sai de **multiplicar o potencial do lítio por 2** para igualar os elétrons: (0,54 + 2 × 3,05) × 3 ≈ 19,9 V. Potencial de redução não se multiplica pelo coeficiente da equação."},
        "ΔE° = E°(maior) − E°(menor). Pilhas em série **somam** as fem. Nunca multiplique E° pelo coeficiente da semirreação.",
        [rec("desc133", "correta", "Descomplica"), rec("ass133", "analise", "Plataforma Assaad"), rec("anglo21b", "dica", "Anglo Resolve")],
        [cl(QUI, "Transformações Químicas e Energia", "Potenciais padrão de redução", "Fem de pilha lítio-iodo a partir de E°"),
         cl(QUI, "Transformações Químicas e Energia", "Pilha", "Associação de pilhas em série"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Geradores em série somam força eletromotriz")],
        "**Objetivo:** calcular a ddp de uma pilha e de uma associação em série.\n\n**O que facilita:** a conta é curta e o quadro de faixas é claro.\n\n**O que dificulta:** erros clássicos de sinal ou de multiplicar E° pelo coeficiente; as faixas de C e E correspondem exatamente a esses erros (contas conferidas).\n\n**Dados do INEP:** H5 (dimensionar circuitos ou dispositivos elétricos de uso cotidiano); difícil.",
        "Peça que os alunos calculem a fem de pilhas Zn/Cu, Li/I₂ e Li/MnO₂ (com uma tabela de potenciais) e quantas de cada seriam necessárias para 9 V. Discuta por que pilhas de lítio são usadas em marca-passos (a pilha lítio-iodo é a clássica desses aparelhos).",
        "Baterias de lítio (de íons de lítio, em geral) dominam celulares, notebooks e carros elétricos; o Brasil tem reservas de lítio no Vale do Jequitinhonha (MG), em exploração crescente.",
        recp("desc133", "ass133", "anglo21b"),
        fontes(133, "https://plataformaassaad.com.br/questao-133-caderno-azul-do-enem-2021-dia-2/", ANGLO)),
    "134": mc(
        "O **alcoolômetro Gay-Lussac** mede o teor de álcool (% em volume, °GL) em misturas de água e álcool. Ele funciona como um densímetro (flutua mais ou menos conforme a densidade) e é **aferido a 20 °C**. Uma tabela mostra que, por exemplo, uma leitura de 35 °GL a 25 °C corresponde a 33,0 °GL reais.\n\nA pergunta: por que é preciso corrigir a medida quando a temperatura sobe?",
        "Ao aquecer, água e álcool **se dilatam**: o volume aumenta e a **densidade diminui**. Como o alcoolômetro \"lê\" o teor de álcool pela densidade (quanto menos densa, mais álcool ele indica), a mistura aquecida parece ter mais álcool do que tem.\n\nPor isso a tabela **reduz** o valor lido em temperaturas acima de 20 °C. A causa é a **mudança de volume por dilatação**. Resposta **C**.",
        {"A": "A autoionização da água é minúscula e não altera de forma perceptível a densidade da mistura.",
         "B": "Com o aumento de temperatura, a densidade **diminui** (o volume aumenta e a massa é a mesma).",
         "D": "A quantidade de álcool na amostra não muda durante a medida; o que muda é o volume ocupado, e com ele a densidade.",
         "E": "Aquecer alguns graus não muda as propriedades **químicas** da mistura; o efeito é físico (dilatação)."},
        "Densímetro + temperatura diferente da calibração = erro por **dilatação** (densidade muda com o volume).",
        [rec("desc134", "correta", "Descomplica"), rec("agatha_dilat", "analise", "Projeto Agatha"), rec("anglo21b", "dica", "Anglo Resolve")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Dilatação térmica", "Dilatação de líquidos e correção do alcoolômetro"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Empuxo", "Densímetro baseado no princípio de Arquimedes")],
        "**Objetivo:** relacionar temperatura, dilatação e densidade num instrumento de medida.\n\n**O que facilita:** o texto cita o princípio de Arquimedes e a aferição a 20 °C.\n\n**O que dificulta:** B tem o sentido invertido e atrai quem não pensa na relação densidade = massa/volume.\n\n**Dados do INEP:** H6 (relacionar informações para compreender manuais de instalação ou utilização de aparelhos); mediana.",
        "Construa um densímetro com canudo e massinha. Teste em água fria e morna, marcando o nível. Depois peça que os alunos usem a tabela da questão para corrigir leituras.",
        "Postos de combustível são obrigados a ter densímetro na bomba de etanol; a fiscalização da ANP compara a leitura com tabelas de correção por temperatura para detectar etanol adulterado com água.",
        recp("desc134", "agatha_dilat", "anglo21b"),
        fontes(134, ANGLO)),
    "135": mc(
        "O Nobel de Química de 2000 premiou os **polímeros condutores**. Uma propriedade-chave desses materiais é ter **ligações duplas conjugadas** (alternadas com simples) **ao longo da cadeia principal**.\n\nAs alternativas mostram cinco polímeros: A) cadeia saturada com anel benzênico lateral (poliestireno); B) cadeia com grupo C=O; C) –CH₂–CH=CH–CH₂– (uma dupla a cada quatro carbonos); D) –CH=CH– repetido (duplas e simples alternadas); E) cadeia com uma dupla isolada e grupo éster lateral.\n\nA pergunta: qual é um exemplo de polímero condutor?",
        "Ligações duplas **conjugadas** são duplas separadas por **uma** ligação simples: C=C–C=C–C=C… Elas permitem que elétrons se espalhem por toda a cadeia (elétrons deslocalizados), o que torna possível conduzir eletricidade.\n\nA estrutura **D**, –(CH=CH)ₙ–, é o **poliacetileno**: duplas e simples se alternam por toda a cadeia principal. Resposta **D**.",
        {"A": "O poliestireno tem duplas conjugadas só no **anel lateral**; a cadeia principal é saturada.",
         "B": "A dupla é C=O, uma por unidade, separada por carbonos saturados: não há conjugação ao longo da cadeia.",
         "C": "Há uma dupla a cada quatro carbonos, separada por **dois** carbonos saturados (–CH₂–CH₂–): as duplas ficam isoladas, não conjugadas (é o polibutadieno, base de borrachas).",
         "E": "A dupla da cadeia é isolada por um carbono saturado (quaternário); o grupo éster lateral não cria conjugação na cadeia principal."},
        "Conjugação = **dupla, simples, dupla, simples...** sem carbono saturado no meio.",
        [rec("desc135", "correta", "Descomplica"), rec("ufrgs_polcond", "analise", "LAPOL / UFRGS"), rec("obj21", "dica", "Curso Objetivo")],
        [cl(QUI, "Compostos de Carbono", "Noções básicas sobre polímeros", "Polímeros condutores: poliacetileno e duplas conjugadas"),
         cl(QUI, "Materiais, suas propriedades e usos", "Relação entre estruturas, propriedade e aplicação das substâncias", "Elétrons deslocalizados e condutividade")],
        "**Objetivo:** reconhecer duplas conjugadas na cadeia principal de um polímero.\n\n**O que facilita:** o texto define a propriedade-chave.\n\n**O que dificulta:** C também tem duplas na cadeia e atrai quem não verifica se estão alternadas; A tem anel aromático (conjugado, mas fora da cadeia principal).\n\n**Dados do INEP:** H18 (relacionar propriedades físicas, químicas ou biológicas de produtos com seus usos); mediana.",
        "Desenhe as cinco estruturas no quadro e peça que os alunos marquem, em cada uma, a sequência de ligações ao longo da cadeia (s, d, s, d...). Só uma tem alternância perfeita. Relacione com o grafite (conduz) e o diamante (não conduz).",
        "Polímeros condutores e semicondutores orgânicos estão em telas OLED de celulares e TVs e em células solares orgânicas flexíveis.",
        recp("desc135", "ufrgs_polcond", "agatha_polimeros"),
        fontes(135, OBJ)),
    "136": mc(
        "O número de ouro φ é a solução positiva de **φ² = φ + 1**. As potências de φ podem ser escritas como aφ + b, com a e b inteiros positivos. O quadro mostra: φ² = φ + 1; φ³ = 2φ + 1; φ⁴ = 3φ + 2; φ⁵ = 5φ + 3; φ⁶ = 8φ + 5.\n\nA pergunta: quanto vale φ⁷ nessa forma?",
        "Multiplique φ⁶ por φ e troque φ² por φ + 1:\n\nφ⁷ = φ · φ⁶ = φ(8φ + 5) = 8φ² + 5φ = 8(φ + 1) + 5φ = **13φ + 8**.\n\nAtalho: os coeficientes formam a **sequência de Fibonacci** (1, 1, 2, 3, 5, 8, 13…): cada potência é a soma das duas anteriores, φ⁷ = φ⁶ + φ⁵ = (8 + 5)φ + (5 + 3). Resposta **E**.",
        {"A": "5φ + 3 é φ⁵, que já está no quadro. A questão pede φ⁷.",
         "B": "7φ + 2 não segue o padrão do quadro; parece usar o expoente 7 como coeficiente. Não encontramos uma conta comum que leve exatamente a esse resultado.",
         "C": "9φ + 6 sai de somar φ⁶ com **φ²** em vez de φ⁵: (8φ + 5) + (φ + 1) = 9φ + 6.",
         "D": "11φ + 7 sai de somar φ⁶ com **φ⁴** em vez de φ⁵: (8φ + 5) + (3φ + 2) = 11φ + 7."},
        "Use φ² = φ + 1 para \"descer\" o grau. Ou repare: cada linha do quadro é a **soma das duas anteriores** (Fibonacci).",
        [rec("desc136", "correta", "Descomplica"), rec("tm_aurea", "analise", "Toda Matéria")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Potências do número de ouro e a sequência de Fibonacci"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Uso de φ² = φ + 1 para reduzir potências")],
        "**Objetivo:** perceber um padrão algébrico e estendê-lo.\n\n**O que facilita:** o quadro dá cinco termos; o padrão de Fibonacci é visível.\n\n**O que dificulta:** quem não usa a relação φ² = φ + 1 tenta calcular φ numericamente e se perde. Somar as potências erradas leva a C e D (contas conferidas).\n\n**Dados do INEP:** H2 (identificar padrões numéricos ou princípios de contagem); mediana.",
        "Mostre a espiral de Fibonacci e peça que os alunos calculem as razões 13/8, 21/13, 34/21… e vejam que se aproximam de 1,618 (φ). Depois deduzam φ⁷ pelas duas vias da resolução.",
        "A proporção áurea aparece em discussões sobre arte, arquitetura e natureza (girassóis, pinhas), mas muitas dessas afirmações são exageradas; é um bom tema para separar matemática de mito.",
        recp("desc136", "tm_aurea"),
        fontes(136)),
    "137": mc(
        "O **Atomium** (Bruxelas) é um cubo gigante apoiado sobre **um vértice**, com a diagonal do cubo que passa por esse vértice **perpendicular ao chão**. Há esferas nos 8 vértices e no centro; tubos ligam as esferas pelas **arestas** e pelas **diagonais do cubo** (que passam pelo centro). Um visitante percorre todas as arestas e todas as diagonais.\n\nA pergunta: qual é a projeção ortogonal desse trajeto no chão (vista de cima)?",
        "Olhe o cubo **exatamente de cima**, ao longo da diagonal vertical:\n- O vértice de baixo, o de cima e o centro ficam **um sobre o outro**: projetam-se no **mesmo ponto**, o centro do desenho.\n- Os outros 6 vértices formam, vistos de cima, um **hexágono regular**.\n- As 12 arestas: 6 viram os **lados do hexágono**; as outras 6 ligam o vértice de cima ou o de baixo aos vértices vizinhos e aparecem como **segmentos do centro até cada vértice** do hexágono.\n- As 3 diagonais inclinadas passam pelo centro e ligam vértices opostos do hexágono (coincidem com esses segmentos); a diagonal vertical vira um ponto.\n\nResultado: **hexágono regular com os 6 \"raios\" ligando o centro aos vértices**. Resposta **E**.",
        {"A": "Mistura um contorno de hexágono incompleto com vários segmentos cruzados que não correspondem a nenhuma aresta ou diagonal vista de cima.",
         "B": "Um quadrado (losango) com as diagonais é a projeção de uma **pirâmide** ou de um octaedro visto de cima, não do cubo apoiado num vértice.",
         "C": "Um retângulo com diagonais e uma linha vertical lembra a vista **de frente** de um cubo apoiado numa face, não a vista de cima do Atomium.",
         "D": "Um retângulo dividido ao meio também corresponde a vistas frontais ou laterais, e não mostra as diagonais."},
        "Cubo visto ao longo da **diagonal maior** → **hexágono regular** com o centro ligado aos seis vértices.",
        [rec("desc137", "correta", "Descomplica"), rec("agatha_proj", "analise", "Projeto Agatha"), rec("profez137", "B", "Profez")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Projeção ortogonal de um cubo ao longo da diagonal"),
         cl(MAT, "Conhecimentos geométricos", "simetrias de figuras planas ou espaciais", "Simetria de ordem 3 do cubo em torno da diagonal")],
        "**Objetivo:** visualizar a projeção de um sólido numa posição não usual.\n\n**O que facilita:** a foto ajuda a imaginar a estrutura.\n\n**O que dificulta:** é preciso girar mentalmente o cubo; o cubo \"em pé num vértice\" é pouco trabalhado. Pelos dados do INEP, foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H6 (interpretar a localização e a movimentação de pessoas/objetos no espaço tridimensional e sua representação no espaço bidimensional); nível \"impossível\" (nota 1120).\n\n(Questão resolvida pela imagem; o gabarito E é confirmado pelo Descomplica e pelo Projeto Agatha.)",
        "Monte um cubo com palitos e massinha (vértices) e segure-o pelo vértice, com a diagonal na vertical. Ilumine de cima com a lanterna do celular e observe a sombra no chão: aparece o hexágono.",
        "O Atomium foi construído para a Expo 58 e representa a estrutura de um cristal de ferro; hoje é museu e cartão-postal de Bruxelas.",
        recp("desc137", "agatha_proj", "profez137"),
        fontes(137)),
    "138": mc(
        "Até 2018, a Copa do Brasil teve 30 edições e 15 clubes campeões (a figura mostra os títulos de cada um: Cruzeiro 6, Grêmio 5, Corinthians 3, Flamengo 3, Palmeiras 3 e um título para Internacional, Criciúma, Vasco, Atlético Mineiro, Santos, Fluminense, Sport, Paulista, Santo André e Juventude). A CBF montaria um painel com **6 linhas de 5 placas** (uma placa por edição, com time, brasão e ano): 1ª linha só gaúchos, 2ª só cariocas, 3ª só mineiros, 4ª só paulistas, e as duas últimas sem restrição.\n\nA pergunta: qual expressão dá o número de painéis diferentes?\n\n**Atenção: esta questão foi ANULADA pelo INEP.**",
        "A questão foi **anulada** e não tem gabarito oficial. Segundo noticiaram a NSC Total e o Estratégia Vestibulares, o Inep informou que **nenhuma alternativa estava correta**.\n\nVale refazer a contagem, porque o raciocínio é bom treino. As placas são todas diferentes (cada uma tem um ano), então a ordem importa (arranjos):\n- **Gaúchos**: Grêmio 5 + Inter 1 + Juventude 1 = 7 placas para 5 lugares: 7!/2!.\n- **Cariocas**: Flamengo 3 + Vasco 1 + Fluminense 1 = 5 placas para 5 lugares: 5!.\n- **Mineiros**: Cruzeiro 6 + Atlético 1 = 7 placas para 5 lugares: 7!/2!.\n- **Paulistas**: 3 + 3 + 1 + 1 + 1 = 9 placas para 5 lugares: 9!/4!.\n- **Duas últimas linhas**: sobram 10 placas para 10 lugares: 10!.\n\nTotal (pela nossa conta): **7!/2! · 5! · 7!/2! · 9!/4! · 10!**. Nenhuma das cinco expressões é igual a essa; a que mais se aproxima é a E, que traz 9!/3! no lugar do primeiro fator 7!/2!. Essa comparação é nossa, não um gabarito.",
        {"A": "Os fatores 5!/3! e 7!/6! não correspondem à contagem de cariocas (5 placas em 5 lugares = 5!) nem de mineiros (7 placas em 5 lugares = 7!/2!).",
         "B": "Usa permutações de todas as placas de cada grupo (7!, 5!, 7!, 9!) como se todas coubessem nas 5 posições da linha; sobrariam placas fora do painel.",
         "C": "30! contaria todas as ordens das 30 placas sem respeitar as restrições das quatro primeiras linhas.",
         "D": "Usa combinações (divide por 5!), como se a ordem das placas na linha não importasse, e ignora as duas linhas livres (falta o 10!).",
         "E": "Os fatores 5!, 7!/2!, 9!/4! e 10! coincidem com a nossa contagem, mas o primeiro fator (9!/3!) não corresponde às 7 placas gaúchas, que dariam 7!/2!."},
        "Mesmo anulada, a questão treina a ideia central: quando os objetos são **distintos** e a **posição** importa, use **arranjos** (n!/(n − p)!) para cada grupo e multiplique (princípio multiplicativo).",
        [rec("desc138", "analise", "Descomplica"), rec("nsc138", "correta", "NSC Total"), rec("est138", "dica", "Estratégia Vestibulares")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Arranjos com restrições por linha (princípio multiplicativo)")],
        "**Questão anulada.** O microdado do INEP registra a questão como anulada, e o banco não traz gabarito. Segundo a NSC Total e o Estratégia Vestibulares, o Inep anulou a questão porque **não havia alternativa correta** entre as opções; todos os participantes receberam a pontuação do item. O Estratégia indica a numeração nos cadernos: 138 no azul, 157 no rosa, 155 no cinza e 178 no amarelo.\n\n**Nossa conferência:** refazendo a contagem pela figura, chegamos a 7!/2! · 5! · 7!/2! · 9!/4! · 10!, que não aparece em nenhuma alternativa (a E difere só no primeiro fator). O Blog do Enem também discute a questão. Isso é análise desta ficha, não justificativa oficial do Inep.\n\n**Uso em sala:** ótima para discutir arranjo × combinação e para os alunos acharem, eles mesmos, por que nenhuma alternativa serve.\n\n**Dados do INEP:** sem habilidade nem dificuldade calculada, por ter sido anulada.",
        "Dê a questão como desafio: \"o Inep anulou esta questão; descubram por quê\". Em grupos, os alunos fazem a contagem linha por linha e comparam com as alternativas.",
        "A Copa do Brasil segue revelando campeões de vários estados; a questão envelhece rápido, porque a lista de campeões muda a cada ano, o que também é tema para discutir como dados \"datados\" entram numa prova.",
        recp("nsc138", "est138", "bde138", "desc138"),
        fontes(138, "https://www.nsctotal.com.br/noticias/enem-2021-questao-sobre-a-copa-do-brasil-que-cita-o-criciuma-e-anulada",
               "https://vestibulares.estrategia.com/portal/noticias/enem-2021-questao-segundo-dia-de-prova-anulada",
               "https://blogdoenem.com.br/a-questao-dos-times-matematica-enem-2021/")),
    "139": mc(
        "Uma rede de hamburguerias testou cinco lanches em três franquias. Entraria no cardápio o de **maior média por franquia**. Vendas (franquias I, II, III):\n- Lanche I: 415, 415, 415\n- Lanche II: 395, 445, 390\n- Lanche III: 425, 370, 425\n- Lanche IV: 430, 370, 433\n- Lanche V: 435, 425, 420\n\nA pergunta: qual lanche foi escolhido?",
        "Como todos têm 3 franquias, a maior média é a da **maior soma**:\n- I: 1 245 (média 415)\n- II: 1 230 (média 410)\n- III: 1 220 (média ≈ 406,7)\n- IV: 1 233 (média 411)\n- V: **1 280** (média ≈ 426,7)\n\nO lanche **V** tem a maior média. Resposta **E**.",
        {"A": "O lanche I tem vendas iguais nas três franquias (415), o que chama atenção pela regularidade, mas sua média é menor que a do V.",
         "B": "O lanche II tem o maior valor isolado (445 na franquia II), mas vai mal nas outras duas; a média é 410.",
         "C": "O lanche III tem média ≈ 406,7, a menor das cinco.",
         "D": "O lanche IV tem dois valores altos (430 e 433), mas o 370 derruba a média para 411."},
        "Com o mesmo número de dados, comparar médias é o mesmo que comparar **somas**.",
        [rec("desc139", "correta", "Descomplica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Comparação de médias aritméticas em tabela")],
        "**Objetivo:** calcular e comparar médias aritméticas.\n\n**O que facilita:** basta somar; o número de franquias é o mesmo para todos.\n\n**O que dificulta:** quase nada; o maior valor isolado (445, lanche II) é a única armadilha.\n\n**Dados do INEP:** H29 (utilizar informações de gráficos/tabelas para argumentar); facílima.\n\n**Nota sobre fontes:** no resumo de busca consultado nesta pesquisa, a página do Descomplica aparecia associada à letra A, o que diverge do gabarito oficial (E) e da conta acima; seguimos o gabarito oficial.",
        "Peça que os alunos calculem também a mediana e a amplitude de cada lanche e discutam: se a rede quisesse um lanche que vendesse bem em **todas** as franquias, a escolha mudaria?",
        "Redes de fast-food testam produtos em poucas lojas antes de lançá-los no país inteiro; a decisão usa médias, mas também a regularidade das vendas entre regiões.",
        recp("desc139"),
        fontes(139)),
    "140": mc(
        "Uma rede paga comissão conforme a **média de faturamento mensal** M (em milhões): I se 1 ≤ M < 2; II se 2 ≤ M < 4; III se 4 ≤ M < 5; IV se 5 ≤ M < 6; V se M ≥ 6. Um supermercado faturou num ano: 3,5 milhões em 3 meses; 2,5 em 2 meses; 5 em 2 meses; 3 em 4 meses; 7,5 em 1 mês.\n\nA pergunta: que comissão os representantes receberão?",
        "Os valores se repetem em números diferentes de meses: use a **média ponderada** pelos meses.\n\nTotal do ano: 3,5·3 + 2,5·2 + 5·2 + 3·4 + 7,5·1 = 10,5 + 5 + 10 + 12 + 7,5 = **45** milhões.\nMeses: 3 + 2 + 2 + 4 + 1 = **12**.\n\nM = 45 ÷ 12 = **3,75** milhões → faixa 2 ≤ M < 4 → comissão **II**. Resposta **B**.",
        {"A": "Sai de somar só os cinco valores da tabela (21,5) e dividir por 12 meses: 21,5 ÷ 12 ≈ 1,79 → faixa I.",
         "C": "Sai da **média simples** dos cinco valores, ignorando quantos meses cada um durou: 21,5 ÷ 5 = 4,3 → faixa III.",
         "D": "Não encontramos um erro comum que leve a uma média entre 5 e 6 com estes dados.",
         "E": "Sai de dividir o total do ano (45) por 5 (número de linhas da tabela) em vez de 12 meses: 45 ÷ 5 = 9 → faixa V."},
        "Valores que se repetem por vários meses → **média ponderada**: some valor × peso e divida pela soma dos pesos.",
        [rec("desc140", "correta", "Descomplica"), rec("ufrgs_tri", "dica", "PIBID / UFRGS")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média ponderada de faturamento mensal"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Enquadramento do valor em faixas")],
        "**Objetivo:** calcular média ponderada e enquadrar o resultado em faixas.\n\n**O que facilita:** os números dão uma divisão exata (45/12).\n\n**O que dificulta:** quem faz média simples chega a 4,3 (C, conferido), que muda de faixa.\n\n**Dados do INEP:** H29 (utilizar informações de gráficos/tabelas para argumentar); mediana.",
        "Use o boletim escolar: calcule a média final com pesos diferentes por bimestre e compare com a média simples. Mostre um caso em que a escolha muda o resultado (aprovado/reprovado).",
        "Metas comerciais e bônus de vendedores costumam ser definidos por faixas de média de faturamento; a forma de calcular a média pode mudar quem ganha a comissão.",
        recp("desc140", "ufrgs_tri"),
        fontes(140)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 91 a 100."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/segundo-dia/{s}/"
PROVA_PDF = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2021/2dia/enem2021_2dia_prova_azul.pdf"

# Endereços das resoluções do Descomplica que apareceram nas buscas desta sessão
SLUG = {
    91: "para-correcao-ph-da-solucao-nutritiva-preparada-esse-produtor-pode-empregar-uma-solucao-de",
    92: "relacoes-entre-frequencias-fundamentais-e-entre-velocidades-de-propagacao-sao",
    93: "ponto-de-vista-evolutivo-capacidade-apresentada-se-estabeleceu-porque-os-polvos",
    94: "com-base-nas-distancias-dadas-e-mantendo-o-ultimo-angulo-de-disparo-qual-deveria-ser-aproximadamen",
    95: "massa-pesticida-no-decorrer-de-35-anos-sera-mais-proxima-de",
    96: "qual-mutacao-produzira-menor-proteina",
    97: "com-base-no-texto-reacao-quimica-que-permite-o-reaproveitamento-oleo-vegetal-e-denominada",
    98: "os-prejuizos-no-periodo-embrionario-sao-evitados-porque-circulacao-fetal-se-assemelha-dos",
    99: "esses-mecanismos-sao-respectivamente",
    100: "o-aspecto-fisico-comum-que-explica-diferenca-de-comportamento-dos-corpos-em-queda-nessa-discussao",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} da prova azul do 2º dia do ENEM 2021 (Descomplica)", DESC.format(s=s), "comentario")
for n in (91, 97, 99):
    novo(f"ass{n}", f"Questão {n}, caderno azul do ENEM 2021, dia 2 (Plataforma Assaad)",
         f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2021-dia-2/", "comentario")
novo("prova21", "Caderno azul do 2º dia do ENEM 2021 (PDF da prova, Curso Objetivo)", PROVA_PDF, "dados")
novo("agatha_fis21", "Física no ENEM 2021: questões resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/por-ano/2021.php", "comentario")
novo("agatha_qui21", "Química no ENEM 2021: questões (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2021.php", "comentario")
novo("agatha96", "ENEM 2021: sequência de nucleotídeos do RNA mensageiro de um fungo (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/acido-nucleico/01-enem-2021-a-sequencia-de-nucleotideos-do-rna-mensageiro-presentes-em-um-gene-de-um-fungo-constituida-de-sete.php", "comentario")
novo("agatha98", "ENEM 2021: comunicação entre os átrios no desenvolvimento embrionário (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/reproducao-e-desenvolvimento-animal/01-enem-2021-durante-o-desenvolvimento-embrionario-humano-ocorre-uma-comunicacao-entre-os-atrios.php", "comentario")
novo("estrategia98", "Enem 2021: questão de Biologia tem possibilidade de recurso (Estratégia Vestibulares)",
     "https://vestibulares.estrategia.com/portal/noticias/enem-2021-questao-de-biologia-tem-possibilidade-de-recurso/", "artigo")
novo("profez93", "O polvo mimético: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/biologia/o-polvo-mimetico-apresenta-padroes-cromaticos-e-comportamentos-muito-curiosos-frequentemente-muda-a-orientacao-de-2", "comentario")
novo("profez96", "Sequência de nucleotídeos do RNA mensageiro: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/biologia/a-sequencia-de-nucleotideos-do-rna-mensageiro-presentes-em-um-gene-de-um-fungo-constituida-2", "comentario")
novo("anglo21", "Resolução comentada do ENEM 2021, 2º dia (Anglo Resolve)",
     "https://angloresolve.plurall.net/hotsite/anglo_answer/answered_questions/9062029/0/0/0/resolucao.pdf", "comentario")
novo("agatha_acustica", "Acústica: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/ondulatoria/acustica.php", "comentario")
novo("agatha_cinematica", "Cinemática: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/mecanica/cinematica.php", "comentario")
novo("agatha_reacoes", "Outras reações orgânicas: questões do ENEM (Projeto Agatha)",
     "https://www.projetoagathaedu.com.br/questoes-enem/quimica-3/reacoes-organicas/outras-reacoes-organicas.php", "comentario")
novo("agatha_termo", "Termologia I: questões resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/simulado/termologia-1.php", "comentario")
novo("pe_resist_ar", "Resistência do ar (Prepara Enem)", "https://www.preparaenem.com/amp/fisica/resistencia-ar.htm", "artigo")
novo("gref_queda", "GREF: leituras de Física, mecânica (queda dos corpos), USP", "https://fep.if.usp.br/~profis/arquivo/gref/mec17-2.pdf", "apostila")


def fontes(n, *extra):
    return (DESC.format(s=SLUG[n]),) + extra


F = {
    "91": mc(
        "Na hidroponia (cultivo de plantas sem solo, com as raízes numa solução nutritiva), o pH ideal para a alface fica entre **5,5 e 6,5**. Uma tabela compara a solução de referência com a solução preparada por um produtor, que ficou com **pH = 4,3** e com menos nutrientes que o recomendado (por exemplo, K⁺: 3,5 mmol/L contra 6,0 na referência). A correção não pode introduzir elementos nocivos às plantas.\n\nA pergunta: que solução o produtor pode usar para corrigir o pH?",
        "**1. Diagnóstico:** pH 4,3 é **ácido demais**. Para chegar a 5,5–6,5 é preciso **subir** o pH, ou seja, adicionar uma **base**.\n\n**2. Qual base?** O KOH (hidróxido de potássio) é base forte: libera OH⁻, que neutraliza o excesso de H⁺.\n\n**3. Bônus nutricional:** o KOH traz **K⁺**, justamente o macronutriente que está mais abaixo da referência (3,5 contra 6,0 mmol/L). Não introduz nada nocivo.\n\nResposta **E**.",
        {"A": "Ácido fosfórico é um **ácido**: baixaria ainda mais o pH, que já está baixo demais.",
         "B": "Sulfato de cálcio é um sal praticamente neutro: repõe Ca²⁺ e SO₄²⁻, mas não eleva o pH de forma útil.",
         "C": "O óxido de alumínio é praticamente insolúvel em água e introduziria **alumínio**, elemento tóxico para as raízes; não é usado para corrigir pH de solução nutritiva.",
         "D": "O Fe²⁺ sofre hidrólise e deixa a solução **mais ácida**; além disso, o cloreto já aparece na solução preparada e não está na referência."},
        "pH abaixo do ideal → adicione **base**. Entre as bases possíveis, prefira a que traz um íon que a planta usa como nutriente.",
        [rec("ass91", "correta", "Plataforma Assaad"), rec("desc91", "analise", "Descomplica"), rec("agatha_qui21", "dica", "Projeto Agatha")],
        [cl(QUI, "Água", "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "Escolha de base (KOH) para elevar o pH de solução nutritiva"),
         cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Correção de pH em hidroponia; hidrólise ácida do Fe²⁺"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Solução nutritiva para cultivo hidropônico")],
        "**Objetivo:** escolher um reagente que corrija o pH sem prejudicar a planta, cruzando ácido-base com a leitura da tabela.\n\n**O que facilita:** só uma alternativa é base clara (KOH).\n\n**O que dificulta:** a tabela é longa e o aluno pode se perder procurando o nutriente em falta antes de perceber que o primeiro passo é subir o pH.\n\n**Dados do INEP:** H12 (avaliar impactos de intervenções no ambiente/na produção); mediana.",
        "Leve tiras de pH ou repolho roxo e mostre o efeito de pingar vinagre e depois uma base fraca (bicarbonato) numa solução. Em seguida, peça que classifiquem as cinco substâncias das alternativas como ácido, base ou sal e prevejam o efeito no pH.",
        "A hidroponia cresce no cinturão verde das grandes cidades brasileiras, sobretudo na produção de alface e folhosas; o controle diário de pH e condutividade da solução é a principal rotina do produtor.",
        recp("ass91", "desc91", "agatha_qui21"),
        fontes(91, "https://plataformaassaad.com.br/questao-91-caderno-azul-do-enem-2021-dia-2/")),
    "92": mc(
        "O sino dos ventos tem várias barras metálicas do **mesmo material e espessura**, mas de **comprimentos diferentes**. Chame de f₁ e v₁ a frequência fundamental e a velocidade do som emitido pela barra **mais curta**, e de f₂ e v₂ as da barra **mais longa**.\n\nA pergunta: como se comparam as frequências e as velocidades?",
        "**Frequência:** numa barra que vibra, o comprimento de onda do modo fundamental é proporcional ao comprimento da barra. Barra mais **curta** → comprimento de onda menor → frequência **maior** (som mais agudo). Logo, **f₁ > f₂**.\n\n**Velocidade:** o som que chega ao ouvido viaja pelo **ar**, e a velocidade do som depende só do meio. Mesmo meio → **v₁ = v₂**.\n\nResposta **D**.",
        {"A": "Inverte as frequências (a barra curta é a mais aguda) e ainda diferencia as velocidades, que são iguais no mesmo meio.",
         "B": "Acerta a igualdade das velocidades, mas inverte as frequências: a barra **mais curta** vibra com frequência **maior**.",
         "C": "Erra as duas relações: frequência invertida e velocidades diferentes.",
         "E": "Acerta f₁ > f₂, mas a velocidade do som no ar não depende da fonte nem da frequência; ela é a mesma para os dois sons."},
        "A velocidade de uma onda é definida pelo **meio**; o que a fonte muda é a **frequência**. Corpo vibrante menor → som mais agudo.",
        [rec("desc92", "correta", "Descomplica"), rec("agatha_acustica", "analise", "Projeto Agatha"), rec("agatha_fis21", "dica", "Projeto Agatha")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e comprimento de onda", "Frequência fundamental de barras de comprimentos diferentes"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Ondas em diferentes meios de propagação", "Velocidade do som depende só do meio (ar)")],
        "**Objetivo:** separar o que depende da fonte (frequência) do que depende do meio (velocidade).\n\n**O que facilita:** a ideia \"menor = mais agudo\" é intuitiva (instrumentos, xilofone).\n\n**O que dificulta:** o aluno pode pensar na velocidade da onda **dentro da barra** ou achar que som agudo \"anda mais rápido\".\n\n**Dados do INEP:** H1 (reconhecer características de fenômenos ondulatórios); difícil.",
        "Use um xilofone de brinquedo ou copos com água: peça que ordenem as notas e relacionem com o tamanho. Depois discuta: se a velocidade dependesse da frequência, numa orquestra ouvida de longe as notas chegariam fora de ordem.",
        "Instrumentos de percussão afinados (marimba, vibrafone, glockenspiel) usam exatamente esse princípio: barras de mesmo material, cortadas em comprimentos calculados para cada nota.",
        recp("desc92", "agatha_acustica"),
        fontes(92)),
    "93": mc(
        "O **polvo mimético** muda de cor e a posição dos tentáculos, imitando animais como o peixe-linguado, o peixe-leão (venenoso) e a serpente-marinha (venenosa).\n\nA pergunta: do ponto de vista evolutivo, por que essa capacidade se estabeleceu?",
        "Na evolução por **seleção natural**, características que aumentam a chance de sobreviver e se reproduzir ficam mais frequentes ao longo das gerações. Polvos que conseguiam imitar animais perigosos ou pouco atraentes eram menos atacados por predadores, deixavam mais descendentes e passavam adiante essa capacidade.\n\nOu seja: os polvos **sobreviveram às pressões seletivas com esses comportamentos**. Resposta **E**.",
        {"A": "O polvo (molusco) e os peixes/serpentes (vertebrados) são grupos muito distantes. A semelhança não vem de ancestral comum; é uma imitação momentânea.",
         "B": "Mutações são aleatórias; não há razão para espécies diferentes sofrerem \"as mesmas\" mutações. E o polvo não fica parecido geneticamente com o peixe.",
         "C": "Isso é uma ideia de aprendizado/intenção, próxima do lamarckismo. A capacidade é herdada e foi fixada por seleção, não por observação.",
         "D": "Convergência adaptativa é quando grupos diferentes desenvolvem **estruturas** parecidas por viverem em ambientes semelhantes (ex.: nadadeiras de golfinho e de tubarão). O polvo não tem corpo parecido com o do peixe; ele **imita** por comportamento e cor."},
        "Pergunta de \"por que evoluiu\" quase sempre se responde com **seleção natural**: a característica ajudou a sobreviver e reproduzir.",
        [rec("desc93", "correta", "Descomplica"), rec("profez93", "D", "Profez"), rec("selecao_natural", "analise")],
        [cl(BIO, "Origem e evolução da vida", "Teoria sintética da evolução", "Mimetismo dinâmico do polvo fixado por seleção natural"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Mimetismo e camuflagem como defesa contra predadores")],
        "**Objetivo:** explicar uma adaptação pela seleção natural.\n\n**O que facilita:** E repete o vocabulário da seleção natural.\n\n**O que dificulta:** D usa um termo técnico (convergência) que atrai quem confunde semelhança por imitação com semelhança estrutural; C atrai quem pensa de modo lamarckista.\n\n**Dados do INEP:** H28 (associar características adaptativas dos organismos ao modo de vida); fácil.",
        "Mostre vídeos do polvo mimético e de outros casos (cobra-coral falsa, borboletas vice-rei e monarca). Peça que os alunos expliquem cada caso com a sequência: variação → pressão seletiva → sobrevivência diferencial → herança.",
        "O polvo mimético (Thaumoctopus mimicus) foi descrito apenas em 1998 na Indonésia; o estudo citado na questão é um dos primeiros a documentar o mimetismo dinâmico, em que um animal imita vários modelos diferentes.",
        recp("desc93", "profez93", "selecao_natural"),
        fontes(93)),
    "94": mc(
        "No jogo Bang! Bang!, o canhão **B** está no chão e o canhão **A** num platô **35 m mais alto**, a **120 m** de distância na horizontal. O ponto P do morro fica 10 m acima do platô. O jogador B mantém o ângulo de disparo **θ = 53°** (sen 53° = 0,8; cos 53° = 0,6), g = 10 m/s², sem resistência do ar.\n\nA pergunta: qual é, aproximadamente, o menor |v₀| que faz a bala de B atingir A?",
        "Decomponha a velocidade: vₓ = 0,6·v₀ e v_y = 0,8·v₀.\n\n**Horizontal (velocidade constante):** 120 = 0,6·v₀·t → t = 200/v₀.\n\n**Vertical:** a bala deve chegar a y = 35 m nesse instante:\n35 = 0,8·v₀·t − 5t² = 160 − 5·(200/v₀)²\n\n5·40 000/v₀² = 125 → v₀² = 1 600 → **v₀ = 40 m/s**. Resposta **C**.",
        {"A": "Com 30 m/s a bala nem alcançaria 120 m num terreno plano (alcance = 30²·0,96/10 ≈ 86 m). Não encontramos um erro comum que leve exatamente a esse valor.",
         "B": "35 m/s sai de **ignorar o desnível de 35 m** e usar o alcance em terreno plano: v₀² = 120·10/(2·0,8·0,6) ≈ 1 250 → v₀ ≈ 35,4 m/s.",
         "D": "45 m/s aparece ao **trocar seno e cosseno** (vₓ = 0,8·v₀ e v_y = 0,6·v₀) mantendo o alvo a 35 m: v₀² ≈ 2 045 → v₀ ≈ 45,2 m/s.",
         "E": "50 m/s aparece ao **trocar seno e cosseno** e mirar a altura do ponto P (35 + 10 = 45 m): 90 − 112 500/v₀² = 45 → v₀ = 50 m/s exatos."},
        "Lançamento oblíquo: use o eixo **horizontal** para achar o tempo e jogue esse tempo na equação **vertical** com a altura do alvo.",
        [rec("desc94", "correta", "Descomplica"), rec("agatha_cinematica", "analise", "Projeto Agatha"), rec("agatha_fis21", "dica", "Projeto Agatha")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "Lançamento oblíquo com alvo em nível mais alto"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Operações básicas com vetores", "Decomposição da velocidade inicial em componentes")],
        "**Objetivo:** resolver um lançamento oblíquo com alvo acima do ponto de disparo.\n\n**O que facilita:** seno e cosseno já são dados, e os números fecham (v₀² = 1 600).\n\n**O que dificulta:** é preciso montar o sistema sozinho; a figura traz dados que distraem (o ponto P, 10 m). Ignorar o desnível dá 35 m/s (B) e trocar seno por cosseno dá 45 m/s (D), contas conferidas. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H20 (caracterizar causas ou efeitos dos movimentos); nível \"impossível\" (nota 868).",
        "Use um simulador de projéteis (PhET) com um alvo elevado: os alunos testam ângulos e velocidades e depois conferem com a conta. Vale mostrar que, para o mesmo ângulo, existe uma única velocidade que acerta o alvo.",
        "Jogos de artilharia (como Worms e Angry Birds) usam exatamente as equações do lançamento oblíquo, com ajustes de vento e gravidade.",
        recp("desc94", "agatha_cinematica"),
        fontes(94)),
    "95": mc(
        "Pesticidas organoclorados foram proibidos por serem tóxicos e muito persistentes. Aplicaram-se **500 g** de um deles; a **meia-vida** (tempo para a massa cair à metade) no solo é de **5 anos**.\n\nA pergunta: qual será a massa depois de **35 anos**?",
        "**Número de meias-vidas:** 35 ÷ 5 = **7**.\n\nA cada meia-vida a massa cai à metade:\n500 → 250 → 125 → 62,5 → 31,25 → 15,6 → 7,8 → **3,9 g**.\n\nOu direto: 500 ÷ 2⁷ = 500 ÷ 128 ≈ **3,9 g**. Resposta **A**.",
        {"B": "31,2 g (31,25) é a massa depois de **4** meias-vidas, ou seja, 20 anos: 500 ÷ 16. A contagem parou no meio.",
         "C": "62,5 g é a massa depois de **3** meias-vidas (15 anos): 500 ÷ 8.",
         "D": "125 g é a massa depois de **2** meias-vidas (10 anos): 500 ÷ 4.",
         "E": "250 g é a massa depois de **uma** meia-vida (5 anos): 500 ÷ 2."},
        "Meia-vida: divida o tempo total pela meia-vida para saber **quantas vezes** cortar pela metade; depois divida a massa por 2 elevado a esse número.",
        [rec("desc95", "correta", "Descomplica"), rec("anglo21", "analise", "Anglo Resolve"), rec("pesticida", "dica")],
        [cl(QUI, "Dinâmica das Transformações Químicas", "Velocidade de reação", "Meia-vida de degradação de pesticida no solo"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Persistência de organoclorados no ambiente"),
         cl("Matemática", "Conhecimentos numéricos", "sequências e progressões", "Decaimento como progressão geométrica de razão 1/2")],
        "**Objetivo:** aplicar o conceito de meia-vida.\n\n**O que facilita:** os números são exatos (7 meias-vidas).\n\n**O que dificulta:** quase nada; os distratores são as massas após 1, 2, 3 e 4 meias-vidas (contas conferidas) e pegam quem para a sequência antes.\n\n**Dados do INEP:** H27 (avaliar propostas de intervenção no ambiente); fácil.",
        "Faça a atividade das moedas ou dos M&Ms: a cada \"rodada\" retire os que caírem com a face para cima. A turma monta o gráfico e vê a curva de meia-vida aparecer.",
        "O DDT, organoclorado clássico, foi proibido no Brasil em 2009, mas resíduos ainda são encontrados em solos, sedimentos e no leite materno décadas depois, justamente pela persistência.",
        recp("desc95", "anglo21", "pesticida", "lei_ddt"),
        fontes(95, "https://angloresolve.plurall.net/hotsite/anglo_answer/answered_questions/9062029/0/0/0/resolucao.pdf")),
    "96": mc(
        "O RNA mensageiro de um gene de fungo tem sete códons: **AUG – UUU – GUU – CAA – UGU – AGU – UAG**. UAG e UAA são códons de **parada** (terminam a tradução).\n\nA pergunta: qual mutação produzirá a **menor** proteína?",
        "O tamanho da proteína depende de onde aparece o **primeiro códon de parada**. Teste cada mutação:\n\n- **A** (perde G no códon 3): a leitura desloca: AUG UUU UUC AAU GUA GUU AG… Não surge parada antes; proteína longa.\n- **B** (C→U no códon 4): CAA vira **UAA** (parada!). Proteína com só **3 aminoácidos**.\n- **C** (G→C no códon 6): AGU→ACU; troca um aminoácido, tamanho igual.\n- **D** (A→G no códon 7): UAG→UGG; some a parada, proteína fica **maior**.\n- **E** (perde UG do códon 5): …CAA **UAG**: parada na posição 5, proteína com 4 aminoácidos.\n\nA menor é a da **B**.",
        {"A": "A deleção desloca o quadro de leitura (mutação por *frameshift*), mas não cria parada antes do fim nos códons disponíveis; a proteína não encurta tanto.",
         "C": "Troca de um nucleotídeo que só muda um aminoácido (serina → treonina); o tamanho não muda.",
         "D": "Elimina o códon de parada original (UAG → UGG): a tradução continua além do códon 7 e a proteína fica **maior**.",
         "E": "Cria uma parada no códon 5 (proteína com 4 aminoácidos), mais curta que a original, porém maior que a da alternativa B (3 aminoácidos)."},
        "Para comparar tamanhos de proteína, reescreva a sequência mutada em trincas e procure **o primeiro códon de parada**.",
        [rec("desc96", "correta", "Descomplica"), rec("agatha96", "analise", "Projeto Agatha"), rec("profez96", "E", "Profez")],
        [cl(BIO, "Moléculas, células e tecidos", "Síntese proteica", "Códons de parada e tamanho da proteína"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Mutações gênicas e cromossômicas", "Mutação sem sentido, substituição e deleção com mudança de quadro")],
        "**Objetivo:** prever o efeito de mutações pontuais sobre a tradução.\n\n**O que facilita:** os códons de parada são dados no enunciado.\n\n**O que dificulta:** é preciso reescrever cada sequência; E também encurta a proteína e atrai quem para no primeiro achado.\n\n**Dados do INEP:** H15 (interpretar modelos e experimentos sobre fenômenos biológicos); mediana.",
        "Dê frases de palavras de três letras (\"O GATO COMEU…\") e aplique deleções e substituições, mostrando por que perder uma letra embaralha tudo depois. Depois repita com a sequência de RNA da questão.",
        "Mutações sem sentido (que criam um códon de parada precoce) estão na origem de doenças como algumas formas de fibrose cística e distrofia muscular de Duchenne, alvos de remédios que tentam \"pular\" a parada.",
        recp("desc96", "agatha96", "profez96"),
        fontes(96)),
    "97": mc(
        "O texto sugere reaproveitar o **óleo de cozinha usado** para fazer **sabão**, usando também água e **soda cáustica** (NaOH).\n\nA pergunta: que reação química permite esse reaproveitamento?",
        "Óleos são **triglicerídeos**, ou seja, **ésteres** de glicerol com ácidos graxos. Em meio básico forte (NaOH), o éster se quebra (hidrólise básica) e forma:\n\nóleo + NaOH → **sal de ácido graxo (sabão)** + glicerol\n\nEssa reação se chama **saponificação**. Resposta **E**.",
        {"A": "Redução é ganho de elétrons (ou de hidrogênio, em orgânica, como na hidrogenação de óleos para fazer margarina). Não é o que a soda cáustica faz.",
         "B": "Epoxidação forma um anel de três átomos com oxigênio nas duplas ligações; usa perácidos, não soda cáustica.",
         "C": "O termo é genérico; a reação específica e nomeada de éster + base forte formando sabão é a saponificação.",
         "D": "Esterificação é o processo **inverso**: ácido carboxílico + álcool formando éster. O óleo já é um éster; ele é quebrado, não formado."},
        "Éster + base forte → sal orgânico (sabão) + álcool: **saponificação**.",
        [rec("desc97", "correta", "Descomplica"), rec("ass97", "D", "Plataforma Assaad"), rec("agatha_reacoes", "dica", "Projeto Agatha")],
        [cl(QUI, "Compostos de Carbono", "Óleos e gorduras, sabões e detergentes sintéticos", "Saponificação de óleo usado com soda cáustica"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Reaproveitamento de óleo de cozinha")],
        "**Objetivo:** nomear a reação de produção de sabão.\n\n**O que facilita:** o próprio nome (sabão → saponificação).\n\n**O que dificulta:** quase nada; esterificação (D) atrai quem lembra que óleos são ésteres e confunde formar com quebrar.\n\n**Dados do INEP:** H19 (avaliar métodos, processos ou procedimentos das ciências naturais); mediana.",
        "Discuta com segurança (sem fazer na sala sem equipamento: a soda é corrosiva) as etapas do sabão caseiro e escreva a equação geral do triglicerídeo com NaOH. Compare com a esterificação, escrevendo uma ao lado da outra.",
        "Cada litro de óleo descartado na pia pode contaminar milhares de litros de água e entupir redes de esgoto; muitas prefeituras e cooperativas recolhem óleo usado para fazer sabão ou biodiesel.",
        recp("desc97", "ass97", "agatha_reacoes"),
        fontes(97, "https://plataformaassaad.com.br/questao-97-caderno-azul-do-enem-2021-dia-2/")),
    "98": mc(
        "No embrião humano, os átrios direito e esquerdo se comunicam pelo **forame oval**. Isso não prejudica o feto, só depois do nascimento, se o forame não se fechar.\n\nA pergunta: os prejuízos são evitados porque a circulação fetal se assemelha à de que animal?",
        "No feto, os **pulmões não funcionam** (estão cheios de líquido); o sangue é oxigenado na **placenta**. Por isso, a maior parte do sangue que chega ao átrio direito passa pelo forame oval (e pelo canal arterial) **sem ir aos pulmões**.\n\nNa prática, o sangue faz um circuito único: não há uma \"pequena circulação\" pulmonar funcionando de verdade. O gabarito oficial associa isso aos **peixes**, cuja circulação é **simples**: o sangue passa uma única vez pelo coração a cada volta. Resposta **D**.\n\n**Atenção:** a comparação foi contestada. Segundo o Estratégia Vestibulares, o coração humano só lembra o dos peixes antes da formação do forame oval (até cerca da 4ª semana), e a questão seria passível de recurso. O INEP manteve o gabarito D.",
        {"A": "Aves têm circulação dupla e completa, com pulmões funcionando; o feto justamente **não usa** a pequena circulação.",
         "B": "A ideia de \"metabolismo lento\" não explica nada sobre o feto, cujo metabolismo é intenso; e répteis têm circulação dupla.",
         "C": "Se os ventrículos separados resolvessem, o forame oval nem existiria; a questão é que o sangue **desvia** dos pulmões, não que fique separado.",
         "E": "Anfíbios têm circulação dupla incompleta (mistura no ventrículo único). A explicação de \"isolamento temporal\" não descreve a circulação fetal."},
        "No feto, quem oxigena o sangue é a **placenta**, não o pulmão: por isso há atalhos (forame oval, canal arterial) que desviam o sangue dos pulmões.",
        [rec("desc98", "correta", "Descomplica"), rec("agatha98", "analise", "Projeto Agatha"), rec("estrategia98", "dica", "Estratégia Vestibulares")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Circulação fetal e forame oval"),
         cl(BIO, "Identidade dos seres vivos", "Evolução e padrões anatômicos e fisiológicos observados nos seres vivos", "Circulação simples dos peixes e circulação dupla dos vertebrados terrestres")],
        "**Objetivo:** comparar a circulação fetal com os tipos de circulação dos vertebrados.\n\n**O que facilita:** pouco; o tema é raro no ensino médio.\n\n**O que dificulta:** a comparação é discutível (o Estratégia Vestibulares apontou possibilidade de recurso), e várias alternativas têm justificativas com aparência técnica.\n\n**Dados do INEP:** H14 (identificar padrões em fenômenos e processos vitais); nível \"impossível\" (nota 933).",
        "Desenhe o esquema da circulação fetal (placenta, veia umbilical, forame oval, canal arterial) e, ao lado, os esquemas de peixe, anfíbio, réptil e ave/mamífero. Discuta com a turma se a comparação com os peixes é boa e em que ponto ela falha.",
        "O forame oval patente (que não se fecha) está presente em cerca de um quarto dos adultos, em geral sem sintomas; em alguns casos é investigado como causa de AVC em jovens.",
        recp("desc98", "agatha98", "estrategia98"),
        fontes(98, "https://vestibulares.estrategia.com/portal/noticias/enem-2021-questao-de-biologia-tem-possibilidade-de-recurso/")),
    "99": mc(
        "Em São Paulo, as **ilhas de calor** (áreas urbanas mais quentes) desviam a **brisa marítima**: ao passar sobre a cidade, ela encontra uma corrente de **ar quente subindo**, que lhe transfere energia e a leva para o alto, provocando chuva no centro em vez de nos mananciais. A figura mostra Sol, ilha de calor e brisa.\n\nA pergunta: quais são os mecanismos de transferência de calor (1) entre o Sol e a ilha de calor e (2) entre a ilha de calor e a brisa?",
        "**(1) Sol → cidade:** entre eles há o espaço (vácuo), onde só a **irradiação** (ondas eletromagnéticas) transporta energia.\n\n**(2) Cidade → brisa:** o ar aquecido pelas superfícies quentes fica menos denso e **sobe**, carregando energia. Transporte de calor pelo movimento de um fluido é **convecção**.\n\nResposta **A**: irradiação e convecção.",
        {"B": "A segunda etapa envolve ar quente subindo (\"fluxo de ar vertical\"): é movimento de massa de ar, característica da convecção.",
         "C": "Condução exige contato entre corpos e meio material; não há meio material entre o Sol e a Terra.",
         "D": "Inverte as etapas: não existe convecção no vácuo do espaço.",
         "E": "Acerta a segunda etapa, mas a energia solar não chega por convecção, que precisa de um fluido em movimento."},
        "No vácuo, só **irradiação**. Ar ou água quente subindo = **convecção**. Contato direto entre sólidos = **condução**.",
        [rec("desc99", "correta", "Descomplica"), rec("ass99", "analise", "Plataforma Assaad"), rec("agatha_termo", "dica", "Projeto Agatha")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Transferência de calor e equilíbrio térmico", "Irradiação solar e convecção do ar nas ilhas de calor"),
         cl(FIS, "O calor e os fenômenos térmicos", "Compreensão de fenômenos climáticos relacionados ao ciclo da água", "Ilha de calor urbana desviando a brisa marítima e a chuva")],
        "**Objetivo:** identificar processos de propagação de calor num fenômeno climático.\n\n**O que facilita:** o texto descreve o \"fluxo de ar vertical\", pista direta de convecção.\n\n**O que dificulta:** pouco; o contexto (mananciais, brisa) pode distrair.\n\n**Dados do INEP:** H9 (compreender a importância dos ciclos biogeoquímicos / fluxo de energia); fácil.",
        "Demonstre convecção com água colorida aquecida num béquer ou com uma espiral de papel sobre uma lâmpada. Depois peça que os alunos localizem, num mapa de São Paulo, o centro, a Serra do Mar e as represas (Cantareira, Guarapiranga).",
        "Pesquisas sobre clima urbano relacionam as ilhas de calor de São Paulo ao aumento de temporais concentrados no centro, com alagamentos, enquanto os mananciais recebem menos chuva.",
        recp("desc99", "ass99", "agatha_termo"),
        fontes(99, "https://plataformaassaad.com.br/questao-99-caderno-azul-do-enem-2021-dia-2/")),
    "100": mc(
        "Aristóteles dizia que, soltos da mesma altura, os corpos mais pesados chegam antes. Dois colegas discutem: o A solta uma **pedra e uma rolha** e a pedra chega antes; o B solta uma **folha de papel esticada** e depois a **mesma folha amassada**, que cai mais rápido.\n\nA pergunta: que aspecto físico comum explica a diferença nas duas situações?",
        "No experimento do colega B, a folha é **a mesma**: mesmo peso, mesma massa, mesmo material. Só muda a **forma**, ou seja, a área que enfrenta o ar. Amassada, ela sofre **menos resistência do ar** e cai mais rápido.\n\nNa pedra e na rolha, também é a resistência do ar que faz diferença: no vácuo, as duas cairiam juntas (todos os corpos têm a mesma aceleração da gravidade). Resposta **B**.",
        {"A": "O peso da folha é o mesmo esticada ou amassada, e mesmo assim ela cai diferente. Logo o peso não explica a diferença.",
         "C": "A massa da folha também não muda ao ser amassada.",
         "D": "A densidade do papel não muda ao amassar (o material é o mesmo). O que muda é a forma.",
         "E": "A aceleração da gravidade é a mesma para todos os corpos no mesmo lugar; ela não explica diferença nenhuma."},
        "Se o **mesmo** objeto cai de jeitos diferentes só mudando a **forma**, o responsável é a **resistência do ar**.",
        [rec("desc100", "correta", "Descomplica"), rec("pe_resist_ar", "analise", "Prepara Enem"), rec("gref_queda", "dica", "GREF / USP")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Relação histórica entre força e movimento", "Queda dos corpos: Aristóteles e Galileu"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força de atrito, força peso, força normal de contato e tração", "Resistência do ar dependente da forma do corpo")],
        "**Objetivo:** reconhecer a resistência do ar como fator na queda e superar a concepção aristotélica.\n\n**O que facilita:** o experimento da folha isola a variável forma.\n\n**O que dificulta:** a concepção espontânea \"mais pesado cai mais rápido\" é forte e atrai para A e C.\n\n**Dados do INEP:** H3 (confrontar interpretações científicas com as do senso comum); fácil.",
        "Refaça os experimentos em sala: duas folhas iguais (uma amassada), uma moeda e uma folha, e depois a folha **sobre** a moeda (cai junto). Termine com o vídeo do astronauta da Apollo 15 soltando um martelo e uma pena na Lua.",
        "O paraquedas, os carros de corrida e os ciclistas profissionais exploram a resistência do ar: uns para aumentá-la, outros para reduzi-la (aerodinâmica).",
        recp("desc100", "pe_resist_ar", "gref_queda"),
        fontes(100)),
}

salvar(PROVA, F)

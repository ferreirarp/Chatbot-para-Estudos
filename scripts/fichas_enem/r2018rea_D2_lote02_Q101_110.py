#!/usr/bin/env python3
"""ENEM 2018, reaplicação/PPL, 2º dia (caderno 19, azul): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar
from r2018rea_D2_comum import inep

PROVA = "2018_reaplicacao_D2_CD19"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão, com título ou resumo da questão (ENEM 2018 PPL, caderno azul)
ASS = {
    102: "https://plataformaassaad.com.br/?p=23228",
    103: "https://plataformaassaad.com.br/?p=23227",
    106: "https://plataformaassaad.com.br/?p=23267",
    107: "https://plataformaassaad.com.br/?p=23272",
    108: "https://plataformaassaad.com.br/?p=23271",
    109: "https://plataformaassaad.com.br/questao-109-caderno-azul-do-enem-ppl-2018/",
    110: "https://plataformaassaad.com.br/?p=23269",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

# resoluções do Projeto Agatha cujo título traz "enem 2018 ppl" e o início do enunciado
AG = {
    101: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/ondulatoria-1/10-enem-2018-ppl-alguns-modelos-mais-modernos-de-fones-de-ouvido-contam-com-uma-fonte-de-energia-eletrica-para-p.php",
    102: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/termologia/10-enem-2018-ppl-para-preparar-um-sopa-instantanea-uma-pessoa-aquece-em-um-forno-micro-ondas-500-g-de-agua-em.php",
    103: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/genetica-1/13-enem-2018-ppl-gregor-mendel-no-seculo-xix-investigou-os-mecanismos-da-heranca-genetica-observando-algumas.php",
    105: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/hidrostatica/03-enem-2018-ppl-a-figura-apresenta-o-esquema-do-encanamento-de-uma-casa-onde-se-detectou-a-presenca-de-vazamento.php",
    107: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletrostatica/06-enem-2018-ppl-em-uma-manha-ensolarada-uma-jovem-vai-ate-um-parque-para-acampar-e-ler-ela-monta-sua-barraca.php",
}
for n, u in AG.items():
    novo(f"ag{n}", f"ENEM 2018 PPL, questão {n} (caderno azul): resolução do Projeto Agatha", u, "comentario")

# Blog do Vestibular: endereço da página traz o tema e "enem-2018-ppl"
BV = {
    106: "https://www.blogdovestibular.com/enem/questao-resolvida-isomeria-enem-2018-ppl.html",
    110: "https://www.blogdovestibular.com/enem/questao-resolvida-decaimento-radioativo-enem-2018-ppl.html",
}
for n, u in BV.items():
    novo(f"bv{n}", f"ENEM 2018 PPL, questão {n}: questão resolvida (Blog do Vestibular)", u, "comentario")

novo("qnesc_sal_gelo", "Abaixamento da temperatura de fusão do gelo por sal: natureza entrópica (Química Nova na Escola, v. 35, n. 1, 2013)",
     "https://www.sbq.org.br/39ra/qnesc-sub/online/qnesc35_1/07-CCD-48-11.pdf", "artigo")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG, BV) if n in d) + extra


# páginas cujo título (ou resumo) identifica a questão do ENEM PPL 2018, caderno azul,
# vistas em resultados de busca na rodada de links
novo("ass104", "Questão 104 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23226", "comentario")

F = {
    "101": mc(
        "Fones com **cancelamento ativo de ruído** têm um circuito que gera um som \"semelhante\" ao ruído externo (de frequência fixa) para anulá-lo.\n\nA pergunta: que características esse sinal gerado precisa ter em relação ao sinal externo?",
        "O cancelamento é uma **interferência destrutiva**: as duas ondas se somam e o resultado deve ser zero em todo instante.\n\nIsso só acontece se a onda gerada for o \"espelho\" da externa: **mesma amplitude**, **mesma frequência** e **fase oposta** (diferença de fase de **180°**). Onde uma tem crista, a outra tem vale. Resposta **B**.",
        {"A": "Com 90° de diferença de fase, as ondas não se anulam; a soma tem amplitude √2 vezes maior que a de cada uma (A·√2).",
         "C": "Com 45° de defasagem a soma também não se anula; na verdade, a interferência ainda é majoritariamente construtiva.",
         "D": "Amplitude maior e defasagem de 90° nunca dão soma nula; o ruído só mudaria de forma.",
         "E": "Mesma fase é interferência **construtiva**: o ruído ficaria com o dobro da amplitude."},
        "Para duas ondas somarem zero, onde uma tem crista a outra precisa ter...?",
        [rec("ag101", "correta", "Projeto Agatha")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Interferência destrutiva no cancelamento ativo de ruído"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Amplitude, frequência e diferença de fase")],
        "**Objetivo:** reconhecer as condições de interferência destrutiva total.\n\n**O que facilita:** quase todas as alternativas já trazem \"mesma amplitude e mesma frequência\"; a decisão está na fase.\n\n**O que dificulta:** saber que a oposição de fase corresponde a 180° (meio ciclo), e não a 90°.\n\n" + inep(101),
        "Use um simulador de ondas (ou duas caixas de som com um gerador de tons online) para somar duas ondas iguais e variar a fase de 0° a 180°.",
        "O cancelamento ativo (ANC) virou padrão em fones sem fio; também é usado em cabines de aviões e carros para reduzir ruídos graves de motor.",
        recp("ag101"),
        fontes(101)),
    "102": mc(
        "No micro-ondas (**800 W**), **500 g de água** numa **tigela de vidro de 300 g** são aquecidas de **6 °C a 40 °C** em **2,5 min**. Calores específicos: vidro **0,2 cal/(g·°C)**, água **1,0 cal/(g·°C)**; 1 cal = 4,2 J.\n\nA pergunta: que percentual da potência vira calor para o aquecimento?",
        "**1. Calor absorvido** (ΔT = 40 − 6 = **34 °C**):\n- água: 500 × 1,0 × 34 = 17 000 cal;\n- vidro: 300 × 0,2 × 34 = 2 040 cal;\n- total: 19 040 cal × 4,2 = **79 968 J**.\n\n**2. Energia fornecida:** 800 W × 150 s = **120 000 J**.\n\n**3. Rendimento:** 79 968 ÷ 120 000 ≈ **0,667 = 66,7%**. Resposta **D**.",
        {"A": "11,8% sai de usar ΔT = 6 °C (a temperatura inicial no lugar da variação): 560 cal/°C × 6 × 4,2 ÷ 120 000 = 0,118 (conferido em Python).",
         "B": "45,0% corresponde a ΔT ≈ 23 °C, a média entre 6 e 40 °C: 560 × 23 × 4,2 ÷ 120 000 ≈ 0,451 (conferido; dá 45,1%, perto do valor da alternativa). Não há motivo para usar a temperatura média como variação.",
         "C": "57,1% não foi reproduzido por nenhum erro comum testado (esquecer a tigela dá 59,5%; esquecer a água, 7,1%; esquecer a conversão de caloria, 15,9%). Esse percentual exigiria um aquecimento de cerca de 29 °C, valor que não sai dos dados.",
         "E": "78,4% sai de usar ΔT = 40 °C (a temperatura final), esquecendo que a água partiu de 6 °C: 560 × 40 × 4,2 ÷ 120 000 = 0,784 (conferido)."},
        "Calcule o calor da água **e** da tigela com ΔT = 40 − 6. Passe para joule e compare com P × t (em segundos).",
        [rec("ass102", "correta", "Plataforma Assaad"), rec("ag102", "analise", "Projeto Agatha")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Capacidade calorífica e calor específico", "Calor sensível de água e recipiente (Q = m·c·ΔT)"),
         cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Rendimento: energia útil ÷ energia fornecida (P·Δt)")],
        "**Objetivo:** calcular calor sensível de um sistema com dois corpos e o rendimento de um aparelho.\n\n**O que facilita:** os números fecham (19 040 cal; 120 000 J).\n\n**O que dificulta:** são vários cuidados: ΔT de 34 °C, incluir a tigela, converter cal em J e minutos em segundos. Erros no ΔT explicam A (ΔT = 6) e E (ΔT = 40), conferidos em Python; C (57,1%) não teve origem reproduzida.\n\n" + inep(102),
        "Faça o experimento: aqueça 200 g de água por 1 min no micro-ondas da escola, meça a temperatura antes e depois e calcule o rendimento usando a potência da etiqueta.",
        "A etiqueta do Inmetro/Procel informa o consumo de energia dos aparelhos; o rendimento real do micro-ondas costuma ficar entre 50% e 70%.",
        recp("ass102", "ag102"),
        fontes(102)),
    "103": mc(
        "Mendel estudou ervilhas com sementes **lisas (dominante)** e **rugosas (recessiva)**. Ele propôs que os \"fatores\" da herança continuam presentes nos híbridos, mesmo sem aparecer no fenótipo, e se manifestam em gerações futuras.\n\nA pergunta: que autofecundação fornece dados que apoiam essa ideia?",
        "Os híbridos (F1) vêm do cruzamento de linhagens puras: são **Rr** e têm sementes **lisas** (o fator r está \"escondido\").\n\nNa **autofecundação desses híbridos** (Rr × Rr) nascem RR, Rr e rr na proporção 1 : 2 : 1, ou seja, **3 lisas : 1 rugosa**. A reaparição de sementes **rugosas** prova que o fator recessivo estava presente, embora oculto. Resposta **B**.",
        {"A": "Híbridos Rr autofecundados **não** produzem só sementes lisas; produzem também rugosas (1/4). Se só houvesse lisas, nada indicaria o fator oculto.",
         "C": "Linhagem pura dominante (RR) autofecundada dá só RR, lisas; não mostra nenhum fator escondido.",
         "D": "Linhagem pura recessiva (rr) só produz sementes rugosas; não pode gerar lisas.",
         "E": "É verdade que rr dá só rugosas, mas isso não demonstra fator oculto algum: o recessivo já está à vista."},
        "Para provar que um fator estava \"escondido\", ele precisa **reaparecer**. Em qual autofecundação o rugoso volta a aparecer?",
        [rec("ass103", "correta", "Plataforma Assaad"), rec("ag103", "analise", "Projeto Agatha")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Primeira lei de Mendel: autofecundação de híbridos (3 : 1)")],
        "**Objetivo:** entender por que a F2 corrobora a ideia de fatores que se separam.\n\n**O que facilita:** há só uma alternativa com plantas que produzem os dois tipos de semente e são capazes disso (B).\n\n**O que dificulta:** D também fala em lisas e rugosas, mas para uma linhagem recessiva pura, o que é impossível.\n\n" + inep(103),
        "Simule a F2 com dois saquinhos de feijões de duas cores (R e r, um de cada em cada saquinho) e sorteie 40 pares; compare a proporção com 3 : 1.",
        "O gene da semente rugosa foi identificado nos anos 1990: ele codifica uma enzima ramificadora do amido, e a falha dela faz a semente perder água e enrugar.",
        recp("ass103", "ag103", "mendel"),
        fontes(103)),
    "104": mc(
        "O suco de **repolho-roxo** serve como indicador ácido-base. A escala da figura associa cores a faixas de pH: **vermelho** (1 a 3), **rosa** (4 a 6), **roxo** (7 a 9), **azul** (9 a 11), **verde** (11 a 13) e **amarelo** (13 a 14).\n\nA pergunta: que cores o indicador mostra na **saliva** e no **suco gástrico**, respectivamente?",
        "É preciso lembrar o pH dos dois líquidos:\n\n- **Saliva:** quase neutra, pH por volta de 6,5 a 7,5 → faixa do **roxo**.\n- **Suco gástrico:** muito ácido (ácido clorídrico), pH por volta de 1 a 3 → **vermelho**.\n\nResposta **E** (roxa e vermelha).",
        {"A": "Vermelho para a saliva exigiria pH entre 1 e 3; a saliva não é tão ácida.",
         "B": "Inverte a situação e ainda exagera: o suco gástrico é ácido (vermelho), nunca azul (básico).",
         "C": "Rosa para a saliva (pH 4 a 6) é ácido demais, e roxo para o suco gástrico indicaria pH neutro, o que não é verdade.",
         "D": "Acerta a saliva, mas amarelo indica pH de 13 a 14, fortemente básico; o suco gástrico é fortemente ácido."},
        "A saliva é quase neutra; o estômago tem ácido clorídrico. Localize cada pH na escala.",
        [rec("ass104", "correta", "Plataforma Assaad")],
        [cl(QUI, "Água", "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Indicador natural de repolho-roxo"),
         cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "pH da saliva e do suco gástrico")],
        "**Objetivo:** usar uma escala de indicador e o conhecimento do pH de fluidos do corpo.\n\n**O que facilita:** o suco gástrico, por ser muito ácido, já elimina B, C e D.\n\n**O que dificulta:** a escala não traz o pH dos fluidos; o aluno precisa saber que a saliva é praticamente neutra. Há resolução publicada desta questão (ver recursos); além disso, resolvi pelos dois extremos (primeiro pelo suco gástrico, depois pela saliva) e os dois caminhos levam a E.\n\n" + inep(104),
        "Prepare o indicador fervendo folhas de repolho-roxo e teste vinagre, limão, água, leite, bicarbonato e sabão; monte a escala de cores da turma.",
        "O pH ácido do estômago é uma barreira contra microrganismos; o uso prolongado de remédios que reduzem a acidez (como o omeprazol) é tema de debate médico.",
        recp("ass104"),
        ("https://plataformaassaad.com.br/?p=23226",)),
    "105": mc(
        "A figura mostra o encanamento de uma casa alimentado por uma **caixa-d'água** no alto. Há cinco registros: **I** logo abaixo da caixa; o cano desce até **II**, o ponto mais baixo; sobe até **III**; e sobe mais até **IV** e **V**, perto do telhado. O vazamento ocorre no registro submetido à **maior pressão hidrostática**.\n\nA pergunta: em qual registro ocorria o vazamento?",
        "Pelo **teorema de Stevin**, a pressão da água parada num cano aumenta com a **profundidade** abaixo da superfície livre: p = p₀ + d·g·h. O caminho do cano não importa, só o desnível até a superfície da água na caixa.\n\nO registro mais baixo da figura é o **II**, com o maior desnível em relação à caixa-d'água; logo, tem a maior pressão. Resposta **B**.",
        {"A": "O registro I fica logo abaixo da caixa: desnível pequeno, pressão baixa.",
         "C": "O III está acima do II; tem desnível menor e, portanto, pressão menor.",
         "D": "O IV fica no alto, quase na altura da caixa: pressão hidrostática pequena.",
         "E": "O V também está no alto, perto do telhado; o comprimento do cano até ele não aumenta a pressão."},
        "Pressão hidrostática depende só da altura da coluna de água acima do ponto. Qual registro está mais embaixo?",
        [rec("ag105", "correta", "Projeto Agatha")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Princípios de Pascal, Arquimedes e Stevin: condições de flutuação, relação entre diferença de nível e pressão hidrostática", "Pressão hidrostática e desnível (teorema de Stevin)")],
        "**Objetivo:** aplicar o teorema de Stevin numa instalação doméstica.\n\n**O que facilita:** a figura mostra claramente o ponto mais baixo (II).\n\n**O que dificulta:** quem pensa que a pressão aumenta com o comprimento do cano pode marcar V, o registro mais distante.\n\n" + inep(105),
        "Fure uma garrafa PET em três alturas, encha de água e compare o alcance dos jatos; relacione com a pressão em cada furo.",
        "Prédios altos usam válvulas redutoras de pressão nos andares de baixo, onde a coluna de água da caixa no topo gera pressões que poderiam romper canos e registros.",
        recp("ag105"),
        fontes(105)),
    "106": mc(
        "A figura mostra duas fórmulas do **ácido láctico** (ácido 2-hidroxipropanoico): CH₃–CH(OH)–COOH. Nas duas, o OH no carbono central aparece em posições espaciais diferentes (uma ligação em cunha cheia, para a frente do plano; outra em cunha tracejada, para trás).\n\nA pergunta: que tipo de isomeria as moléculas apresentam?",
        "O carbono do meio está ligado a **quatro grupos diferentes**: H, CH₃, OH e COOH. É um **carbono quiral** (assimétrico).\n\nAs duas estruturas têm a mesma fórmula e a mesma sequência de ligações; diferem só na disposição espacial, e uma é a **imagem especular** da outra, não sobreponível. Isso é **isomeria óptica** (enantiômeros: L- e D-ácido láctico). Resposta **A**.\n\nObservação: o INEP **descartou esta questão do cálculo da nota** (ver dados abaixo); o gabarito oficial continua sendo A.",
        {"B": "Isomeria de função exige grupos funcionais diferentes; aqui as duas moléculas são o mesmo ácido carboxílico com a mesma hidroxila.",
         "C": "Isomeria de cadeia exige cadeias carbônicas diferentes; as duas têm a mesma cadeia de 3 carbonos.",
         "D": "Isomeria geométrica (cis-trans) exige dupla ligação C=C ou anel com dois carbonos com ligantes diferentes; não há nada disso.",
         "E": "Isomeria de compensação (metameria) é a mudança de posição de um heteroátomo na cadeia; as duas cadeias são iguais."},
        "Olhe o carbono do meio: quantos grupos diferentes estão ligados a ele? E as cunhas cheia e tracejada, o que indicam?",
        [rec("ass106", "correta", "Plataforma Assaad"), rec("bv106", "analise", "Blog do Vestibular")],
        [cl(QUI, "Compostos de Carbono", "Características gerais dos compostos orgânicos", "Isomeria óptica: carbono quiral e enantiômeros do ácido láctico"),
         cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos oxigenados", "Ácido láctico (hidroxiácido)")],
        "**Objetivo:** reconhecer isomeria óptica pela representação em cunhas e pelo carbono quiral.\n\n**O que facilita:** as fórmulas planas são idênticas, o que elimina isomeria de função, cadeia e compensação.\n\n**O que dificulta:** ler a notação de cunha (cheia e tracejada); quem não conhece pode pensar em isomeria geométrica (D).\n\n" + inep(106),
        "Monte as duas moléculas com bolinhas de massinha e palitos (quatro cores diferentes nos ligantes) e tente sobrepô-las; depois coloque uma diante de um espelho.",
        "Enantiômeros podem ter efeitos diferentes no organismo; o caso da talidomida, nos anos 1960, tornou obrigatória a análise de cada forma óptica de novos medicamentos.",
        recp("ass106", "bv106"),
        fontes(106)),
    "107": mc(
        "Uma jovem acampa num parque, perto do **carro**, de uma **árvore** e de um **quiosque de madeira**, quando chega uma tempestade com muitos relâmpagos.\n\nA pergunta: qual é a melhor forma de ela se proteger?",
        "Um carro com **carroceria metálica** funciona como uma **gaiola de Faraday**: se for atingido por um raio, as cargas se distribuem pela superfície externa do metal e escoam para o chão, enquanto o campo elétrico no interior fica praticamente nulo.\n\nPor isso, ficar **dentro do carro** (com vidros fechados, sem tocar nas partes metálicas) é a opção mais segura. Resposta **A**.",
        {"B": "A barraca é de tecido e tem hastes; não forma blindagem e pode até ter uma haste metálica apontando para cima.",
         "C": "O quiosque de madeira não é condutor contínuo: não blinda o interior, e um raio pode atingi-lo e passar pelo corpo de quem está dentro.",
         "D": "O guarda-chuva levanta uma ponta (muitas vezes metálica) acima da cabeça, o que aumenta o risco.",
         "E": "Árvores isoladas são alvos comuns de raios; a descarga pode saltar do tronco para a pessoa ao lado."},
        "Qual dos abrigos é uma \"caixa\" condutora fechada que mantém o campo elétrico do lado de fora?",
        [rec("ass107", "correta", "Plataforma Assaad"), rec("ag107", "analise", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Blindagem", "Gaiola de Faraday: carro como proteção contra raios"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Poder das pontas", "Pontas e objetos altos atraem descargas")],
        "**Objetivo:** aplicar blindagem eletrostática e poder das pontas a uma situação de segurança.\n\n**O que facilita:** o senso comum de que não se deve ficar sob árvores elimina E.\n\n**O que dificulta:** alguns alunos atribuem a segurança do carro aos pneus de borracha; o motivo correto é a carroceria metálica (blindagem).\n\n" + inep(107),
        "Embrulhe um celular em papel-alumínio e ligue para ele: ele perde o sinal; compare com o celular embrulhado em papel comum.",
        "O Brasil é um dos países com mais raios no mundo, segundo o Elat/Inpe; o grupo divulga regras de proteção para quem está ao ar livre.",
        recp("ass107", "ag107"),
        fontes(107)),
    "108": mc(
        "O **ácido acetilsalicílico** (AAS), obtido pela esterificação do ácido salicílico, tem um grupo **éster** (–O–CO–CH₃) ligado ao anel. Guardado em calor e umidade, ele se altera e libera um **odor característico**.\n\nA pergunta: que substância causa esse odor?",
        "Com umidade e calor, o grupo éster do AAS sofre **hidrólise**: a água quebra a ligação éster e devolve os reagentes da esterificação:\n\nAAS + H₂O → ácido salicílico + **CH₃COOH**\n\nO CH₃COOH é o **ácido etanoico** (ácido acético), volátil e com cheiro de **vinagre**. Resposta **C**.\n\nObservação: o INEP **descartou esta questão do cálculo da nota** (ver dados abaixo); o gabarito oficial continua sendo C.",
        {"A": "Etanol (CH₃CH₂OH) não faz parte da molécula do AAS; a parte acetila origina ácido, não álcool.",
         "B": "Etanal (aldeído) exigiria redução ou oxidação; a umidade só provoca hidrólise.",
         "D": "Etanoato de etila é outro éster, que precisaria de etanol para se formar; nada no comprimido o fornece.",
         "E": "Benzoato de etila também exigiria etanol e um ácido benzoico sem a hidroxila; não é produto de hidrólise do AAS."},
        "A umidade traz água. O que acontece com um éster na presença de água? Quais são os produtos?",
        [rec("ass108", "correta", "Plataforma Assaad")],
        [cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos oxigenados", "Hidrólise do éster do AAS liberando ácido acético"),
         cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Éster, ácido carboxílico e fenol na molécula do AAS")],
        "**Objetivo:** reconhecer a hidrólise de um éster e nomear o produto volátil.\n\n**O que facilita:** o texto lembra que o AAS vem de uma esterificação; a hidrólise é o caminho inverso.\n\n**O que dificulta:** identificar o grupo acetila e dar seu nome IUPAC (ácido etanoico).\n\n" + inep(108),
        "Peça aos alunos que cheirem um comprimido de AAS velho e um novo (ou leiam a bula sobre armazenamento) e escrevam a equação de hidrólise.",
        "Bulas e embalagens de medicamentos trazem a instrução de guardar em local seco e abaixo de 30 °C justamente para evitar reações como essa.",
        recp("ass108"),
        fontes(108)),
    "109": mc(
        "Para gelar bebidas mais rápido, põe-se **sal grosso** no gelo da caixa de isopor; o gelo derrete e as bebidas esfriam. O senso comum diz que o sal \"tira calor\" do gelo.\n\nA pergunta: do ponto de vista científico, por que o resfriamento é mais rápido?",
        "O sal dissolvido na água **abaixa a temperatura de fusão** (efeito crioscópico, uma propriedade coligativa). A mistura gelo + água salgada passa a ficar em equilíbrio abaixo de 0 °C, em torno de −5 °C a −10 °C, conforme a quantidade de sal.\n\nO gelo continua derretendo e, para isso, retira calor do ambiente e das latas; como a mistura está mais fria que 0 °C, a diferença de temperatura é maior e as bebidas esfriam mais depressa. Resposta **E**.",
        {"A": "A solubilidade do sal praticamente não varia nessa faixa de temperatura, e não é ela que explica o resfriamento.",
         "B": "A água continua sendo polar; o sal não muda essa propriedade da molécula.",
         "C": "A densidade da água salgada aumenta um pouco, mas isso não faz a mistura ficar mais fria.",
         "D": "A viscosidade varia pouco e não altera a temperatura de equilíbrio da mistura."},
        "Água pura congela a 0 °C. E a água salgada, congela a que temperatura?",
        [rec("ass109", "correta", "Plataforma Assaad"), rec("qnesc_sal_gelo", "analise", "Química Nova na Escola")],
        [cl(QUI, "Água", "Aspectos qualitativos das propriedades coligativas das soluções", "Crioscopia: sal abaixa a temperatura de fusão do gelo"),
         cl(FIS, "O calor e os fenômenos térmicos", "Mudanças de estado físico e calor latente de transformação", "Fusão do gelo retira calor das bebidas")],
        "**Objetivo:** explicar um fenômeno cotidiano por uma propriedade coligativa.\n\n**O que facilita:** o texto já avisa que a ideia de o sal \"remover calor\" é equivocada.\n\n**O que dificulta:** as alternativas citam propriedades reais da solução (densidade, viscosidade, solubilidade), que mudam um pouco mas não explicam o efeito.\n\n" + inep(109),
        "Meça a temperatura de um copo com gelo e água e, depois, com gelo, água e sal; registre a queda e compare com o tempo para gelar uma lata.",
        "O mesmo princípio é usado para derreter neve e gelo das estradas em países frios, espalhando sal nas pistas.",
        recp("ass109", "qnesc_sal_gelo"),
        fontes(109, "https://www.sbq.org.br/39ra/qnesc-sub/online/qnesc35_1/07-CCD-48-11.pdf")),
    "110": mc(
        "O **tório-230** poderia ser fonte de energia; a partícula emitida no decaimento seria bloqueada por uma caixa de aço inoxidável. A equação é:\n\n²³⁰₉₀Th → ²²⁶₈₈Ra + partícula + energia\n\nA pergunta: que partícula fica bloqueada na caixa?",
        "Conservando massa e carga:\n\n- número de massa: 230 = 226 + **A** → A = **4**;\n- número atômico: 90 = 88 + **Z** → Z = **2**.\n\nUma partícula com A = 4 e Z = 2 é um núcleo de hélio: a **partícula alfa** (⁴₂α). Ela é pesada, tem carga +2 e baixo poder de penetração, sendo facilmente bloqueada pelo aço. Resposta **A**.",
        {"B": "Beta (⁰₋₁β) não muda o número de massa; o tório perderia 0 de massa e ganharia 1 de número atômico, não daria rádio-226.",
         "C": "Um próton (¹₁p) reduziria a massa em 1 e o número atômico em 1; não fecha com 230 → 226.",
         "D": "Um nêutron (¹₀n) reduziria só a massa em 1, sem mudar o elemento.",
         "E": "Pósitron (⁰₊₁β) não altera a massa e diminui o número atômico em 1; não explica a perda de 4 na massa."},
        "Faça a conta de cima (massa) e a de baixo (carga) da equação. Que partícula tem 4 e 2?",
        [rec("ass110", "correta", "Plataforma Assaad"), rec("bv110", "analise", "Blog do Vestibular")],
        [cl(QUI, "Transformações Químicas e Energia", "Conceitos fundamentais da radioatividade", "Emissão alfa: balanço de massa e carga"),
         cl(QUI, "Transformações Químicas e Energia", "Desintegração radioativa e radioisótopos", "Poder de penetração das radiações")],
        "**Objetivo:** identificar a partícula emitida a partir da equação nuclear.\n\n**O que facilita:** a conta é direta (diferenças 4 e 2).\n\n**O que dificulta:** lembrar a notação das outras partículas para descartá-las.\n\n" + inep(110),
        "Monte uma tabela com alfa, beta e gama: composição, carga, massa e o material que as bloqueia (papel, alumínio, chumbo/concreto).",
        "Reatores de sal fundido com tório são pesquisados na China e na Índia como alternativa ao urânio, por gerarem menos resíduos de longa duração.",
        recp("ass110", "bv110"),
        fontes(110)),
}

salvar(PROVA, F)

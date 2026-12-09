#!/usr/bin/env python3
"""ENEM 2018, reaplicação/PPL, 2º dia (caderno 19, azul): fichas das questões 91 a 100."""
from base import cl, mc, novo, rec, recp, salvar
from r2018rea_D2_comum import inep

PROVA = "2018_reaplicacao_D2_CD19"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão, atribuídas a cada questão (ENEM 2018 PPL, caderno azul)
ASS = {
    91: "https://plataformaassaad.com.br/questao-91-caderno-azul-do-enem-ppl-2018/",
    92: "https://plataformaassaad.com.br/?p=23170",
    93: "https://plataformaassaad.com.br/?p=23171",
    94: "https://plataformaassaad.com.br/questao-94-caderno-azul-do-enem-ppl-2018/",
    95: "https://plataformaassaad.com.br/questao-95-caderno-azul-do-enem-ppl-2018/",
    96: "https://plataformaassaad.com.br/?p=23169",
    97: "https://plataformaassaad.com.br/?p=23174",
    98: "https://plataformaassaad.com.br/?p=23176",
    99: "https://plataformaassaad.com.br/?p=23175",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

# resoluções do Projeto Agatha cujo título traz "enem 2018 ppl" e o início do enunciado
AG = {
    91: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletrostatica/05-enem-2018-ppl-com-o-avanco-das-multifuncoes-dos-dispositivos-eletronicos-portateis-gerenciamento-equipamentos.php",
    93: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/programas-de-saude-1/13-enem-2018-ppl-uma-idosa-residente-em-uma-cidade-do-interior-do-pais-foi-levada-a-um-hospital-por-sua-neta-ao.php",
    97: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/fotossintese/04-enem-2018-ppl-no-seculo-xvii-um-cientista-alemao-chamado-jan-baptista-van-helmont-fez-a-seguinte-experiencia-para.php",
    99: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/evolucao/11-enem-2018-ppl-o-sucesso-adaptativo-dos-repteis-relaciona-se-dentre-outros-fatores-ao-surgimento-de-um.php",
    100: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/cinematica/10-enem-2018-ppl-um-piloto-testa-um-carro-em-uma-reta-longa-de-um-autodromo-a-posicao-do-carro-nessa-reta-em-funcao-do.php",
}
for n, u in AG.items():
    novo(f"ag{n}", f"ENEM 2018 PPL, questão {n} (caderno azul): resolução do Projeto Agatha", u, "comentario")

novo("ms_filariose", "Filariose linfática (elefantíase): transmissão e prevenção (Ministério da Saúde)",
     "https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/f/elefantiase", "artigo")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG) if n in d) + extra


F = {
    "91": mc(
        "O manual de um celular diz que a bateria fornece uma carga de **1 500 mAh** (miliampère-hora).\n\nA pergunta: quanto é essa carga em **coulomb**?",
        "Carga = corrente × tempo (Q = i·Δt). A unidade mAh já é um produto de corrente por tempo; basta passar para o SI:\n\n- 1 500 mA = **1,5 A**;\n- 1 h = **3 600 s**.\n\nQ = 1,5 A × 3 600 s = **5 400 C**. Resposta **C**.",
        {"A": "90 = 1,5 × 60: converteu a hora em 60 (minutos), não em 3 600 segundos (conta conferida).",
         "B": "1 500 é só o número do manual, sem conversão nenhuma: mAh não é coulomb.",
         "D": "90 000 = 1 500 × 60: não converteu mA em A e ainda usou 60 em vez de 3 600 (conferido).",
         "E": "5 400 000 = 1 500 × 3 600: converteu a hora, mas esqueceu que o \"m\" de mA vale 1/1 000 (conferido)."},
        "mAh é \"corrente × tempo\". Passe a corrente para ampère e o tempo para segundo.",
        [rec("ass91", "correta", "Plataforma Assaad"), rec("ag91", "analise", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Carga elétrica e corrente elétrica", "Carga de bateria: conversão de mAh para coulomb (Q = i·Δt)"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Sistema Internacional de Unidades", "Prefixo mili e conversão de hora em segundo")],
        "**Objetivo:** usar Q = i·Δt e converter unidades para o SI.\n\n**O que facilita:** a conta é curta (1,5 × 3 600).\n\n**O que dificulta:** são duas conversões (mili e hora); cada alternativa errada corresponde a esquecer uma delas ou a trocar 3 600 por 60, todas conferidas em Python.\n\n" + inep(91),
        "Peça aos alunos que leiam a capacidade da bateria do próprio celular (em mAh) e convertam para coulomb; depois estimem quantas horas ela dura com uma corrente média de 300 mA.",
        "Celulares atuais têm baterias de 4 000 a 5 000 mAh, mais que o triplo do valor da questão; a carga rápida usa correntes e tensões maiores para encher a bateria em menos tempo.",
        recp("ass91", "ag91"),
        fontes(91)),
    "92": mc(
        "Depois do acidente de Fukushima (2011), foi liberado **iodo-131**, cuja **meia-vida é de 8 dias**.\n\nA pergunta: em quanto tempo a massa desse material cai para **1/16** da massa inicial?",
        "A cada meia-vida, a massa cai pela metade:\n\n1 → 1/2 → 1/4 → 1/8 → **1/16**\n\nSão **4 meias-vidas** (porque 2⁴ = 16). Tempo = 4 × 8 dias = **32 dias**. Resposta **D**.",
        {"A": "8 dias é uma única meia-vida: a massa cai só para 1/2.",
         "B": "16 dias = 2 meias-vidas: a massa cai para 1/4.",
         "C": "24 dias = 3 meias-vidas: a massa cai para 1/8 (parou uma etapa antes).",
         "E": "128 = 16 × 8: multiplicou o denominador 16 pela meia-vida, como se fossem 16 meias-vidas (conferido); nesse tempo a massa cairia para 1/65 536."},
        "Conte quantas vezes é preciso dividir por 2 para chegar a 1/16.",
        [rec("ass92", "correta", "Plataforma Assaad")],
        [cl(QUI, "Transformações Químicas e Energia", "Desintegração radioativa e radioisótopos", "Meia-vida do iodo-131: número de meias-vidas até 1/16"),
         cl(QUI, "Energias Químicas no Cotidiano", "Vantagens e desvantagens do uso de energia nuclear", "Acidente de Fukushima e liberação de radioisótopos")],
        "**Objetivo:** aplicar o conceito de meia-vida (decaimento exponencial).\n\n**O que facilita:** 16 é potência de 2 e a meia-vida é dada.\n\n**O que dificulta:** confundir a fração restante (1/16) com o número de meias-vidas leva a 16 × 8 = 128 dias (E), conferido.\n\n" + inep(92),
        "Simule o decaimento com moedas ou dados: a cada rodada, retire os que caírem \"cara\" e conte quantas rodadas são necessárias para restar cerca de 1/16.",
        "O iodo-131 também é usado na medicina, no tratamento do hipertireoidismo e do câncer de tireoide; a meia-vida curta faz com que a radiação no corpo diminua em poucas semanas.",
        recp("ass92"),
        fontes(92)),
    "93": mc(
        "Uma idosa tem **elefantíase (filariose linfática)**: inchaço crônico por bloqueio dos vasos linfáticos. A neta pergunta ao médico como se prevenir.\n\nA pergunta: qual orientação o médico deu?",
        "A filariose linfática é causada pelo verme *Wuchereria bancrofti*, cujas larvas são transmitidas pela **picada do mosquito *Culex*** (pernilongo, muriçoca). Ela não passa de pessoa para pessoa por contato, nem é hereditária.\n\nPortanto, a prevenção é evitar a picada: **repelentes, telas e mosquiteiros**, além do combate aos criadouros. Resposta **A**.",
        {"B": "Contágio pela água de rios e lagoas é o da **esquistossomose** (cercárias que penetram na pele), não o da filariose.",
         "C": "A filariose não é transmitida por grandes mamíferos de zoológico; o ser humano é o hospedeiro definitivo e o mosquito, o vetor.",
         "D": "A doença é **infecciosa**, causada por um verme; não é hereditária, e exames periódicos não previnem a infecção.",
         "E": "Dieta e exercícios não impedem a infecção; o inchaço vem do bloqueio linfático pelos vermes adultos, não do sedentarismo."},
        "Quem leva as larvas do verme de uma pessoa para outra?",
        [rec("ass93", "correta", "Plataforma Assaad"), rec("ag93", "analise", "Projeto Agatha"),
         rec("ms_filariose", "dica", "Ministério da Saúde")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Filariose linfática: transmissão pelo Culex e prevenção"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Parasitismo e vetor biológico")],
        "**Objetivo:** associar a filariose ao seu vetor e à profilaxia correspondente.\n\n**O que facilita:** as alternativas são bem diferentes entre si; só A fala em vetor.\n\n**O que dificulta:** quem confunde verminoses pode marcar B (esquistossomose) ou achar que o inchaço é hereditário (D).\n\n" + inep(93),
        "Monte um quadro com verminoses (filariose, esquistossomose, ascaridíase, ancilostomíase): agente, forma de contágio e prevenção.",
        "O Brasil recebeu da OMS, em 2024, a certificação de eliminação da filariose linfática como problema de saúde pública; os últimos focos ficavam na região metropolitana do Recife.",
        recp("ass93", "ag93", "ms_filariose"),
        fontes(93, "https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/f/elefantiase")),
    "94": mc(
        "A goiabeira tem **22 cromossomos** nas células somáticas (diploides, 2n). Nas angiospermas, o gameta é haploide e o tecido de reserva da semente (endosperma) é **triploide**.\n\nA pergunta: quantos cromossomos há na **oosfera**, no **zigoto** e no **endosperma**?",
        "Com 2n = 22, temos **n = 11**:\n\n- **Oosfera** (gameta feminino): n = **11**.\n- **Zigoto** (oosfera + núcleo espermático): 2n = **22**.\n- **Endosperma** (2 núcleos polares + 1 núcleo espermático): 3n = **33**.\n\nResposta **B** (11, 22, 33).",
        {"A": "Põe 22 na oosfera: tratou o gameta como diploide. Gametas são haploides (11).",
         "C": "Põe 22 no gameta e 44 no zigoto, como se o número somático fosse n; e ainda 33 no endosperma, que não combina com esses valores.",
         "D": "Acerta oosfera e zigoto, mas 44 seria 4n; o endosperma das angiospermas é triploide (3 × 11 = 33).",
         "E": "Acerta oosfera e zigoto, mas trata o endosperma como diploide (22); ele vem da fusão de três núcleos haploides."},
        "Ache primeiro n (metade de 22). Depois conte quantos conjuntos n há em cada célula.",
        [rec("ass94", "correta", "Plataforma Assaad")],
        [cl(BIO, "Identidade dos seres vivos", "Tipos de ciclo de vida", "Dupla fecundação das angiospermas: oosfera (n), zigoto (2n), endosperma (3n)"),
         cl(BIO, "Moléculas, células e tecidos", "Divisão celular", "Ploidia de gametas e células somáticas")],
        "**Objetivo:** aplicar a dupla fecundação das angiospermas ao número de cromossomos.\n\n**O que facilita:** o próprio texto diz quais células são diploides, haploides e triploides.\n\n**O que dificulta:** lembrar que \"22\" já é o número diploide (2n), e não n.\n\n" + inep(94),
        "Desenhe o saco embrionário com as oito células e peça que os alunos sigam cada núcleo espermático do tubo polínico até o zigoto e o endosperma.",
        "O endosperma triploide é a parte que comemos em grãos como milho, arroz e trigo; é dele que vem a farinha.",
        recp("ass94"),
        fontes(94)),
    "95": mc(
        "O **fitato**, presente em cereais, liga-se a minerais (como cálcio), proteínas e amido, formando complexos **insolúveis** que animais monogástricos não digerem. Por isso, rações recebem a enzima **fitase**. A figura mostra a fitase cortando as ligações do fitato com os grupos fosfato, o cálcio, a proteína e o amido.\n\nA pergunta: a adição de fitase aumenta o quê?",
        "A figura mostra a fitase **quebrando as ligações** que prendem cálcio, fósforo (fosfatos), proteína e amido ao fitato. Livres desses complexos insolúveis, esses componentes podem ser digeridos e absorvidos.\n\nOu seja, a enzima aumenta a **disponibilidade de nutrientes** para o animal. Resposta **B**.",
        {"A": "A fitase age sobre o fitato e seus complexos; nada no esquema envolve a formação ou eliminação de excretas nitrogenadas (ureia, ácido úrico).",
         "C": "Enzimas atuam como catalisadores de quebra de ligações específicas; a fitase não desnatura proteínas. Ao contrário, ela libera a proteína para ser digerida.",
         "D": "A fitase **degrada** o fitato; não aumenta sua assimilação. O objetivo é justamente desfazer o fitato.",
         "E": "O amido é um dos nutrientes liberados, mas a alternativa é restrita demais: a enzima também libera minerais, fosfato e proteínas. A alternativa B abrange o efeito todo."},
        "Na figura, o que a fitase \"solta\" do fitato? Esses componentes estavam disponíveis antes?",
        [rec("ass95", "correta", "Plataforma Assaad")],
        [cl(BIO, "Moléculas, células e tecidos", "Aspectos gerais do metabolismo celular", "Ação enzimática da fitase e liberação de nutrientes"),
         cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Enzimas como aditivo em rações animais")],
        "**Objetivo:** interpretar um esquema de ação enzimática e deduzir sua consequência nutricional.\n\n**O que facilita:** o texto já diz que o fitato forma complexos indigeríveis.\n\n**O que dificulta:** E é parcialmente verdadeira (amido é liberado); o aluno precisa escolher a alternativa que abrange todo o efeito.\n\n" + inep(95),
        "Discuta outros exemplos de \"antinutrientes\" (fitato, oxalato, taninos) e como o deixar de molho, a fermentação ou enzimas reduzem seus efeitos.",
        "Rações com fitase também reduzem a quantidade de fósforo nas fezes de suínos e aves, diminuindo a poluição de rios por nutrientes (eutrofização).",
        recp("ass95", "eutrofizacao"),
        fontes(95)),
    "96": mc(
        "A atorvastatina cálcica (**1 154 g/mol**) é produzida a partir do éster C₇H₁₂O₃ (**144 g/mol**), na proporção **1 : 1** em mol, com **rendimento global de 20%**.\n\nA pergunta: que massa de atorvastatina cálcica se obtém a partir de **100 g** do éster?",
        "**1. Mols de éster:** 100 ÷ 144 ≈ **0,694 mol**.\n\n**2. Produto teórico (1 : 1):** 0,694 mol × 1 154 g/mol ≈ **801 g**.\n\n**3. Rendimento de 20%:** 0,20 × 801 ≈ **160 g**. Resposta **C**.\n\n(Conferido em Python: 100/144 × 1154 × 0,2 = 160,3.)",
        {"A": "20 = 20% de 100 g: tratou a proporção 1 : 1 como se fosse em massa, ignorando as massas molares (conferido).",
         "B": "29 ≈ 28,8 = 20% de 144: aplicou o rendimento à massa molar do éster, sem calcular a massa de produto (conferido).",
         "D": "202 = 0,20 × (1 154 − 144) (conferido em Python): subtrair as massas molares não tem sentido químico; nenhum raciocínio de estequiometria leva a esse valor.",
         "E": "231 ≈ 230,8 = 20% de 1 154: aplicou o rendimento a 1 mol de produto, como se 100 g de éster fossem 1 mol (conferido)."},
        "Transforme 100 g de éster em mol, use 1 : 1 para achar o produto teórico e só no fim aplique os 20%.",
        [rec("ass96", "correta", "Plataforma Assaad")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Estequiometria com rendimento: massa de produto a partir da massa do reagente"),
         cl(QUI, "Representação das transformações químicas", "Grandezas Químicas: massa, volume, mol, massa molar, constante de Avogadro", "Conversão de massa em quantidade de matéria")],
        "**Objetivo:** fazer cálculo estequiométrico com rendimento.\n\n**O que facilita:** as massas molares são dadas e a proporção é 1 : 1.\n\n**O que dificulta:** a armadilha principal é aplicar 20% diretamente à massa do éster (20 g, A) ou à massa molar do produto (231 g, E), ambas conferidas. A origem de D (202) só aparece subtraindo massas molares, conta sem sentido químico.\n\n" + inep(96),
        "Resolva a questão em tabela de três linhas (mol, massa teórica, massa real) e compare com a regra de três direta; discuta por que o rendimento entra só no fim.",
        "Estatinas como a atorvastatina estão entre os remédios mais vendidos do mundo; rotas de síntese mais eficientes reduzem o custo e os resíduos da produção.",
        recp("ass96", "hipercolesterolemia"),
        fontes(96)),
    "97": mc(
        "No século XVII, **van Helmont** plantou uma muda de salgueiro de **2,5 kg** em **100 kg de terra seca**, regando só com água. Após 5 anos, a terra ainda pesava **100 kg** e a planta, **80 kg**.\n\nA pergunta: que ideia equivocada do senso comum esse resultado permite contestar?",
        "Se a planta \"comesse\" a terra, o solo teria perdido cerca de 77,5 kg. Mas a terra **não perdeu massa**. Logo, a matéria da planta **não veio do solo**.\n\nO experimento contesta a ideia de que as plantas **absorvem matéria orgânica do solo** para formar seu corpo. (Hoje sabemos que quase toda essa massa vem do CO₂ do ar e da água, pela fotossíntese.) Resposta **C**.",
        {"A": "Absorver CO₂ do ar é o que de fato acontece; não é uma ideia equivocada. E van Helmont nem mediu gases.",
         "B": "Usar a luz como fonte de energia também é correto, e o experimento não testou a luz.",
         "D": "A água constitui parte do corpo da planta (van Helmont, aliás, concluiu que tudo vinha da água); não é um equívoco do senso comum que o experimento derrube.",
         "E": "Produzir oxigênio na luz é verdadeiro e não foi medido no experimento."},
        "O que aconteceu com a massa da terra? E o que o senso comum diz que a planta tira dela?",
        [rec("ass97", "correta", "Plataforma Assaad"), rec("ag97", "analise", "Projeto Agatha")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Origem da massa vegetal: experimento de van Helmont"),
         cl(BIO, "Origem e evolução da vida", "A biologia como ciência: história, métodos, técnicas e experimentação", "Experimento histórico e refutação de hipóteses")],
        "**Objetivo:** interpretar um experimento histórico e identificar qual hipótese ele refuta.\n\n**O que facilita:** os números (terra com massa constante) apontam diretamente para C.\n\n**O que dificulta:** as outras alternativas são afirmações verdadeiras; o aluno precisa notar que a pergunta pede uma ideia **equivocada** que o experimento contesta.\n\n" + inep(97),
        "Reproduza em pequena escala: feijão em vaso com terra seca pesada, regado só com água; pese a terra seca no início e no fim.",
        "A mesma ideia explica o sequestro de carbono por florestas: a madeira é feita principalmente de carbono vindo do CO₂ do ar.",
        recp("ass97", "ag97", "sequestro_c"),
        fontes(97)),
    "98": mc(
        "O **sulfato de bário** (BaSO₄), pouco solúvel, é usado como contraste em radiografias. Em água, estabelece o equilíbrio:\n\nBaSO₄(s) ⇌ Ba²⁺(aq) + SO₄²⁻(aq)\n\nO íon **Ba²⁺** é tóxico e não deve ser absorvido.\n\nA pergunta: em que meio a suspensão deve ser preparada para garantir a segurança?",
        "Queremos o **mínimo de Ba²⁺** dissolvido. Pelo **efeito do íon comum** (princípio de Le Chatelier), acrescentar SO₄²⁻ desloca o equilíbrio para a esquerda, para a formação de BaSO₄ sólido, e a concentração de Ba²⁺ cai.\n\nUma solução de **sulfato de potássio** (K₂SO₄), sal muito solúvel, fornece bastante SO₄²⁻ e o K⁺ não é tóxico nessas condições. Resposta **E**.",
        {"A": "Em água destilada, o BaSO₄ se dissolve até o limite da sua solubilidade; não há nada que diminua o Ba²⁺ livre.",
         "B": "O soro fisiológico (NaCl) não tem íon comum com o BaSO₄; não desloca o equilíbrio a favor da segurança.",
         "C": "BaCl₂ fornece **mais Ba²⁺**, justamente o íon tóxico; seria o pior meio (foi um erro desse tipo que causou o caso Celobar).",
         "D": "BaSO₄ é pouco solúvel, então uma \"solução de BaSO₄\" quase não acrescenta íons; e qualquer Ba²⁺ a mais é indesejado."},
        "Para diminuir a concentração de Ba²⁺, que íon você deve acrescentar ao equilíbrio?",
        [rec("ass98", "correta", "Plataforma Assaad")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Fatores que alteram o sistema em equilíbrio", "Efeito do íon comum na solubilidade do BaSO₄"),
         cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Solubilidade de sal pouco solúvel")],
        "**Objetivo:** aplicar o princípio de Le Chatelier (efeito do íon comum) a uma situação de saúde.\n\n**O que facilita:** o texto deixa claro que o Ba²⁺ é o vilão.\n\n**O que dificulta:** perceber que o íon a acrescentar é o sulfato, e não o bário (C e D), e que água e soro não ajudam.\n\n" + inep(98),
        "Relembre o caso Celobar (2003), em que um contraste contaminado com carbonato de bário, solúvel no ácido do estômago, causou mortes; discuta controle de qualidade de medicamentos.",
        "Contrastes à base de bário continuam em uso em exames do trato digestivo; a Anvisa regula a pureza desses produtos.",
        recp("ass98"),
        fontes(98)),
    "99": mc(
        "Os répteis desenvolveram uma **pele com queratina**, que reduz a perda de água.\n\nA pergunta: por que essa característica seria **prejudicial em anfíbios**?",
        "Os anfíbios fazem boa parte das trocas gasosas pela **pele** (respiração cutânea), que é fina, úmida e muito vascularizada. Seus **pulmões são simples**, com pouca superfície de troca, e não dão conta sozinhos.\n\nUma pele queratinizada e impermeável bloquearia a respiração cutânea, causando problemas **respiratórios**. Resposta **E**.",
        {"A": "O coração de três cavidades dos anfíbios não depende da pele; a queratina não muda a força de contração do coração.",
         "B": "A queratina reduziria a perda de água, não aumentaria a produção de urina; não há relação com a capacidade renal.",
         "C": "A pele não participa da absorção de alimentos, que ocorre no intestino.",
         "D": "Uma camada de queratina não deixa o animal significativamente mais pesado nem afeta o esqueleto."},
        "Em anfíbios, que função importante a pele fina e úmida cumpre, além de proteger?",
        [rec("ass99", "correta", "Plataforma Assaad"), rec("ag99", "analise", "Projeto Agatha")],
        [cl(BIO, "Identidade dos seres vivos", "Evolução e padrões anatômicos e fisiológicos observados nos seres vivos", "Respiração cutânea dos anfíbios versus pele queratinizada dos répteis"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Adaptações à vida terrestre")],
        "**Objetivo:** relacionar estrutura (pele) e função (troca gasosa) em anfíbios.\n\n**O que facilita:** só uma alternativa liga pele a uma função que de fato depende dela.\n\n**O que dificulta:** as alternativas citam características reais dos anfíbios (coração tricavitário), o que pode distrair.\n\n" + inep(99),
        "Compare em tabela pele, respiração e reprodução de anfíbios e répteis, mostrando como cada traço reptiliano permitiu a vida longe da água.",
        "A dependência da pele permeável torna os anfíbios muito sensíveis à poluição e a doenças de pele como a quitridiomicose, que causou declínio de muitas espécies no mundo.",
        recp("ass99", "ag99", "queratina"),
        fontes(99)),
    "100": mc(
        "Um carro anda numa reta. O gráfico mostra a **posição em função do tempo**: a curva sobe devagar em **K**, fica muito inclinada em **L**, atinge o ponto mais alto (topo achatado) em **M**, depois desce suavemente passando por **N** e volta a subir.\n\nA pergunta: em que pontos a velocidade do carro é **menor** e **maior**, respectivamente?",
        "No gráfico posição × tempo, a **velocidade é a inclinação** da curva (a tangente) em cada ponto.\n\n- Em **M**, o topo da curva é horizontal: inclinação zero, o carro está momentaneamente **parado** (velocidade menor).\n- Em **L**, a curva é a mais íngreme: maior inclinação, **maior velocidade**.\n\nResposta **C** (M e L).",
        {"A": "Em K a inclinação é pequena mas não nula, e em M ela é zero: M tem a menor velocidade, não a maior.",
         "B": "Em N o carro volta (inclinação negativa, mas com módulo moderado), e K não é o trecho mais íngreme; L é.",
         "D": "Acerta L como a maior, mas N não tem a menor velocidade: em N o carro se move (para trás). Mesmo quem pensa no valor com sinal deve notar que a pergunta trata da rapidez do carro, e em M ela é zero.",
         "E": "M tem velocidade zero; não pode ser o ponto de maior velocidade."},
        "Velocidade é a inclinação da curva posição × tempo. Onde a curva fica \"deitada\"? Onde fica \"em pé\"?",
        [rec("ag100", "correta", "Projeto Agatha")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Descrições do movimento e sua interpretação: quantificação do movimento e sua descrição matemática e gráfica", "Velocidade como inclinação do gráfico posição × tempo"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura de gráfico e reta tangente")],
        "**Objetivo:** ler a velocidade como inclinação em um gráfico s × t.\n\n**O que facilita:** M é claramente um topo (inclinação zero) e L, o trecho mais íngreme.\n\n**O que dificulta:** confundir posição alta com velocidade alta (leva a E) ou usar a velocidade com sinal (N tem velocidade negativa, o que leva a D). O gabarito considera a rapidez (módulo); em M ela é zero.\n\n" + inep(100),
        "Peça aos alunos que andem em frente a um sensor de movimento (ou gravem um vídeo) e esbocem o gráfico s × t, marcando onde pararam e onde andaram mais rápido.",
        "Equipes de automobilismo usam telemetria que registra posição e velocidade em cada ponto da pista para ajustar frenagens e acelerações.",
        recp("ag100"),
        fontes(100)),
}

salvar(PROVA, F)

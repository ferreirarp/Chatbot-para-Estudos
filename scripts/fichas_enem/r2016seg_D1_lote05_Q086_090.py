#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 1º dia (caderno 2, amarelo): fichas das questões 86 a 90 (Ciências da Natureza).

Contas conferidas em Python antes de gravar:
- Q90: m = 0,50 + 0,50 = 1,0 kg; M = 4,0 N / 1,6 m/s² = 2,5 kg; M/m = 2,5; m/M = 0,4 (C); 1/4 = 0,25 (E).
"""
from base import cl, mc, salvar
from r2016seg_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar, topico

# Firecrawl sem créditos em 31/12/2026: endereços do Descomplica vistos no WebSearch (31/12; 1 busca deste lote; Q86,
# Q87, Q89 e Q90 vindos das buscas dos lotes 1 a 3), casados pelo começo do enunciado (o site numera pelo caderno azul).
# Letra só em resumo automático (Q88 "controle biológico"; as outras sem letra): todas com sem_letra=True.
for _k, _f in (("86", "nos-anos-1990-verificou-se-que-o-rio-potomac-situado-no-estado-norte-americano-de-maryland/"),
               ("87", "para-um-salto-no-grand-canyon-usando-motos-dois-paraquedistas-vao-utilizar-uma-moto-cada/"),
               ("88", "uma-nova-estrategia-para-o-controle-da-dengue-foi-apresentada-durante-o-congresso-internacional/"),
               ("89", "bauxita-e-o-minerio-utilizado-na-fabricacao-aluminio-qual-apresenta-al2o3-alumina/"),
               ("90", "figura-mostra-uma-balanca-de-bracos-iguais-em-equilibrio-na-terra-onde-foi-colocada-uma-massa/")):
    registrar(_k, _f, sem_letra=True)

AGUA = "Água"
QTEC = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
MAT = "Materiais, suas propriedades e usos"
EQ = "Transformação Química e Equilíbrio"
ECO = "Ecologia e ciências ambientais"
QVIDA = "Qualidade de vida das populações humanas"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
UNIV = "A Mecânica e o funcionamento do Universo"


def T(prefixo):
    return topico("CN", prefixo)


F = {
    "86": mc(
        "Nos anos 1990, parte do rio Potomac, nos Estados Unidos, tinha águas muito ácidas por receber o efluente de uma mina de carvão desativada, com **ácido sulfúrico** (H₂SO₄). A água era límpida, mas sem vida. Alguns quilômetros adiante, instalou-se uma fábrica de papel e celulose que usa **hidróxido de sódio** (NaOH) e **carbonato de sódio** (Na₂CO₃). A partir do ponto em que a fábrica lança seus rejeitos, a vida aquática voltou.\n\nA pergunta: o que explica o retorno da vida aquática?",
        "O NaOH é uma **base**, e o Na₂CO₃ é um sal de caráter **básico**. Ao chegar ao rio, eles reagem com o ácido sulfúrico numa **neutralização**, por exemplo:\n\nH₂SO₄ + 2 NaOH → Na₂SO₄ + 2 H₂O\n\nA **acidez da água diminui**, e o pH volta a valores compatíveis com a vida. Resposta **D**.",
        {"A": "A diluição sozinha teria pouco efeito; o que muda o pH é a reação entre o ácido e as substâncias básicas do efluente.",
         "B": "O sulfato de sódio formado é solúvel; o sulfato não precipita, e não é ele que tornava a água sem vida.",
         "C": "O ácido sulfúrico não é biodegradado: ele é neutralizado por uma reação química.",
         "E": "O ácido sulfúrico praticamente não evapora nas condições do rio."},
        "O efluente da mina é ácido. O que há no efluente da fábrica? Que reação acontece entre os dois?",
        recs("86"),
        [cl(QUI, AGUA, T("Principais propriedades dos ácidos e bases"), "Neutralização de efluente ácido"),
         cl(QUI, QTEC, T("Poluição e tratamento de água"), "Drenagem ácida de mina")],
        prof("86",
             "reconhecer a neutralização do ácido sulfúrico pelas substâncias básicas do efluente da fábrica.",
             "o texto informa o ácido de um lado e as bases do outro.",
             "o aluno precisa reconhecer o Na₂CO₃ como substância de caráter básico; A atrai quem pensa só no efeito da quantidade de água.",
             "A H10 pede analisar perturbações ambientais, identificando fontes, transporte e(ou) destino dos poluentes ou prevendo efeitos em sistemas naturais, produtivos ou sociais; aqui o passo decisivo é prever o destino do ácido da mina ao encontrar o efluente básico da fábrica."),
        "Use um indicador (como o extrato de repolho roxo) para mostrar a mudança de cor de uma solução de vinagre quando se acrescenta, aos poucos, bicarbonato ou carbonato de sódio.",
        "A drenagem ácida de minas também ocorre no Brasil, em regiões carboníferas como o sul de Santa Catarina, e exige tratamento das águas antes do descarte.",
        recsp("86"),
        fontes("86")),
    "87": mc(
        "Dois paraquedistas vão saltar no Grand Canyon, cada um com uma moto; uma das motos tem **massa três vezes maior** que a outra. As duas pistas são idênticas, e as motos deixam a pista **horizontalmente e ao mesmo tempo**. Os paraquedistas abandonam as motos, que caem praticamente **sem resistência do ar**.\n\nA pergunta: por que as motos chegam ao solo ao mesmo tempo?",
        "Sem resistência do ar, a única força sobre cada moto é o **peso** (P = m × g). Pela segunda lei de Newton, a aceleração é a = P ÷ m = **g**, a mesma para as duas, qualquer que seja a massa. Como as duas começam a cair da mesma altura, sem velocidade vertical e com a **mesma aceleração**, levam o mesmo tempo até o solo. Resposta **D**.",
        {"A": "Inércia depende da massa; as massas são diferentes, então as inércias também são.",
         "B": "A força resultante é o peso, e o peso da moto mais pesada é três vezes maior.",
         "C": "A quantidade de movimento (massa × velocidade) é diferente, porque as massas são diferentes.",
         "E": "A velocidade horizontal não interfere no tempo de queda; o que decide é o movimento vertical."},
        "Sem resistência do ar, a aceleração de queda depende da massa?",
        recs("87"),
        [cl(FIS, MOV, T("Casos especiais de movimentos"), "Lançamento horizontal e queda livre"),
         cl(FIS, UNIV, T("Aceleração gravitacional"), "Aceleração de queda independente da massa")],
        prof("87",
             "explicar que corpos de massas diferentes caem juntos, sem resistência do ar, porque têm a mesma aceleração.",
             "o enunciado elimina a resistência do ar e iguala as condições de lançamento.",
             "E atrai porque a velocidade horizontal é de fato igual, mas não é ela que determina o tempo de queda; B confunde força com aceleração.",
             "A H20 pede caracterizar causas ou efeitos dos movimentos de partículas, substâncias, objetos ou corpos celestes; aqui o passo decisivo é identificar a aceleração da gravidade, igual para as duas motos, como causa da queda simultânea."),
        "Solte juntos, da mesma altura, uma bola de borracha e uma bolinha de gude; depois, uma folha de papel aberta e outra amassada, para separar o efeito da massa do efeito da resistência do ar.",
        "Na missão Apollo 15 (1971), um astronauta soltou na Lua um martelo e uma pena ao mesmo tempo, e os dois chegaram juntos ao solo, porque lá não há ar.",
        recsp("87"),
        fontes("87")),
    "88": mc(
        "Uma nova estratégia contra a dengue foi apresentada em 2012: introduzir nas populações do mosquito *Aedes aegypti* a bactéria **Wolbachia**, encontrada naturalmente em insetos. Dentro do mosquito, a bactéria age como uma \"vacina\": estimula o sistema imunológico e **bloqueia a multiplicação do vírus** da dengue.\n\nA pergunta: qual é o conceito fundamental dessa estratégia?",
        "A estratégia usa um **ser vivo** (a bactéria Wolbachia) para combater um problema causado por outros seres vivos: a transmissão do vírus pelo mosquito. Usar organismos para controlar pragas, vetores ou doenças, no lugar de produtos químicos, é o **controle biológico**. Resposta **E**.",
        {"A": "Não há produção de cópias geneticamente idênticas de um organismo.",
         "B": "A relação entre a Wolbachia e o mosquito pode ter aspectos de associação entre espécies, mas o conceito central da estratégia é usar um organismo para controlar a transmissão da doença.",
         "C": "A estratégia não se baseia em um parasita prejudicando o hospedeiro; o efeito buscado é bloquear o vírus.",
         "D": "A bactéria é introduzida inteira no mosquito; não se transfere um gene de uma espécie para outra."},
        "A estratégia usa um produto químico ou um ser vivo para combater a doença? Como se chama esse tipo de estratégia?",
        recs("88"),
        [cl(BIO, QVIDA, T("Principais doenças"), "Dengue e controle do vetor"),
         cl(BIO, ECO, T("Interações entre os seres vivos"), "Controle biológico com Wolbachia")],
        prof("88",
             "reconhecer o controle biológico numa estratégia que usa uma bactéria para bloquear a transmissão da dengue.",
             "o texto destaca a abordagem \"natural\", sem produtos químicos.",
             "B e C usam conceitos de relações ecológicas que parecem caber na situação; D atrai quem associa qualquer técnica nova à engenharia genética.",
             "A H11 pede reconhecer benefícios, limitações e aspectos éticos da biotecnologia, considerando estruturas e processos biológicos envolvidos em produtos biotecnológicos; aqui o passo decisivo é identificar a estratégia com Wolbachia como controle biológico, distinto da transgênese."),
        "Peça que os grupos comparem três formas de combater o Aedes aegypti (inseticida, eliminação de criadouros e Wolbachia), listando vantagens e limitações de cada uma.",
        "O método com Wolbachia é aplicado no Brasil pela Fiocruz, em parceria com o World Mosquito Program, em várias cidades.",
        recsp("88"),
        fontes("88")),
    "89": mc(
        "A **bauxita** é o minério do alumínio e contém Al₂O₃ (alumina). Depois de triturado e lavado, o minério é misturado a uma solução de **NaOH** (etapa A). A parte sólida é descartada, e a solução recebe **pequenos cristais de alumina**, de onde sedimenta um sólido (etapa B). O sólido é aquecido até virar um pó branco de alumina, que é fundido e passa por eletrólise.\n\nA pergunta: quais são as funções das etapas A e B, nessa ordem?",
        "**Etapa A:** a solução de NaOH **dissolve a alumina** (e algumas outras substâncias); as impurezas que não se dissolvem formam a parte sólida, descartada.\n\n**Etapa B:** os pequenos cristais adicionados servem de \"semente\" e **induzem a precipitação** do composto de alumínio, que sedimenta como sólido.\n\nResposta **B**.",
        {"A": "Na etapa A não há oxidação: a base dissolve a alumina; e na etapa B não há redução seletiva, mas precipitação.",
         "C": "A etapa A dissolve a alumina, e não solidifica impurezas \"alcalinas\"; a solução alcalina é o próprio NaOH.",
         "D": "O NaOH não é usado para neutralizar o solo do minério, e os cristais de alumina não são catalisadores de reação.",
         "E": "As etapas não rompem ligações da alumina nem mudam o calor de formação do alumínio; elas separam a alumina das impurezas."},
        "O que acontece com a alumina quando entra em contato com a solução de NaOH? Para que servem os cristais colocados na solução?",
        recs("89"),
        [cl(QUI, QTEC, T("Mineração e Metalurgia"), "Purificação da bauxita (processo Bayer)"),
         cl(QUI, MAT, T("Misturas: tipos"), "Dissolução seletiva e precipitação")],
        prof("89",
             "identificar a dissolução da alumina em NaOH e a precipitação induzida por cristais na purificação da bauxita.",
             "o texto descreve o que acontece em cada etapa (parte sólida rejeitada, sólido sedimentado).",
             "as alternativas usam termos técnicos (oxidar, catalisar, deslocar equilíbrio) que exigem saber exatamente o que cada etapa faz; o aluno precisa ler a descrição do processo com cuidado.",
             "A H8 pede identificar etapas em processos de obtenção, transformação, utilização ou reciclagem de recursos naturais, energéticos ou matérias-primas, considerando processos biológicos, químicos ou físicos neles envolvidos; aqui o passo decisivo é reconhecer a função de cada etapa da purificação da bauxita."),
        "Desenhe um fluxograma do processo (minério, NaOH, separação, cristais, precipitado, aquecimento, eletrólise) e peça que os alunos escrevam o nome da operação em cada seta.",
        "O resíduo sólido descartado na etapa A, a lama vermelha, é guardado em grandes barragens, e seu manejo é uma preocupação ambiental na indústria do alumínio, inclusive no Pará.",
        recsp("89"),
        fontes("89")),
    "90": mc(
        "Na Terra, uma balança de braços iguais está em equilíbrio com dois blocos de **0,50 kg** num prato e uma massa **m** no outro. Na Lua, onde a gravidade é **1,6 m/s²**, uma balança de força (dinamômetro) com uma massa **M** indica **4,0 N**.\n\nA pergunta: qual é a razão M/m?",
        "**Na Terra:** a balança de braços iguais compara massas. Em equilíbrio, m = 0,50 + 0,50 = **1,0 kg**.\n\n**Na Lua:** a balança de força mede o peso: P = M × g, então M = 4,0 ÷ 1,6 = **2,5 kg**.\n\n**Razão:** M/m = 2,5 ÷ 1,0 = **2,5**. Resposta **B**.",
        {"A": "Usa os 4,0 N como se fossem a massa M, sem dividir pela gravidade da Lua.",
         "C": "É a razão invertida, m/M = 1,0 ÷ 2,5 = 0,4.",
         "D": "Supõe que as massas são iguais; a indicação de 4,0 N na Lua corresponde a 2,5 kg.",
         "E": "É 1 ÷ 4,0: inverte a razão e ainda usa os 4,0 N como massa."},
        "A balança de braços iguais mede massa ou peso? E a balança de força? Use P = M × g na Lua.",
        recs("90"),
        [cl(FIS, UNIV, T("Força peso"), "Diferença entre massa e peso"),
         cl(FIS, MOV, T("Condições de equilíbrio"), "Balança de braços iguais")],
        prof("90",
             "distinguir massa e peso e usar a gravidade da Lua para obter a massa medida por uma balança de força.",
             "os valores são simples e a gravidade da Lua é dada.",
             "o aluno precisa perceber que a balança de braços iguais mede massa diretamente e que a de força mede peso; A atrai quem toma a indicação em newtons como massa.",
             "A H3 pede confrontar interpretações científicas com interpretações baseadas no senso comum, ao longo do tempo ou em diferentes culturas; aqui o passo decisivo é separar, como faz a física, os conceitos de massa e peso, que no dia a dia se confundem."),
        "Pergunte à turma o que mostraria uma balança de banheiro na Lua e o que mostraria uma balança de dois pratos, e use as respostas para fixar a diferença entre massa e peso.",
        "As missões Artemis, da NASA, planejam levar astronautas de volta à Lua; lá, o peso de cada pessoa é cerca de um sexto do peso na Terra, mas a massa é a mesma.",
        recsp("90"),
        fontes("90")),
}

salvar(PROVA, F)

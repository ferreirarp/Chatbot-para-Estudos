#!/usr/bin/env python3
"""ENEM 2020 digital, 2º dia (caderno 7, azul): fichas das questões 131 a 135 (Ciências da Natureza; último lote).

Contas conferidas antes de gravar:
- Q132: ddp = E°(Ni) - E°(Cd) = -0,230 - (-0,402) = 0,172 V (B). Metade: 0,086 (A); média dos módulos
  (0,230 + 0,402)/2 = 0,316 (C); soma dos módulos 0,632 (D); dobro da soma 1,264 (E).
"""
from base import cl, mc, salvar
from r2020dig_D2_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar, topico

# Firecrawl sem créditos em 31/12/2026: endereços das páginas do Descomplica vistos no WebSearch (31/12; 2 buscas,
# mais Q131 e Q132 vistas em buscas dos lotes 1 e 4). Mesma numeração do caderno azul. Letra não vista no texto da
# página (Q133: o resumo descreveu a alternativa E): todas ficam com sem_letra=True.
for _k, _f in (("131", "em-qual-etapa-ocorre-essa-mudanca-de-consistencia/"),
               ("132", "teoricamente-para-que-um-carregador-seja-ao-mesmo-tempo-eficiente-e-tenha-o-menor-preco-diferenc/"),
               ("133", "o-processo-termodinamico-que-explica-essa-reducao-subita-de-temperatura-e/"),
               ("134", "esse-fenomeno-fisiologico-ocorre-em-condicoes-de-elevada-umidade-ar-e/"),
               ("135", "como-se-pode-representar-corretamente-unidade-de-potencia-com-base-na-definicao-de-btu/")):
    registrar(_k, _f, sem_letra=True)

# Conteúdos (exatamente como em data/enem/taxonomia.json)
MOL = "Moléculas, células e tecidos"
IDENT = "Identidade dos seres vivos"
CARB = "Compostos de Carbono"
QENER = "Transformações Químicas e Energia"
CAL = "O calor e os fenômenos térmicos"
ENER = "Energia, trabalho e potência"
BASE = "Conhecimentos básicos e fundamentais"

SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."


def T(prefixo):
    return topico("CN", prefixo)


F = {
    "131": mc(
        "Um esquema mostra as etapas da produção de iogurte: leite com açúcar vai para a **pasteurização (1)**; recebe leite em pó e passa pelo **resfriamento (2)**; recebe fermento lácteo e passa pela **fermentação (3)**; depois há a **adição de polpa de frutas com pH neutro (4)** e o **envase (5)**.\n\nA pergunta: em que etapa o leite muda de consistência, de líquido para gel?",
        "Na **fermentação**, as bactérias do fermento lácteo transformam a lactose em **ácido láctico**. O ácido baixa o pH do leite, e a **caseína** (principal proteína do leite) se desnatura e coagula, formando a rede que dá ao iogurte a consistência de **gel**. Resposta **C**.",
        {"A": "Na pasteurização, o leite é aquecido para eliminar micro-organismos e continua líquido.",
         "B": "O resfriamento só baixa a temperatura até a ideal para as bactérias do fermento; o leite ainda não fermentou.",
         "D": "A polpa é acrescentada ao iogurte já formado; por ter pH neutro, ela nem contribui para a coagulação ácida.",
         "E": "O envase só coloca nas embalagens o produto que já tem a consistência de gel."},
        "Em que etapa entram as bactérias, e o que elas produzem que muda as proteínas do leite?",
        recs("131"),
        [cl(QUI, CARB, T("Fermentação"), "Fermentação láctica na produção de iogurte"),
         cl(BIO, MOL, T("Aplicações de biotecnologia"), "Produção de iogurte")],
        prof("131",
             "identificar a fermentação como a etapa em que o leite vira gel na produção de iogurte.",
             "o esquema mostra o fermento lácteo entrando antes da fermentação, e as outras etapas têm funções conhecidas.",
             "o aluno precisa saber que o ácido láctico coagula a caseína; a etapa 4, com a palavra \"pH\", pode atrair quem associa a mudança à acidez sem prestar atenção ao \"neutro\".",
             "A H8 pede identificar etapas em processos de obtenção, transformação, utilização ou reciclagem de recursos naturais, energéticos ou matérias-primas, considerando processos biológicos, químicos ou físicos neles envolvidos; aqui o passo decisivo é identificar a etapa biológica da produção do iogurte que transforma o leite."),
        "Faça iogurte caseiro com a turma (leite morno e uma colher de iogurte natural) e meça o pH antes e depois de algumas horas.",
        "As bactérias usadas no iogurte, como *Lactobacillus bulgaricus* e *Streptococcus thermophilus*, são exemplos antigos de biotecnologia aplicada a alimentos.",
        recsp("131"),
        fontes("131")),
    "132": mc(
        "Pilhas recarregáveis funcionam como célula galvânica ao descarregar e como célula eletrolítica ao recarregar. Uma pilha de **níquel e cádmio** precisa de um carregador que forneça uma diferença de potencial mínima; quanto maior essa ddp, mais caro o carregador. Potenciais padrão de redução: **Ni²⁺/Ni = −0,230 V** e **Cd²⁺/Cd = −0,402 V**.\n\nA pergunta: para ser eficiente e ter o menor preço, qual ddp mínima, em volt, o carregador deve superar?",
        "Para recarregar, o carregador precisa **inverter** a reação espontânea da pilha, e para isso deve superar a ddp que a pilha gera.\n\nNa pilha, reduz-se a espécie de maior potencial (Ni²⁺) e oxida-se a de menor (Cd):\n\nddp = E°(maior) − E°(menor) = −0,230 − (−0,402) = **0,172 V**.\n\nO carregador mais barato que ainda funciona precisa superar 0,172 V. Resposta **B**.",
        {"A": "É a metade de 0,172, como se a ddp fosse dividida pelos 2 elétrons; mas o potencial não depende do número de elétrons.",
         "C": "É a média dos módulos, (0,230 + 0,402) ÷ 2 = 0,316; não há razão para tirar a média.",
         "D": "É a soma dos módulos, 0,230 + 0,402 = 0,632, como se os sinais fossem opostos.",
         "E": "É o dobro da soma, 2 × 0,632 = 1,264, multiplicando pelos 2 elétrons; o potencial não se multiplica pela quantidade de elétrons."},
        "A ddp de uma pilha é a diferença entre os dois potenciais de redução. Cuidado com os sinais negativos.",
        recs("132"),
        [cl(QUI, QENER, T("Potenciais padrão de redução"), "Diferença de potencial de uma pilha níquel-cádmio"),
         cl(QUI, QENER, T("Eletrólise"), "Recarga de pilhas como eletrólise")],
        prof("132",
             "calcular a ddp de uma pilha pelos potenciais de redução e relacioná-la à tensão mínima de recarga.",
             "os dois potenciais são dados e a conta é uma subtração.",
             "os dois potenciais são negativos e a subtração exige atenção aos sinais; os distratores correspondem a somar, tirar média ou multiplicar pelos elétrons.",
             "A H7 pede selecionar testes de controle, parâmetros ou critérios para a comparação de materiais e produtos, tendo em vista a defesa do consumidor, a saúde do trabalhador ou a qualidade de vida; aqui o passo decisivo é usar a ddp mínima como critério para escolher o carregador adequado e mais barato."),
        "Peça que a turma escreva as semirreações da descarga e da recarga e indique, em cada caso, o ânodo e o cátodo.",
        "As pilhas de níquel-cádmio foram em grande parte substituídas pelas de níquel-hidreto metálico e de íon-lítio, porque o cádmio é um metal tóxico.",
        recsp("132"),
        fontes("132")),
    "133": mc(
        "O leite UHT é ultrapasteurizado: aquecido de forma homogênea a **135 °C** por 1 ou 2 segundos, sob alta pressão para que a água não ferva. Depois, precisa ser resfriado rápido para não cozinhar: a pressão é **reduzida de repente**, parte da água **vaporiza** e a temperatura cai.\n\nA pergunta: que processo termodinâmico explica essa queda súbita de temperatura?",
        "Para vaporizar, a água precisa receber energia: o **calor latente de vaporização**. Quando a pressão cai, o ponto de ebulição da água fica abaixo da temperatura do leite, e parte da água vaporiza **retirando energia térmica do próprio leite**. Com essa perda de energia, a temperatura do leite diminui rapidamente. Resposta **E**.",
        {"A": "A convecção transporta calor com o movimento do fluido, mas não explica a perda súbita de energia; a queda vem da energia gasta na vaporização.",
         "B": "A emissão de radiação térmica é lenta nessa temperatura e não depende da liberação de vapor.",
         "C": "Na expansão livre de um gás ideal a temperatura não muda; o resfriamento vem da mudança de estado da água.",
         "D": "Não há conversão importante de energia térmica em energia química; o processo é físico."},
        "Para a água virar vapor, ela precisa receber energia. De onde vem essa energia?",
        recs("133"),
        [cl(FIS, CAL, T("Mudanças de estado físico"), "Resfriamento por vaporização (calor latente)"),
         cl(FIS, CAL, T("Aplicações e fenômenos térmicos"), "Ultrapasteurização do leite (UHT)")],
        prof("133",
             "explicar o resfriamento do leite UHT pela energia absorvida na vaporização de parte da água.",
             "o próprio texto diz que parte da água vaporiza e a temperatura cai.",
             "as alternativas usam vários termos da termodinâmica (convecção, radiação, expansão livre); C atrai quem associa expansão de gás a resfriamento.",
             "A H2 pede associar a solução de problemas de comunicação, transporte, saúde ou outro, com o correspondente desenvolvimento científico e tecnológico; aqui o passo decisivo é associar a técnica de resfriamento do leite, que permite guardá-lo por meses, ao calor latente de vaporização."),
        "Relacione com situações do dia a dia: o suor que esfria o corpo, a moringa de barro e o álcool que \"gela\" a pele ao evaporar.",
        "O leite longa vida (UHT) representa a maior parte do leite fluido vendido no Brasil.",
        recsp("133"),
        fontes("133")),
    "134": mc(
        "Um produtor de morangos viu, no início da manhã, **gotículas de água nas extremidades das folhas**, e descobriu que o mesmo acontece em outras plantas herbáceas pequenas.\n\nA pergunta: esse fenômeno ocorre em condições de umidade do ar elevada e de quê?",
        "O fenômeno é a **gutação**: a planta elimina água líquida por estruturas chamadas **hidatódios**, nas bordas das folhas. Acontece quando:\n- o ar está muito úmido (geralmente à noite), e a transpiração é baixa;\n- o solo tem **muita água**, e as raízes continuam absorvendo.\n\nA água absorvida cria uma **pressão na raiz** que empurra a seiva para cima; como não sai por transpiração, ela sai em gotas pelos hidatódios. Resposta **B**.",
        {"A": "A pressão da raiz depende justamente da absorção de sais minerais, que puxa água por osmose; a falta de sais diminuiria o fenômeno.",
         "C": "Com transpiração abundante, a água sairia como vapor pelos estômatos e não se acumularia nas folhas.",
         "D": "A gutação acontece com os estômatos fechados (alta resistência estomática), pelos hidatódios, e não por falta de resistência dos estômatos.",
         "E": "As folhas têm cutícula impermeável normalmente; a gutação não depende da falta dessas substâncias."},
        "Se o ar está úmido, a planta transpira pouco. O que acontece se as raízes continuam absorvendo muita água?",
        recs("134"),
        [cl(BIO, IDENT, T("Funções vitais dos seres vivos"), "Gutação nas plantas")],
        prof("134",
             "relacionar a gutação à combinação de ar úmido (baixa transpiração) e solo com muita água (pressão da raiz).",
             "o texto descreve o fenômeno no início da manhã e diz que ele ocorre com umidade elevada.",
             "o nome do fenômeno (gutação) não aparece; o aluno precisa conhecer a pressão da raiz e os hidatódios. D usa o termo \"resistência estomática\", pouco familiar.",
             "A H14 pede identificar padrões em fenômenos e processos vitais dos organismos, como manutenção do equilíbrio interno, defesa, relações com o ambiente, sexualidade, entre outros; aqui o passo decisivo é identificar como a planta mantém o equilíbrio de água em relação às condições do ambiente."),
        "Diferencie com a turma gutação, transpiração e orvalho, que também deixa gotas nas folhas pela manhã, mas vem da condensação do vapor do ar.",
        "Agricultores usam a gutação como sinal de que o solo está muito úmido; o excesso de irrigação desperdiça água e favorece doenças das raízes.",
        recsp("134"),
        fontes("134")),
    "135": mc(
        "BTU (*British Thermal Unit*) é a quantidade de **calor** necessária para elevar a temperatura de 1 libra (0,45 kg) de água de 59,5 °F para 60,5 °F, sob pressão de 1 atm. Muitos profissionais usam o BTU, de forma errada, como se fosse a potência de resfriamento de um aparelho de ar-condicionado.\n\nA pergunta: como se representa corretamente uma unidade de potência a partir do BTU?",
        "Pela definição, o BTU é uma unidade de **energia** (calor). **Potência** é energia por unidade de tempo: P = E ÷ t. Então a unidade correta é **BTU por hora**, ou seja, **BTU × h⁻¹**. É o que os aparelhos de ar-condicionado deveriam indicar (por exemplo, 9 000 BTU/h). Resposta **A**.",
        {"B": "Multiplicar por m² não tem relação com potência; daria uma unidade sem sentido físico.",
         "C": "O m² está sobrando: BTU por hora já é potência; multiplicar por área muda a grandeza.",
         "D": "Energia multiplicada por tempo não é potência; potência é energia **dividida** por tempo.",
         "E": "Energia por área (BTU/m²) descreve energia recebida por superfície, não potência."},
        "O BTU mede que grandeza? E potência é essa grandeza dividida pelo quê?",
        recs("135"),
        [cl(FIS, ENER, T("Conceituação de trabalho"), "Potência como energia por tempo (BTU/h)"),
         cl(FIS, BASE, T("Sistema Internacional de Unidades"), "Unidades de energia e de potência")],
        prof("135",
             "construir uma unidade de potência a partir de uma unidade de energia.",
             "o texto já diz que o BTU é uma quantidade de calor (energia) e que seu uso como potência está errado.",
             "as alternativas com m² podem confundir quem associa a potência do ar-condicionado à área do cômodo; D inverte a operação com o tempo.",
             "A H6 pede relacionar informações para compreender manuais de instalação ou utilização de aparelhos, ou sistemas tecnológicos de uso comum; aqui o passo decisivo é relacionar a definição de BTU à unidade de potência que aparece nos manuais de ar-condicionado."),
        "Peça que a turma converta 9 000 BTU/h em watts (1 BTU ≈ 1 055 J) e compare com a potência elétrica indicada na etiqueta do aparelho.",
        "A etiqueta do Inmetro (Programa Brasileiro de Etiquetagem) nos aparelhos de ar-condicionado informa a capacidade de refrigeração e a classe de eficiência energética.",
        recsp("135"),
        fontes("135")),
}

salvar(PROVA, F)

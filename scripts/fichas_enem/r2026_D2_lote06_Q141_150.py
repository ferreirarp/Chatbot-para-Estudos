#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 141 a 150."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D2_CD7"
MAT, BIO = "Matemática", "Biologia"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2026/dia-2-questao-{n}"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2026-dia-2/"
ASSP = "https://plataformaassaad.com.br/?p={p}"
MTX = "https://matrix.chapeudomago.com.br/enem/2026/regular/matematica/questao-{n}"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2026/enem-dia-2-15-11-2026-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2026"
DES = "https://descomplica.com.br/gabarito-enem/questoes/2026/segundo-dia/"
WP = "https://pt.wikipedia.org/wiki/"

for n in (142, 145, 150):
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (caderno azul)", MEM.format(n=n), "comentario")
for n in (143, 150):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASS.format(n=n), "comentario")
for n, p in ((141, 86373), (146, 86378), (147, 86379), (148, 86380)):
    novo(f"ass{n}", f"Questão {n} resolvida e comentada (caderno azul)", ASSP.format(p=p), "comentario")
for n in (142, 144, 145, 147, 150):
    novo(f"mtx{n}", f"Resolução comentada da questão {n} (MaTRIx)", MTX.format(n=n), "comentario")
novo("pol144", "Resolução da questão 144 (caderno azul, Poliedro)", POL.format(n=144), "comentario")
novo("des141", "Questão 141 do caderno azul (Descomplica)", DES + "a-distancia-entre-o-fogao-e-o-bojo-da-pia-devera-ser-aumenta/", "comentario")
novo("des143", "Questão 143 do caderno azul (Descomplica)", DES + "nessas-condicoes-o-custo-mensal-com-o-consumo-de-leite-desse/", "comentario")
novo("des144", "Questão 144 do caderno azul (Descomplica)", DES + "a-representacao-decimal-desse-numero-e/", "comentario")
novo("des145", "Questão 145 do caderno azul (Descomplica)", DES + "para-que-o-preco-de-venda-v-permaneca-inalterado-o-percentua/", "comentario")
novo("des146", "Questão 146 do caderno azul (Descomplica)", DES + "qual-e-o-valor-total-em-real-correspondente-aos-impostos-pag/", "comentario")
novo("des147", "Questão 147 do caderno azul (Descomplica)", DES + "quantos-kits-diferentes-podem-ser-formados/", "comentario")
novo("des148", "Questão 148 do caderno azul (Descomplica)", DES + "a-probabilidade-de-uma-pessoa-dessa-cidade-escolhida-ao-acas/", "comentario")
novo("des149", "Questão 149 do caderno azul (Descomplica)", DES + "qual-razao-entre-as-grandezas-fornece-a-taxa-media-de-transf/", "comentario")
novo("vw147", "ENEM 2026: contagem por quantidade de cápsulas tradicionais (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/enem-2026-2o-dia-contagem-por-quantidade-de-capsulas-tradicionais/amp/", "comentario")
novo("vw148", "ENEM 2026: quando somar as chances de receber ou doar sangue (Vestibulando Web)", "https://www.vestibulandoweb.com.br/questoes/enem-2026-2o-dia-quando-somar-as-chances-de-receber-ou-doar-sangue/", "comentario")
novo("porcentagem", "Porcentagem", WP + "%25", "wikipedia")
novo("litro", "Litro (e seus submúltiplos, como o decilitro)", WP + "Decalitro", "wikipedia")
novo("polegada", "Polegada", WP + "Polegada", "wikipedia")
novo("multiconjunto", "Multiconjunto (combinação com repetição)", WP + "Multiconjunto", "wikipedia")
novo("combinacao", "Combinação", WP + "Combina%C3%A7%C3%A3o", "wikipedia")
novo("bitrate", "Bit rate (taxa de transferência de dados)", WP + "D%C3%A9bito_bin%C3%A1rio", "wikipedia")
novo("pir_pent", "Pirâmide pentagonal", WP + "Pir%C3%A2mide_pentagonal", "wikipedia")
novo("prisma", "Prisma", WP + "Prisma", "wikipedia")
novo("poliedro", "Poliedro", WP + "Poliedro", "wikipedia")

F = {
    "141": mc(
        "Uma bancada retangular de **200 cm × 60 cm** tem um fogão à esquerda e uma pia à direita. Entre eles há uma **faixa sombreada** que ocupa toda a largura de 60 cm e tem hoje **5 cm** de comprimento.\n\nO dono quer aumentar essa faixa até ela ocupar **35% da área da bancada**. A pergunta: em quantos centímetros a distância deve **aumentar**?",
        "**1. Área da bancada:** 200 × 60 = **12.000 cm²**.\n\n**2. Área desejada da faixa:** 35% de 12.000 = **4.200 cm²**.\n\n**3. Comprimento da faixa:** a faixa tem 60 cm de largura, então 4.200 ÷ 60 = **70 cm**.\n\n**4. Aumento:** a faixa já tem 5 cm; precisa aumentar 70 − 5 = **65 cm**. Resposta **D**.",
        {"A": "21 cm é 35% de 60 cm: aplica a porcentagem a um lado só.",
         "B": "44 cm não corresponde a uma leitura coerente dos dados.",
         "C": "49 cm aparece de contas que misturam a porcentagem com o comprimento de 200 cm de forma errada (por exemplo, 35% de 140).",
         "E": "70 cm é o **novo comprimento** da faixa, não o **aumento**. Faltou descontar os 5 cm que já existiam."},
        "Leia a pergunta até o fim: ela pede **quanto aumentar**, não **o novo valor**. Sempre desconte o que já existia.",
        [rec("porcentagem", "dica"), rec("ass141", "analise", "Plataforma Assaad"), rec("des141", "E", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área de retângulo como porcentagem de outra área"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Porcentagem aplicada a áreas")],
        "**Objetivo:** calcular uma área a partir de uma porcentagem e obter uma medida linear.\n\n**O que facilita:** a faixa tem a mesma largura da bancada (60 cm), então basta dividir.\n\n**O que dificulta:** a alternativa E (70) é o valor final, não o aumento. É a armadilha clássica da leitura incompleta.\n\n**Observação:** as justificativas de B e C são reconstruções prováveis.",
        "Peça que os alunos meçam uma mesa da escola e calculem quanto de área ocuparia uma faixa de 10%, 25% e 50% da superfície. Discuta por que a faixa cresce proporcionalmente à porcentagem quando a largura é fixa.",
        "Normas de projeto de cozinhas recomendam espaços livres entre fogão e pia para segurança e trabalho; cálculos de área e proporção aparecem no dia a dia de arquitetos e marceneiros.",
        recp("porcentagem"),
        (ASSP.format(p=86373), DES + "a-distancia-entre-o-fogao-e-o-bojo-da-pia-devera-ser-aumenta/")),
    "142": mc(
        "O gráfico mostra a **temperatura máxima** (curva vermelha) e a **temperatura mínima** (curva azul) de uma cidade nos primeiros 15 dias de um mês.\n\nA pergunta: em que dias ocorreram, respectivamente, a **maior temperatura máxima** e a **menor temperatura mínima**?",
        "- **Maior temperatura máxima:** procure o **ponto mais alto da curva vermelha**. Ele está no **dia 4**, perto de 19 °C.\n- **Menor temperatura mínima:** procure o **ponto mais baixo da curva azul**. Ele está no **dia 2**, abaixo de 1 °C.\n\nResposta: **4 e 2**, alternativa **E**.",
        {"A": "No dia 10 está o ponto mais **baixo** da curva vermelha, e no dia 5 o mais **alto** da curva azul. Inverte o que se pede.",
         "B": "Acerta o dia 2, mas o dia 10 é o menor valor da máxima, não o maior.",
         "C": "O dia 5 é o pico da curva **azul** (maior mínima), e o dia 15 não é o mínimo.",
         "D": "Acerta o dia 4, mas o dia 5 é o **pico** da mínima, não o vale."},
        "Antes de responder, identifique **qual curva** e **se é pico ou vale**. Marque na figura com o lápis.",
        [rec("mem142", "analise", "Memorize Vestibular"), rec("mtx142", "A", "MaTRIx")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de máximos e mínimos em gráfico de linhas")],
        "**Objetivo:** ler valores extremos em um gráfico com duas curvas.\n\n**O que facilita:** os picos e vales são bem visíveis.\n\n**O que dificulta:** só a atenção: as alternativas combinam os extremos certos com as curvas trocadas.",
        "Use dados reais de temperatura da sua cidade (no site do INMET, por exemplo) e peça que os alunos montem o gráfico e encontrem a maior amplitude térmica diária.",
        "Gráficos de máxima e mínima aparecem nas previsões do tempo e ajudam a entender ondas de calor e de frio, cada vez mais frequentes.",
        [],
        (MEM.format(n=142), MTX.format(n=142))),
    "143": mc(
        "Um adolescente toma **7,5 dL** de leite por dia durante **30 dias**. O litro custa **R$ 1,98**.\n\nA pergunta: quanto ele gasta com leite por mês?",
        "**1. Converter dL em L:** 1 dL = 0,1 L (\"deci\" = décima parte). 7,5 dL = **0,75 L** por dia.\n\n**2. Total do mês:** 0,75 × 30 = **22,5 L**.\n\n**3. Custo:** 22,5 × 1,98 = **R$ 44,55**. Resposta **C**.",
        {"A": "R$ 14,85 = 7,5 × 1,98: trata 7,5 dL como 7,5 L no mês inteiro, esquecendo a conversão e os 30 dias.",
         "B": "R$ 22,50 é o número de **litros** por mês (22,5), não o custo. Faltou multiplicar pelo preço.",
         "D": "R$ 148,50 corresponde a 75 L de leite: multiplica 7,5 por 10 em vez de dividir.",
         "E": "R$ 445,50 corresponde a 225 L: usa 7,5 dL como 7,5 L por dia (erro de conversão)."},
        "Decilitro é a **décima parte** do litro: para passar de dL para L, **divida por 10**.",
        [rec("litro", "correta"), rec("ass143", "analise", "Plataforma Assaad"), rec("des143", "E", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de decilitro para litro e custo mensal")],
        "**Objetivo:** converter unidades de volume e calcular um custo.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** o decilitro é pouco usado no Brasil. Cada distrator corresponde a um erro de conversão (multiplicar em vez de dividir, esquecer o preço ou os dias).",
        "Monte a \"escada\" das unidades de volume (kL, hL, daL, L, dL, cL, mL) e peça que os alunos convertam medidas de embalagens reais (latas, garrafas, caixinhas).",
        "Rótulos de produtos importados às vezes usam cL ou dL; saber converter ajuda a comparar preços por litro no supermercado.",
        recp("litro"),
        (ASS.format(n=143), DES + "nessas-condicoes-o-custo-mensal-com-o-consumo-de-leite-desse/")),
    "144": mc(
        "O comprimento de escala de um violão (do rastilho até a pestana) aparece na figura como o número misto **22 ¾ polegadas**.\n\nA pergunta: qual é a representação decimal desse número?",
        "Um número misto é uma soma: 22 ¾ = **22 + ¾**.\n\n¾ = 3 ÷ 4 = **0,75**.\n\nEntão 22 ¾ = **22,75**. Resposta **B**.",
        {"A": "25,40 lembra a conversão de polegada (1 pol = 2,54 cm), mas não tem relação com o número da figura.",
         "C": "21,25 = 22 − ¾: subtrai a fração em vez de somar.",
         "D": "16,50 = 22 × ¾: trata o número misto como multiplicação.",
         "E": "6,25 = 25 ÷ 4: junta os algarismos de forma errada."},
        "Número misto **a b/c** significa **a + b/c**. Nunca multiplicação.",
        [rec("polegada", "enunciado"), rec("mtx144", "analise", "MaTRIx"), rec("pol144", "D", "Poliedro"), rec("des144", "C", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Número misto e representação decimal")],
        "**Objetivo:** converter um número misto em decimal.\n\n**O que facilita:** é uma das questões mais diretas da prova.\n\n**O que dificulta:** a notação de número misto, que alguns alunos leem como multiplicação (alternativa D).\n\n**Observação:** as justificativas de C, D e E são reconstruções prováveis.",
        "Peça que os alunos convertam medidas comuns em polegadas (canos de ½ e ¾, telas de TV) para decimal e depois para centímetros.",
        "Medidas em polegadas e frações aparecem em canos, parafusos, pneus e telas; o violão e a guitarra também usam essa unidade.",
        recp("polegada"),
        (MTX.format(n=144), POL.format(n=144), DES + "a-representacao-decimal-desse-numero-e/")),
    "145": mc(
        "O preço de venda é **V = (M + F) × (1 + L)**, em que M = custo dos insumos, F = custo de fabricação e L = percentual de lucro.\n- no ano passado, **M era 50% maior que F**;\n- neste ano, **M caiu 30%** e **F subiu 45%**.\n\nA pergunta: para V ficar igual, o que deve acontecer com o percentual de lucro L?",
        "Dê valores simples. Suponha **F = 100** no ano passado; então **M = 150** (50% a mais). Custo total: **250**.\n\nNeste ano:\n- M = 150 × 0,70 = **105**;\n- F = 100 × 1,45 = **145**;\n- custo total = 105 + 145 = **250**.\n\nO custo total **não mudou**! Se M + F é o mesmo, para V continuar igual, (1 + L) também tem de ser o mesmo: o lucro **fica inalterado**. Resposta **E**.",
        {"A": "+15% sai de somar as variações (−30% + 45% = +15%) como se valessem sobre a mesma base. Mas M e F têm tamanhos diferentes.",
         "B": "+7,5% é metade de 15%: faz uma \"média\" das variações, sem considerar os pesos.",
         "C": "−7,5% tem o mesmo erro da B, com sinal trocado.",
         "D": "−15% supõe que o custo subiu 15% e o lucro precisa compensar. O custo não subiu."},
        "Porcentagens sobre **bases diferentes não se somam**. Atribua valores (F = 100) e calcule.",
        [rec("porcentagem", "dica"), rec("mem145", "analise", "Memorize Vestibular"), rec("mtx145", "A", "MaTRIx"), rec("des145", "B", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Variações percentuais sobre bases diferentes"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Expressão de preço de venda com custo e lucro")],
        "**Objetivo:** aplicar variações percentuais sobre parcelas de pesos diferentes.\n\n**O que facilita:** atribuir valores (F = 100) resolve a questão rapidamente.\n\n**O que dificulta:** a intuição de somar −30% e +45%. As variações foram escolhidas para se compensarem exatamente (−45 + 45 = 0).",
        "Proponha variações: e se M fosse o dobro de F? E se F caísse e M subisse? Peça que os alunos descubram a condição para o custo total não mudar.",
        "Empresas recalculam preços quando insumos e salários variam em proporções diferentes; entender pesos é essencial para ler notícias sobre inflação de custos.",
        recp("porcentagem"),
        (MEM.format(n=145), MTX.format(n=145), DES + "para-que-o-preco-de-venda-v-permaneca-inalterado-o-percentua/")),
    "146": mc(
        "Um cupom fiscal mostra três produtos e o percentual de imposto de cada um:\n- leite: R$ 6,00 (5% de imposto);\n- margarina: R$ 5,00 (20%);\n- refrigerante: R$ 16,00 (25%).\n\nA pergunta: quanto foi pago, no total, em impostos?",
        "Calcule cada imposto sobre o preço do produto e some:\n- leite: 5% de 6,00 = **0,30**;\n- margarina: 20% de 5,00 = **1,00**;\n- refrigerante: 25% de 16,00 = **4,00**.\n\nTotal: 0,30 + 1,00 + 4,00 = **R$ 5,30**. Resposta **D**.",
        {"A": "R$ 2,70 é 10% do total (27,00): usa uma taxa única que não está no cupom.",
         "B": "R$ 3,15 sai de quem aplica as taxas aos preços **unitários** (3,00; 5,00; 8,00): 0,15 + 1,00 + 2,00. Mas o leite e o refrigerante foram comprados em duas unidades.",
         "C": "R$ 4,50 não corresponde ao cálculo item por item; provavelmente vem de trocar as taxas entre os produtos ou de arredondamentos indevidos.",
         "E": "R$ 5,40 é 20% do total (27,00): usa uma taxa média, ignorando que cada produto tem a sua."},
        "Quando cada item tem uma **taxa diferente**, calcule **item por item** e some. Não aplique uma taxa \"média\" ao total.",
        [rec("porcentagem", "correta"), rec("ass146", "analise", "Plataforma Assaad"), rec("des146", "E", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Impostos com percentuais diferentes por produto")],
        "**Objetivo:** aplicar porcentagens diferentes a valores diferentes e somar.\n\n**O que facilita:** as contas são simples.\n\n**O que dificulta:** usar o preço unitário em vez do total do item (2 × 3,00, 2 × 8,00) ou aplicar uma taxa única ao total.\n\n**Observação:** as justificativas de B e C são reconstruções prováveis.",
        "Peça que os alunos tragam cupons fiscais de casa: muitos trazem o valor aproximado dos tributos. Compare o imposto em produtos de necessidade básica e em supérfluos.",
        "A Lei da Transparência Fiscal obriga o cupom a informar o valor aproximado dos tributos. O debate sobre a reforma tributária discute como reduzir impostos sobre alimentos básicos.",
        recp("porcentagem"),
        (ASSP.format(p=86378), DES + "qual-e-o-valor-total-em-real-correspondente-aos-impostos-pag/")),
    "147": mc(
        "Uma cafeteria monta kits com **12 cápsulas** de quatro intensidades: tradicional (T), suave (S), forte (F) e extraforte (E). Regras:\n- **pelo menos 2 tradicionais** e **pelo menos 1** de cada outra intensidade;\n- **suave e forte em quantidades iguais** (S = F).\n\nA pergunta: quantos kits diferentes podem ser formados?",
        "Como S = F, a equação é **T + 2S + E = 12**, com T ≥ 2, S ≥ 1 e E ≥ 1.\n\nVá testando os valores possíveis de S:\n- **S = 1:** T + E = 10, com T ≥ 2 e E ≥ 1 → T vai de 2 a 9 → **8** kits;\n- **S = 2:** T + E = 8 → T de 2 a 7 → **6** kits;\n- **S = 3:** T + E = 6 → T de 2 a 5 → **4** kits;\n- **S = 4:** T + E = 4 → T de 2 a 3 → **2** kits;\n- **S = 5:** T + E = 2 → impossível (T ≥ 2 e E ≥ 1).\n\nTotal: 8 + 6 + 4 + 2 = **20**. Resposta **A**.",
        {"B": "25 é a contagem se a extraforte **não fosse obrigatória** (E ≥ 0).",
         "C": "36 não respeita a condição S = F ou os mínimos.",
         "D": "286 é uma combinação com repetição sem as restrições (por exemplo, C(13, 3)).",
         "E": "455 = C(15, 3): conta todas as formas de distribuir 12 cápsulas em 4 tipos, ignorando todas as regras."},
        "Em contagens com restrições, **fixe a variável mais \"presa\"** (aqui, S) e conte caso a caso. É mais seguro que fórmulas prontas.",
        [rec("multiconjunto", "dica"), rec("combinacao", "E"), rec("ass147", "analise", "Plataforma Assaad"), rec("vw147", "B", "Vestibulando Web")],
        [cl(MAT, "Conhecimentos numéricos", "princípios de contagem", "Soluções inteiras de equação com restrições"),
         cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Equação linear com variáveis inteiras e mínimos")],
        "**Objetivo:** contar soluções inteiras de uma equação com restrições.\n\n**O que facilita:** a contagem caso a caso é curta (4 casos).\n\n**O que dificulta:** traduzir as regras para a equação T + 2S + E = 12; quem esquece que S = F, ou algum mínimo, chega a números maiores. As alternativas D e E correspondem a fórmulas de combinação aplicadas sem as restrições.\n\n**Observação:** a origem exata de C e D é uma reconstrução provável.",
        "Distribua 12 objetos (tampinhas de 4 cores) e peça que os grupos montem kits seguindo as regras. Depois organizem os kits numa tabela por valor de S.",
        "Problemas de \"montar combos\" aparecem em lanchonetes e lojas; a contagem mostra quantas opções de fato existem para o cliente.",
        recp("multiconjunto"),
        (ASSP.format(p=86379), MTX.format(n=147), DES + "quantos-kits-diferentes-podem-ser-formados/", "https://www.vestibulandoweb.com.br/questoes/enem-2026-2o-dia-contagem-por-quantidade-de-capsulas-tradicionais/amp/")),
    "148": mc(
        "Numa cidade: **25%** são do grupo A, **25%** do grupo B e **30%** do grupo AB. Em cada grupo, **60%** são **Rh+**.\n- **receptor universal:** AB⁺;\n- **doador universal:** O⁻.\n\nA pergunta: qual a probabilidade de uma pessoa sorteada ser receptora universal **ou** doadora universal?",
        "**1. Grupo O (não aparece no texto):** 100% − (25% + 25% + 30%) = **20%**.\n\n**2. AB⁺:** 30% × 60% = 0,30 × 0,60 = **0,18**.\n\n**3. O⁻:** Rh− é 40% (100% − 60%). 20% × 40% = 0,20 × 0,40 = **0,08**.\n\n**4. \"Ou\" com eventos que não acontecem juntos (ninguém é AB⁺ e O⁻ ao mesmo tempo):** soma. 0,18 + 0,08 = **0,26**. Resposta **B**.",
        {"A": "0,3 é só a proporção do grupo AB, sem considerar o Rh e sem o O⁻.",
         "C": "0,06 = 0,30 × 0,20: multiplica as proporções de AB e O, como se fosse \"e\".",
         "D": "0,036 não corresponde à soma correta; vem de multiplicar parcelas em vez de somá-las.",
         "E": "0,0144 = 0,18 × 0,08: multiplica as duas probabilidades. Mas \"ou\" de eventos exclusivos é **soma**."},
        "\"**Ou**\" com eventos que não podem ocorrer juntos → **some**. \"**E**\" com eventos independentes → **multiplique**. E não esqueça o grupo que o texto não deu (O).",
        [rec("grupo_sanguineo", "enunciado"), rec("fator_rh", "dica"), rec("ass148", "analise", "Plataforma Assaad"), rec("vw148", "E", "Vestibulando Web")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade da união de eventos mutuamente exclusivos"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Grupos sanguíneos, transplantes e doenças autoimunes", "Doador e receptor universais (O⁻ e AB⁺)")],
        "**Objetivo:** calcular probabilidades com \"e\" (multiplicação) e \"ou\" (soma).\n\n**O que facilita:** o contexto explica receptor e doador universais.\n\n**O que dificulta:** o grupo O não é dado diretamente, e o Rh− (40%) precisa ser deduzido. A alternativa E (multiplicar as duas probabilidades) é a confusão entre \"e\" e \"ou\".\n\n**Observação:** a origem de D é uma reconstrução provável.",
        "Monte uma tabela de dupla entrada (grupo × Rh) com as porcentagens da cidade e peça que os alunos preencham todas as células. A resposta aparece somando duas células.",
        "Bancos de sangue precisam especialmente de doadores O⁻, que podem doar para todos. Campanhas de doação costumam destacar a importância desse grupo.",
        recp("grupo_sanguineo", "fator_rh"),
        (ASSP.format(p=86380), DES + "a-probabilidade-de-uma-pessoa-dessa-cidade-escolhida-ao-acas/", "https://www.vestibulandoweb.com.br/questoes/enem-2026-2o-dia-quando-somar-as-chances-de-receber-ou-doar-sangue/")),
    "149": mc(
        "Um serviço de internet 5G oferece taxa média de transferência de **436 Mb/s** (megabits por segundo).\n\nA pergunta: essa unidade é a razão entre quais grandezas?",
        "Leia a unidade: **Mb/s** = **megabits ÷ segundo**.\n- **megabit** é uma quantidade de **dados** (informação);\n- **segundo** é **tempo**.\n\nLogo, a taxa é **(volume de dados) ÷ tempo**: quantos dados passam por segundo. Resposta **A**.",
        {"B": "Distância não aparece na unidade Mb/s.",
         "C": "É a razão invertida: tempo por dado diria quanto tempo leva cada megabit.",
         "D": "Velocidade ÷ distância não corresponde à unidade.",
         "E": "Distância ÷ tempo é a velocidade de um objeto (km/h, m/s). A palavra \"velocidade da internet\" confunde, mas a unidade é de dados por tempo."},
        "Para descobrir o que uma unidade mede, **leia o numerador e o denominador**: Mb/s = dados **por** segundo.",
        [rec("bitrate", "correta"), rec("des149", "analise", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Taxa como razão entre grandezas (dados por tempo)"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Interpretação da unidade Mb/s")],
        "**Objetivo:** interpretar uma unidade composta como razão entre grandezas.\n\n**O que facilita:** basta ler a unidade.\n\n**O que dificulta:** a expressão popular \"velocidade da internet\" leva à alternativa E (distância/tempo).",
        "Peça que os alunos testem a velocidade da internet da escola num site de medição e calculem quanto tempo levaria para baixar um vídeo de 1 GB (lembrando que 1 byte = 8 bits).",
        "A expansão do 5G no Brasil prometeu taxas muito maiores que o 4G; entender a unidade ajuda a comparar planos e a perceber que megabit (Mb) é diferente de megabyte (MB).",
        recp("bitrate"),
        (DES + "qual-razao-entre-as-grandezas-fornece-a-taxa-media-de-transf/",)),
    "150": mc(
        "Um artesão vai colar uma **pirâmide de 10 arestas** num **prisma** cuja base é igual à base da pirâmide. A base da pirâmide encaixa exatamente numa das bases do prisma.\n\nA pergunta: quantas faces terá o poliedro novo (o pingente)?",
        "**1. Descobrir a base:** uma pirâmide de base com n lados tem **2n arestas** (n na base + n laterais). 2n = 10 → **n = 5**: base **pentagonal**.\n\n**2. Faces de cada sólido:**\n- pirâmide pentagonal: 5 laterais + 1 base = **6 faces**;\n- prisma pentagonal: 5 laterais + 2 bases = **7 faces**.\n\n**3. Colagem:** a base da pirâmide e uma base do prisma ficam **coladas por dentro** e deixam de ser faces. Perdem-se **2 faces**.\n\nTotal: 6 + 7 − 2 = **11 faces**. Resposta **A**.",
        {"B": "13 = 6 + 7: soma as faces sem descontar as duas que ficam escondidas na colagem.",
         "C": "19 não corresponde a uma contagem coerente de faces (pode vir de somar faces e outras grandezas).",
         "D": "21 aparece de quem confunde faces com arestas ao contar.",
         "E": "23 também mistura contagens de elementos diferentes (arestas e faces)."},
        "Ao colar dois sólidos por uma face, **as duas faces coladas somem** do total. Comece descobrindo o polígono da base pelas arestas.",
        [rec("pir_pent", "correta"), rec("prisma", "dica"), rec("mem150", "analise", "Memorize Vestibular"), rec("ass150", "B", "Plataforma Assaad"), rec("mtx150", "C", "MaTRIx")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Faces de poliedro formado por pirâmide e prisma colados")],
        "**Objetivo:** contar elementos de poliedros e analisar a composição de sólidos.\n\n**O que facilita:** os números são pequenos.\n\n**O que dificulta:** deduzir a base pentagonal pelas 10 arestas e lembrar de descontar as 2 faces coladas (alternativa B).\n\n**Observação:** as justificativas de C, D e E são reconstruções prováveis.",
        "Monte os sólidos com canudos e massinha ou papel. Peça que os alunos contem faces, arestas e vértices antes e depois da colagem e verifiquem a relação de Euler (V − A + F = 2) no pingente.",
        "Sólidos compostos aparecem em embalagens, joias e na arquitetura (torres com telhado em pirâmide). Calcular faces ajuda, por exemplo, a estimar o material para revestimento.",
        recp("pir_pent", "prisma", "poliedro"),
        (MEM.format(n=150), ASS.format(n=150), MTX.format(n=150))),
}

salvar(PROVA, F)

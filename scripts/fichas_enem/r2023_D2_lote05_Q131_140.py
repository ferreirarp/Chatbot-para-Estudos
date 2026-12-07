#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 131 a 140."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/2dia/enem2023_2dia.pdf"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/segundo-dia/{s}/"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2023-dia-2/"

novo("obj23", "Resolução comentada do 2º dia do ENEM 2023 (Curso Objetivo, PDF; numeração de outro caderno)", OBJ, "comentario")
SLUG = {
    131: "entre-duas-versoes-apresentadas-o-refrigerante-comum-possui",
    132: "durante-o-processo-de-resfriamento-os-valores-de-pressao-em-relacao-temperatura-p-x-t-sao-repre",
    133: "o-descarte-de-detergentes-comuns-nos-esgotos-domesticos-ocasiona-formacao-de-uma-camada-de-espuma",
    134: "o-ensaio-de-micronucleos-e-um-teste-de-avaliacao-de-genotoxicidade-que-associa-presenca-de",
    135: "o-petroleo-e-uma-materia-prima-muito-valiosa-e-metodos-geofisicos-sao-uteis-na-sua-prospeccao",
    136: "qual-e-massa-em-grama-dessa-escultura",
    137: "media-dos-salarios-dos-100-funcionarios-dessa-empresa-em-real-e",
    138: "qual-e-o-numero-minimo-de-bolinhas-brancas-que-o-gerente-deve-adicionar-urna-b",
    139: "o-gerente-de-uma-fabrica-pretende-comparar-evolucao-das-vendas-de-dois-produtos-similares-e-ii",
    140: "uma-empresa-de-transporte-faz-regularmente-um-levantamento-numero-de-viagens-realizadas-durante-o",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} comentada (Descomplica)", DESC.format(s=s), "comentario")
    novo(f"ass{n}", f"Questão {n} do ENEM 2023: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("blog133", "Questão resolvida sobre detergentes tensoativos, ENEM (Blog do Vestibular)", "https://www.blogdovestibular.com/enem/questao-resolvida-sobre-detergentes-tensoativos-do-enem.html", "comentario")
novo("blog135", "Questão resolvida sobre prospecção de petróleo, ENEM (Blog do Vestibular)", "https://www.blogdovestibular.com/enem/questao-resolvida-sobre-prospeccao-de-petroleo-do-enem.html", "comentario")
novo("blog139", "Questão resolvida: análise de tabelas e venda de produtos, ENEM (Blog do Vestibular)", "https://www.blogdovestibular.com/enem/questao-resolvida-envolvendo-analise-de-tabelas-e-venda-de-produtos-do-enem.html", "comentario")
novo("blog140", "Questão resolvida: moda, mediana e média, ENEM 2023 (Blog do Vestibular)", "https://www.blogdovestibular.com/questoes/questao-resolvida-moda-mediana-media-enem-2023.html", "comentario")
novo("qb140", "Moda, média e mediana: entenda com um exemplo de 2023 (Quero Bolsa)", "https://querobolsa.com.br/revista/moda-media-e-mediana-podem-cair-no-enem-2025-entenda-com-um-exemplo-de-2023", "artigo")
# leitura de apoio
novo("densidade", "Densidade", "https://pt.wikipedia.org/wiki/Densidade", "wikipedia")
novo("isocorica", "Transformação isocórica", "https://pt.wikipedia.org/wiki/Transforma%C3%A7%C3%A3o_isoc%C3%B3rica", "wikipedia")
novo("gay_lussac", "Lei de Gay-Lussac", "https://pt.wikipedia.org/wiki/Lei_de_Gay-Lussac", "wikipedia")
novo("las", "Linear Alquil Benzeno Sulfonato de Sódio (detergente biodegradável)", "https://pt.wikipedia.org/wiki/Linear_Alquil_Benzeno_Sulfonato_de_S%C3%B3dio", "wikipedia")
novo("tensoativo", "Tensioativo", "https://pt.wikipedia.org/wiki/Tensoativo", "wikipedia")
novo("micronucleo", "Micronúcleo", "https://pt.wikipedia.org/wiki/Micron%C3%BAcleo", "wikipedia")
novo("genotox", "Genotoxicidade", "https://pt.wikipedia.org/wiki/Genotoxicidade", "wikipedia")
novo("sismica", "Sísmica de reflexão", "https://pt.wikipedia.org/wiki/S%C3%ADsmica_de_reflex%C3%A3o", "wikipedia")
novo("tronco_geo", "Tronco (geometria)", "https://pt.wikipedia.org/wiki/Tronco_(geometria)", "wikipedia")
novo("media", "Média", "https://pt.wikipedia.org/wiki/M%C3%A9dia", "wikipedia")
novo("mediana", "Mediana (estatística)", "https://pt.wikipedia.org/wiki/Mediana_(estat%C3%ADstica)", "wikipedia")
novo("moda", "Moda (estatística)", "https://pt.wikipedia.org/wiki/Moda_(estat%C3%ADstica)", "wikipedia")
novo("independencia", "Independência (estatística)", "https://pt.wikipedia.org/wiki/Independ%C3%AAncia_(estat%C3%ADstica)", "wikipedia")


def fontes(n, *extra):
    return (ASS.format(n=n), DESC.format(s=SLUG[n])) + extra + (OBJ,)


F = {
    "131": mc(
        "Dois refrigerantes em lata, com os mesmos aditivos: o **comum** tem água gaseificada e **muito açúcar**; o **diet** tem água gaseificada e **adoçantes em massa muito pequena**.\n\nA pergunta: comparado ao diet, o refrigerante comum tem o quê?",
        "No mesmo volume de lata, o comum tem uma **massa grande de açúcar dissolvido** a mais. Densidade = massa ÷ volume: mais massa no mesmo volume → **maior densidade**. (É por isso que, num balde com água, a lata comum afunda e a diet costuma boiar.) Resposta **A**.",
        {"B": "Muito açúcar dissolvido deixa a solução **mais** viscosa (pense na calda), não menos.",
         "C": "Os dois são água carbonatada; o texto não indica diferença de gás. Não há base para dizer que o comum tem mais gás dissolvido.",
         "D": "É o contrário: o comum tem **mais** massa de solutos, por causa do açúcar.",
         "E": "Mais soluto dissolvido **abaixa** a temperatura de congelamento (efeito crioscópico). O comum congela a uma temperatura menor, não maior."},
        "Diferença entre os dois = **açúcar**. Pergunte: o que muda numa solução quando se dissolve muita massa de soluto? Massa (e densidade) sobe; ponto de congelamento desce.",
        [rec("densidade", "correta"), rec("ass131", "analise", "Plataforma Assaad"), rec("desc131", "analise", "Descomplica")],
        [cl(QUI, "Água", "Concentração das soluções", "Densidade de refrigerante comum × diet pela massa de açúcar dissolvida"),
         cl(QUI, "Água", "Aspectos qualitativos das propriedades coligativas das soluções", "Mais soluto abaixa o ponto de congelamento")],
        "**Objetivo:** relacionar a quantidade de soluto a propriedades da solução.\n\n**O que facilita:** o experimento clássico da lata que afunda ou boia.\n\n**O que dificulta:** E exige saber o sentido do efeito crioscópico; D é uma inversão rápida.\n\n**Dados do INEP:** H18 (relacionar propriedades de produtos às finalidades a que se destinam); dificuldade mediana.",
        "Faça o experimento: um balde com água e duas latas fechadas (comum e diet). A comum afunda; a diet boia. Peça que os alunos estimem a massa de açúcar numa lata pelo rótulo e expliquem a diferença.",
        "O texto-base é um artigo da revista Química Nova na Escola com um método simples para estimar açúcar e CO₂ em refrigerantes; o consumo de bebidas açucaradas é ligado ao aumento de obesidade e diabetes.",
        recp("densidade"),
        fontes(131)),
    "132": mc(
        "Um motorista mede a pressão dos pneus **quentes**, depois de uma viagem: pressão P₀ e temperatura T₀. Depois o carro fica parado e os pneus esfriam até a temperatura ambiente T. **Volume e quantidade de ar não mudam.** O ar é um gás ideal.\n\nA pergunta: qual gráfico P × T representa o resfriamento?",
        "Volume e quantidade de gás constantes → **transformação isocórica** (isovolumétrica). Pela equação dos gases (PV = nRT): **P = (nR/V)·T** → a pressão é **diretamente proporcional** à temperatura absoluta. O gráfico é um trecho de **reta que aponta para a origem**. Esfriando de T₀ para T, a pressão **cai** de P₀ para um valor menor, descendo pela reta. É o gráfico da alternativa **E**.",
        {"A": "Mostra a pressão constante enquanto a temperatura cai e depois a pressão caindo com temperatura constante: são duas transformações (isobárica e isotérmica) que não correspondem ao enunciado.",
         "B": "Pressão constante enquanto esfria seria uma transformação **isobárica**, que exigiria o volume diminuir. O volume do pneu não muda.",
         "C": "A curva mostra a pressão **subindo** quando a temperatura cai, como uma hipérbole; isso não acontece a volume constante.",
         "D": "Também mostra a pressão **subindo** enquanto o pneu esfria, o contrário de P ∝ T."},
        "Volume constante → **P/T constante**. No gráfico P × T (T em kelvin), a transformação é uma reta que, prolongada, passa pela origem.",
        [rec("isocorica", "correta"), rec("gay_lussac", "dica"), rec("ass132", "analise", "Plataforma Assaad"), rec("desc132", "analise", "Descomplica")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Comportamento de Gases ideais", "Transformação isocórica: P proporcional a T no resfriamento dos pneus"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura de gráficos P × T")],
        "**Objetivo:** reconhecer graficamente uma transformação a volume constante.\n\n**O que facilita:** o enunciado diz explicitamente que volume e quantidade de ar não mudam.\n\n**O que dificulta:** quem confunde as transformações escolhe a hipérbole (C), que é a forma da isotérmica no gráfico P × V.\n\n**Dados do INEP:** H21 (utilizar leis físicas para interpretar processos no contexto da termodinâmica); dificuldade mediana.",
        "Faça uma tabela das três transformações (isotérmica, isobárica, isocórica) com: o que fica constante, a relação entre as outras duas grandezas e o formato do gráfico. Depois pergunte por que o manual manda calibrar os pneus frios.",
        "Calibrar pneus quentes leva a pressão abaixo do ideal quando eles esfriam; pneus murchos aumentam o consumo de combustível e o desgaste.",
        recp("isocorica", "gay_lussac"),
        fontes(132)),
    "133": mc(
        "Detergentes comuns no esgoto formam espuma que impede a entrada de oxigênio na água. O texto diz que os microrganismos **não conseguem quebrar moléculas ramificadas**. A figura mostra um tensoativo **não biodegradável**: uma cadeia carbônica **cheia de ramificações**, ligada a um anel benzênico com o grupo sulfonato (–SO₃⁻ Na⁺).\n\nA pergunta: que mudança tornaria o detergente biodegradável?",
        "A pista está no texto: o problema é a **ramificação**. Os microrganismos degradam bem cadeias **lineares** (normais). Trocando a cadeia ramificada por uma **cadeia normal**, mantendo a parte polar, o detergente continua funcionando e passa a ser biodegradável. Resposta **E**.\n\nFoi exatamente essa troca que a indústria fez nas décadas de 1960: os detergentes ramificados deram lugar aos alquilbenzenossulfonatos **lineares** (LAS).",
        {"A": "Sem a parte polar, a molécula deixa de ser tensoativa: não \"agarra\" a água e não limpa mais.",
         "B": "O anel aromático não é o problema apontado no texto; o obstáculo à degradação é a ramificação da cadeia.",
         "C": "Trocar o grupo aniônico por um neutro muda o tipo de detergente, mas a cadeia continuaria ramificada e difícil de degradar.",
         "D": "Um grupo catiônico também mantém a cadeia ramificada; a biodegradabilidade não melhoraria."},
        "Quando o texto dá a causa do problema (\"não quebram moléculas ramificadas\"), a solução é mexer **nessa** causa.",
        [rec("las", "correta"), rec("tensoativo", "A"), rec("blog133", "analise", "Blog do Vestibular"), rec("ass133", "analise", "Plataforma Assaad")],
        [cl(QUI, "Compostos de Carbono", "Óleos e gorduras, sabões e detergentes sintéticos", "Detergente biodegradável: cadeia carbônica normal × ramificada"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição e tratamento de água", "Espuma de detergentes em rios e biodegradabilidade")],
        "**Objetivo:** propor uma modificação estrutural com base numa informação do texto.\n\n**O que facilita:** o texto entrega a causa (ramificação).\n\n**O que dificulta:** reconhecer, na fórmula de bastão, que a cadeia é ramificada; e as alternativas sobre o grupo polar parecem técnicas.\n\n**Dados do INEP:** H27 (avaliar propostas de intervenção no meio ambiente aplicando conhecimentos químicos); difícil.",
        "Desenhe as duas versões da molécula (ramificada e linear) e mostre a cabeça polar e a cauda apolar. Depois leia rótulos de detergentes e procure a menção \"biodegradável\" e o nome do tensoativo (geralmente LAS ou \"linear alquilbenzeno sulfonato\").",
        "Rios com espuma, como o Tietê em Pirapora do Bom Jesus (SP), ainda mostram o efeito de esgoto sem tratamento com detergentes; mesmo os biodegradáveis precisam de tratamento para se decompor.",
        recp("las", "tensoativo"),
        fontes(133, "https://www.blogdovestibular.com/enem/questao-resolvida-sobre-detergentes-tensoativos-do-enem.html")),
    "134": mc(
        "O **teste de micronúcleos** avalia se uma substância causa dano genético. Micronúcleos são pequenos núcleos ao lado do núcleo principal. O texto diz que são **fragmentos de DNA encapsulados**, que vêm do **fuso mitótico** durante a divisão.\n\nA pergunta: os micronúcleos se originam de quê?",
        "Na divisão celular, o DNA está organizado em **cromossomos**, presos ao fuso pelos centrômeros. Se um cromossomo se **quebra** (o fragmento sem centrômero não é puxado) ou um cromossomo inteiro **fica para trás**, esse material não entra no núcleo principal e forma um núcleo pequeno à parte: o micronúcleo. Resposta **E**.",
        {"A": "O nucléolo é uma região dentro do núcleo onde se fabricam ribossomos; ele desaparece na divisão e não forma micronúcleos.",
         "B": "Lisossomos são bolsas de enzimas digestivas no citoplasma; não têm DNA.",
         "C": "Ribossomos são feitos de RNA e proteínas; não têm DNA.",
         "D": "Mitocôndrias têm DNA próprio, mas não ficam presas ao fuso mitótico nem formam micronúcleos."},
        "\"Fragmentos de DNA\" + \"fuso mitótico\" = **cromossomos**. É o único item da lista que contém o DNA nuclear e se prende ao fuso.",
        [rec("micronucleo", "correta"), rec("genotox", "dica"), rec("ass134", "analise", "Plataforma Assaad"), rec("desc134", "analise", "Descomplica")],
        [cl(BIO, "Moléculas, células e tecidos", "Divisão celular", "Micronúcleos: fragmentos ou cromossomos perdidos na mitose"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Mutações gênicas e cromossômicas", "Ensaio de micronúcleos como teste de genotoxicidade")],
        "**Objetivo:** relacionar estrutura celular, DNA e divisão celular.\n\n**O que facilita:** o texto diz \"fragmentos de DNA\" e \"fuso mitótico\".\n\n**O que dificulta:** o nome \"micronúcleo\" lembra \"nucléolo\" (A). Mitocôndria (D) atrai quem lembra que ela tem DNA.\n\n**Dados do INEP:** H29 (interpretar experimentos ou técnicas que utilizam seres vivos); classificada como \"dificílima\".",
        "Mostre fotos de células com micronúcleos (há muitas em materiais de citogenética) e uma animação da anáfase. Peça que os alunos expliquem por que um fragmento sem centrômero \"se perde\".",
        "O teste de micronúcleos é usado para avaliar a segurança de medicamentos, agrotóxicos e cosméticos, e para monitorar trabalhadores expostos a radiação ou substâncias tóxicas.",
        recp("micronucleo", "genotox"),
        fontes(134)),
    "135": mc(
        "Na prospecção de petróleo, mede-se a velocidade do som nas camadas do subsolo. Uma camada de **450 m** de líquido está entre duas rochas. Um pulso sai da superfície; o **1º eco** (reflexão no topo do líquido) volta em **0,5 s**; o **2º eco** (reflexão no fundo do líquido) volta em **1,1 s**.\n\nA pergunta: qual a velocidade do som no líquido?",
        "Os dois ecos percorrem o mesmo caminho na rocha de cima. A **diferença** entre eles é o tempo gasto **dentro do líquido**, descendo e subindo:\n\n**1. Tempo extra:** 1,1 − 0,5 = **0,6 s**.\n\n**2. Distância no líquido (ida e volta):** 2 × 450 = **900 m**.\n\n**3. Velocidade:** 900 ÷ 0,6 = **1.500 m/s**. Resposta **D**.",
        {"A": "270 sai de multiplicar em vez de dividir: 450 × 0,6.",
         "B": "540 também multiplica: 900 × 0,6.",
         "C": "≈ 818 sai de 900 ÷ 1,1: usa o tempo total do 2º eco, esquecendo que 0,5 s foram gastos na rocha.",
         "E": "1.800 sai de 900 ÷ 0,5: usa o tempo do 1º eco, que não tem relação com o líquido."},
        "Em problemas de eco, lembre o **ida e volta** (distância dobrada) e use a **diferença** de tempos para isolar uma camada.",
        [rec("sismica", "correta"), rec("ass135", "analise", "Plataforma Assaad"), rec("blog135", "analise", "Blog do Vestibular"), rec("desc135", "analise", "Descomplica")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Ondas em diferentes meios de propagação", "Eco e velocidade do som numa camada líquida do subsolo"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Descrições do movimento e sua interpretação: quantificação do movimento e sua descrição matemática e gráfica", "v = Δs/Δt com ida e volta do pulso")],
        "**Objetivo:** usar tempos de eco para calcular a velocidade de uma onda numa camada.\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** perceber que é preciso usar a **diferença** de tempos e a distância **dobrada**. Cada distrator corresponde a um erro conferido (C usa 1,1 s; E usa 0,5 s; A e B multiplicam).\n\n**Dados do INEP:** H19 (avaliar métodos das ciências naturais que contribuam para diagnosticar ou solucionar problemas); difícil.",
        "Compare com o sonar dos morcegos e dos navios. Depois proponha a pergunta inversa: se o líquido fosse água (cerca de 1.500 m/s) e a camada tivesse 900 m, em quanto tempo chegaria o 2º eco?",
        "A sísmica de reflexão é a principal ferramenta para mapear reservatórios antes de perfurar poços, inclusive no pré-sal; no mar, os pulsos são gerados por canhões de ar comprimido.",
        recp("sismica"),
        fontes(135, "https://www.blogdovestibular.com/enem/questao-resolvida-sobre-prospeccao-de-petroleo-do-enem.html")),
    "136": mc(
        "Um artista esculpe um **cone** de altura 36 cm e diâmetro da base 18 cm. Tira dele um **cone menor** (da ponta) cuja base tem diâmetro 6 cm, ficando com um **tronco de cone**. Depois **fura** o tronco com um cilindro de diâmetro 6 cm, de base a base, no mesmo eixo. A madeira tem 0,6 g por cm³. Use π = 3.\n\nA pergunta: qual a massa da escultura?",
        "**1. Cone pequeno (semelhança):** o raio cai de 9 para 3 (1/3 do original), então a altura também é 1/3: 36 ÷ 3 = **12 cm**. O tronco tem altura 36 − 12 = **24 cm**.\n\n**2. Volume do tronco:** cone grande − cone pequeno = (1/3)·3·9²·36 − (1/3)·3·3²·12 = 2.916 − 108 = **2.808 cm³**.\n\n**3. Furo (cilindro de raio 3 e altura 24):** 3·3²·24 = **648 cm³**.\n\n**4. Escultura:** 2.808 − 648 = **2.160 cm³** → massa = 2.160 × 0,6 = **1.296 g**. Resposta **B**.",
        {"A": "1.198,8 g corresponde a 1.998 cm³. Não identificamos um erro comum que leve a esse volume; ele fica abaixo do volume correto (2.160 cm³) sem relação com as etapas da conta.",
         "C": "1.360,8 g sai de esquecer de retirar o cone pequeno: 2.916 − 648 = 2.268 cm³.",
         "D": "4.665,6 g sai de calcular os cones sem o fator 1/3 (como se fossem cilindros): 8.748 − 324 − 648 = 7.776 cm³.",
         "E": "4.860 g sai de usar o cone sem o 1/3 e sem retirar o cone pequeno: 8.748 − 648 = 8.100 cm³."},
        "Volume do cone = **(1/3)·π·r²·h**. Tronco = cone grande − cone pequeno. E a altura do cilindro do furo é a altura do **tronco**, não a do cone.",
        [rec("tronco_geo", "correta"), rec("ass136", "analise", "Plataforma Assaad"), rec("desc136", "analise", "Descomplica")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Volume de tronco de cone com furo cilíndrico e massa pela densidade"),
         cl(MAT, "Conhecimentos geométricos", "congruência e semelhança de triângulos", "Semelhança para achar a altura do cone retirado")],
        "**Objetivo:** combinar semelhança, volumes de cone e cilindro e densidade.\n\n**O que facilita:** π = 3 e números que se simplificam.\n\n**O que dificulta:** muitas etapas. As alternativas C, D e E saem de erros conferidos (esquecer o cone pequeno, esquecer o 1/3).\n\n**Dados do INEP:** H8 (resolver situação-problema que envolva conhecimentos geométricos de espaço e forma); difícil.",
        "Peça que os alunos façam um esquema de \"subtrações\" antes de calcular: cone grande → − cone pequeno → − cilindro. Depois compare com a fórmula direta do tronco, V = (πh/3)(R² + Rr + r²), e confira que dá o mesmo.",
        "Problemas de volume com densidade são o dia a dia de marcenaria, fundição e impressão 3D, em que se estima a quantidade de material e o peso da peça antes de produzi-la.",
        recp("tronco_geo"),
        fontes(136)),
    "137": mc(
        "Uma empresa tem 100 funcionários: **75 na Produção**, ganhando **R$ 2.000,00**, e **25 na Administração**, ganhando **R$ 7.000,00**.\n\nA pergunta: qual a média dos salários dos 100 funcionários?",
        "É uma **média ponderada**: cada salário \"pesa\" pelo número de pessoas que o recebem.\n\nTotal pago: 75 × 2.000 + 25 × 7.000 = 150.000 + 175.000 = **325.000**.\n\nMédia: 325.000 ÷ 100 = **R$ 3.250,00**. Resposta **C**.",
        {"A": "R$ 2.000,00 é o salário mais frequente (a **moda**), não a média.",
         "B": "Não achamos um erro comum que leve a R$ 2.500,00. Para a média dar esse valor, a Administração teria de ter só 10% dos funcionários (0,9 × 2.000 + 0,1 × 7.000), e não 25%.",
         "D": "R$ 4.500,00 é a média simples dos dois salários, (2.000 + 7.000) ÷ 2, sem levar em conta quantas pessoas ganham cada um.",
         "E": "R$ 9.000,00 é a soma dos dois salários, não uma média."},
        "Quando os grupos têm tamanhos diferentes, a média é **ponderada**: some tudo o que foi pago e divida pelo número total de pessoas.",
        [rec("media", "correta"), rec("moda", "A"), rec("ass137", "analise", "Plataforma Assaad"), rec("desc137", "analise", "Descomplica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média ponderada de salários por setor")],
        "**Objetivo:** calcular uma média ponderada a partir de uma tabela.\n\n**O que facilita:** números redondos.\n\n**O que dificulta:** a armadilha da média simples (D).\n\n**Dados do INEP:** H27 (calcular medidas de tendência central de dados expressos em tabela de frequências); fácil.",
        "Peça que os alunos calculem também a mediana e a moda dos salários (as duas dão R$ 2.000,00) e discutam qual medida representa melhor o \"salário típico\" da empresa.",
        "Médias salariais divulgadas por empresas e órgãos de pesquisa costumam ser puxadas para cima pelos maiores salários; por isso a mediana também é usada em estatísticas de renda.",
        recp("media", "moda"),
        fontes(137)),
    "138": mc(
        "Para ganhar um voucher, o cliente tira uma bolinha de cada urna e precisa tirar **duas pretas**. Hoje: P(preta em A) = 20%; P(preta em B) = 25%. A urna B tem **4 pretas**. O gerente quer que a chance de ganhar seja **no máximo 1%**, só **adicionando bolinhas brancas na urna B**.\n\nA pergunta: qual o número mínimo de brancas a adicionar?",
        "**1. Urna B hoje:** 4 pretas são 25% → total 16 → **12 brancas**.\n\n**2. Eventos independentes:** P(ganhar) = P(A) × P(B) = 0,20 × P(B) ≤ 0,01 → **P(B) ≤ 0,05**.\n\n**3. Total necessário em B:** 4 ÷ total ≤ 0,05 → total ≥ **80** bolinhas → brancas ≥ 76.\n\n**4. A adicionar:** 76 − 12 = **64**. Resposta **C**.",
        {"A": "Não achamos um erro comum que leve a 20. Com 20 brancas a mais, a urna B teria 4 pretas em 36 bolinhas (≈ 11%), e a chance de ganhar seria ≈ 2,2%, acima de 1%.",
         "B": "60 sai de subtrair o total atual (16) das 76 brancas necessárias: mistura número de brancas com total de bolinhas.",
         "D": "68 sai de 80 − 12: subtrai as brancas atuais do **total** necessário, esquecendo que as 4 pretas também ocupam lugar.",
         "E": "80 é o **total** de bolinhas que a urna B deve ter, não quantas brancas acrescentar."},
        "Primeiro descubra **quantas bolinhas há agora** (pela porcentagem dada); depois calcule o total necessário; por fim subtraia.",
        [rec("independencia", "correta"), rec("ass138", "analise", "Plataforma Assaad"), rec("desc138", "analise", "Descomplica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Eventos independentes: produto de probabilidades em duas urnas"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Inequação para o número mínimo de bolinhas")],
        "**Objetivo:** usar o produto de probabilidades e uma inequação para ajustar uma urna.\n\n**O que facilita:** a urna A não muda.\n\n**O que dificulta:** é preciso deduzir que a urna B tem 12 brancas hoje e não confundir \"total\" com \"brancas\". B, D e E saem de confusões conferidas.\n\n**Dados do INEP:** H30 (avaliar propostas de intervenção na realidade utilizando estatística e probabilidade); classificada como \"dificílima\".",
        "Simule com tampinhas: uma urna com 1 preta e 4 brancas (20%) e outra com 1 preta e 3 brancas (25%). Os alunos fazem 40 sorteios duplos e comparam a frequência de \"duas pretas\" com 5%. Depois discutam como o gerente reduziria a chance para 1%.",
        "Promoções com sorteio precisam de autorização e regras claras no Brasil; calcular a probabilidade de prêmio é o que permite à empresa prever o custo da promoção.",
        recp("independencia"),
        fontes(138)),
    "139": mc(
        "A tabela mostra as vendas de dois produtos de abril a junho: **produto I**: 80, 90, 100; **produto II**: 190, 170, 150. O gerente vai **parar de produzir o II no mês seguinte** àquele em que as vendas de I superarem as de II. As variações mensais se mantêm.\n\nA pergunta: em que mês o produto II parou de ser produzido?",
        "**Padrões:** I sobe **10** por mês; II cai **20** por mês.\n\n| Mês | I | II |\n|---|---|---|\n| Junho | 100 | 150 |\n| Julho | 110 | 130 |\n| **Agosto** | **120** | **110** |\n\nEm **agosto**, I (120) passa II (110) pela primeira vez. O gerente para no **mês seguinte**: **setembro**. Resposta **D**.",
        {"A": "Em junho, I (100) ainda vende bem menos que II (150).",
         "B": "Em julho, I (110) ainda está abaixo de II (130).",
         "C": "Agosto é o mês em que I **supera** II; a produção só para no mês **seguinte**.",
         "E": "Outubro passa um mês do momento da decisão."},
        "Leia a regra com calma: \"no mês **seguinte** àquele em que...\". Encontre o mês do gatilho e some um.",
        [rec("ass139", "correta", "Plataforma Assaad"), rec("blog139", "analise", "Blog do Vestibular"), rec("desc139", "analise", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "sequências e progressões", "Progressões aritméticas crescente e decrescente: mês em que uma supera a outra"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de tabela de vendas mensais")],
        "**Objetivo:** identificar padrões lineares numa tabela e projetá-los.\n\n**O que facilita:** variações constantes e números pequenos.\n\n**O que dificulta:** a armadilha do \"mês seguinte\" (C).\n\n**Dados do INEP:** H24 (utilizar informações expressas em gráficos ou tabelas para fazer inferências); dificuldade mediana.",
        "Peça que os alunos escrevam as duas vendas como funções do mês (I = 80 + 10n; II = 190 − 20n, com n = 0 em abril) e resolvam a inequação I > II. Depois comparem com a tabela.",
        "Decidir quando descontinuar um produto pela tendência de vendas é uma tarefa comum em gestão; projeções lineares simples são o primeiro passo dessas análises.",
        recp("ass139"),
        fontes(139, "https://www.blogdovestibular.com/enem/questao-resolvida-envolvendo-analise-de-tabelas-e-venda-de-produtos-do-enem.html")),
    "140": mc(
        "Um gráfico de barras mostra quantas viagens cada um dos **160 motoristas** fez: 1 viagem: 10 motoristas; 2: 10; **3: 55**; 4: 25; 5: 0; 6: 50; 7: 10.\n\nA pergunta: como se comparam média, mediana e moda?",
        "**Moda:** valor mais frequente → **3** viagens (55 motoristas).\n\n**Mediana:** com 160 dados, ficam no meio o 80º e o 81º. Acumulando: até 1 → 10; até 2 → 20; até 3 → 75; até 4 → 100. O 80º e o 81º têm **4** viagens → mediana = **4**.\n\n**Média:** (1·10 + 2·10 + 3·55 + 4·25 + 6·50 + 7·10) ÷ 160 = 665 ÷ 160 ≈ **4,16**.\n\nOrdem: **moda (3) < mediana (4) < média (≈ 4,16)**. Resposta **E**.",
        {"A": "Põe a moda como a maior medida; mas a moda (3) é a menor das três.",
         "B": "Exigiria mediana igual à moda (3); contando os dados, a mediana é 4.",
         "C": "Também coloca a moda como a maior, o que não ocorre.",
         "D": "É o que dá quem calcula a média **simples** dos valores que aparecem (1, 2, 3, 4, 6, 7): 23 ÷ 6 ≈ 3,83, abaixo da mediana. A média correta é ponderada pelo número de motoristas."},
        "Com tabela de frequências, a média é **ponderada** pelas frequências; para a mediana, **acumule** as frequências até passar da metade.",
        [rec("mediana", "correta"), rec("media", "D"), rec("moda", "dica"), rec("blog140", "analise", "Blog do Vestibular")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Moda, mediana e média ponderada a partir de gráfico de barras"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de frequências num gráfico de barras horizontais")],
        "**Objetivo:** calcular e comparar as três medidas de tendência central a partir de um gráfico de frequências.\n\n**O que facilita:** o gráfico é claro e as frequências são múltiplos de 5.\n\n**O que dificulta:** a mediana exige acumular as frequências; a média exige ponderar. Quem faz média simples dos valores cai em D (conferido: 23/6 ≈ 3,83).\n\n**Dados do INEP:** H27 (calcular medidas de tendência central de dados em tabela de frequências); difícil.",
        "Peça que os alunos montem a tabela de frequências com uma coluna de frequência acumulada e uma de \"valor × frequência\". Depois discuta por que os 50 motoristas com 6 viagens puxam a média para cima da mediana.",
        "Plataformas de transporte por aplicativo divulgam números médios de viagens e ganhos; saber a diferença entre média e mediana ajuda a interpretar essas estatísticas.",
        recp("mediana", "media", "moda", "qb140"),
        fontes(140, "https://www.blogdovestibular.com/questoes/questao-resolvida-moda-mediana-media-enem-2023.html")),
}

salvar(PROVA, F)

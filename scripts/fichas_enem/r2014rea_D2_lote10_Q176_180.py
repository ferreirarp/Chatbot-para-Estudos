#!/usr/bin/env python3
"""ENEM 2014, 2ª aplicação, 2º dia (caderno 6): fichas das questões 176 a 180 (Matemática).

Todas as contas (resposta e valores dos distratores) foram conferidas em Python antes de gravar.
"""
from base import cl, mc, salvar
from r2014rea_D2_comum import PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
registrar("176", "barras-de-cobre-cilindricas-sao-utilizadas-para-fazer-aterramentos-eletricos-durante-instalacao/", AS + "27921")
# 177: o título da página do Descomplica diz "Questão 176", mas o endereço e o texto são os desta questão.
registrar("177", "o-brasil-e-o-quarto-produtor-mundial-de-alimentos-mas-aproximadamente-64-toneladas/", AS + "27923")
registrar("178", "um-confeiteiro-deseja-fazer-um-bolo-cuja-receita-indica-utilizacao-de-acucar-e-farinha-de-trigo/", AS + "27925")
registrar("179", "uma-fundicao-de-aluminio-utiliza-como-materiaprima-lingotes-de-aluminio-para-fabricacao-de-pecas/", AS + "27928")
registrar("180", "o-modelo-matematico-desenvolvido-por-kirschner-e-webb-descreve-dinamica-da-interacao-das-celulas/", AS + "27931")

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
MAT = "Matemática"
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
VOL = "comprimentos, áreas e volumes"

F = {
    "176": mc(
        "Uma barra de cobre cilíndrica de aterramento tem densidade ρ, massa m, diâmetro D = 2R e altura h. Uma nova barra tem a **mesma densidade**, mas o **dobro da massa** e o **dobro do diâmetro**. Dados: ρ = m/V e V = π · R² · h.\n\nA pergunta: como a altura da nova barra se compara à da primeira?",
        "1) Mesma densidade e o dobro da massa → o **volume dobra**: V' = 2V.\n2) Dobro do diâmetro → o raio dobra → a área da base fica **4 vezes maior**: π(2R)² = 4πR².\n3) V' = 4πR² · h' = 2πR²h → h' = **h/2**. A nova barra tem **metade** da altura. Resposta **B**.",
        {"A": "A quarta parte considera só que a área quadruplicou, esquecendo que o volume dobrou.",
         "C": "Altura igual exigiria que o volume crescesse 4 vezes, mas ele só dobra.",
         "D": "O dobro considera só que a massa dobrou, esquecendo o aumento da base.",
         "E": "O quádruplo inverte a relação entre a área da base e a altura."},
        "O que acontece com o volume se a massa dobra e a densidade é a mesma? E com a área da base se o raio dobra?",
        recs("176"),
        [cl(MAT, GEO, VOL, "Volume do cilindro e efeito de mudar raio e altura"),
         cl(MAT, NUM, "relações de dependência entre grandezas", "Densidade, massa e volume")],
        prof("176",
             "relacionar densidade, massa, volume e dimensões de um cilindro para comparar alturas.",
             "as fórmulas são dadas no enunciado.",
             "é preciso combinar dois efeitos (volume dobra, base quadruplica), e A e D atraem quem considera só um deles."),
        "Peça que a turma encha de água dois copos cilíndricos de diâmetros diferentes com o mesmo volume e compare as alturas.",
        "O aterramento elétrico é exigido pela norma NBR 5410 nas instalações residenciais, principalmente para chuveiros e tomadas de três pinos.",
        recsp("176"),
        fontes("176")),
    "177": mc(
        "De cada 100 toneladas de alimentos produzidas no Brasil, cerca de **64 toneladas são perdidas**: 20 na colheita, 8 no transporte e armazenamento, 15 na indústria de processamento, 1 no varejo e **20 no processamento culinário e nos hábitos alimentares**.\n\nA pergunta: as perdas no processamento culinário e nos hábitos alimentares representam que porcentagem do **total perdido**?",
        "A base da porcentagem é o **total perdido**, 64 toneladas (e não as 100 produzidas):\n20 ÷ 64 = 0,3125 = **31,25%**. Resposta **C**.",
        {"A": SEMORIGEM,
         "B": "20% usa como base as 100 toneladas produzidas, mas a pergunta é sobre o total perdido.",
         "D": "36% é a parte que **não** é perdida (100 − 64), e não a perda culinária.",
         "E": "44% subtrai a perda culinária do total perdido (64 − 20)."},
        "A pergunta pede a porcentagem em relação a quê: ao total produzido ou ao total perdido?",
        recs("177"),
        [cl(MAT, NUM, "porcentagem e juros", "Porcentagem de uma parte em relação a um subtotal")],
        prof("177",
             "calcular uma porcentagem tomando como base o total de perdas, e não o total produzido.",
             "a conta é uma divisão simples (20 ÷ 64).",
             "B atrai quem usa 100 como base sem ler com atenção o \"em relação ao total de alimentos que são perdidos\"."),
        "Peça que a turma calcule a porcentagem de cada etapa em relação às 64 toneladas e monte um gráfico de setores.",
        "O desperdício de alimentos é tema de campanhas e de lei no Brasil, como a Lei 14.016/2020, que facilita a doação de alimentos excedentes.",
        recsp("177"),
        fontes("177")),
    "178": mc(
        "Uma xícara comporta **120 g de farinha de trigo**. **Três** xícaras de açúcar correspondem, em gramas, a **quatro** xícaras de farinha.\n\nA pergunta: quantos gramas de açúcar cabem numa xícara?",
        "1) Quatro xícaras de farinha: 4 × 120 = **480 g**.\n2) Isso equivale a três xícaras de açúcar: 480 ÷ 3 = **160 g** por xícara. Resposta **D**.",
        {"A": "30 g divide 120 por 4, invertendo a relação.",
         "B": "40 g divide 120 por 3, sem considerar as 4 xícaras de farinha.",
         "C": "90 g multiplica 120 por 3/4, invertendo a proporção (o açúcar é mais pesado que a farinha por xícara).",
         "E": "360 g é o peso de três xícaras de farinha (3 × 120)."},
        "Quantos gramas pesam 4 xícaras de farinha? Esse peso cabe em quantas xícaras de açúcar?",
        recs("178"),
        [cl(MAT, NUM, "razões e proporções", "Equivalência entre medidas de xícara")],
        prof("178",
             "usar a proporção entre xícaras de açúcar e de farinha para achar a massa de açúcar por xícara.",
             "os números se dividem exatamente.",
             "C atrai quem inverte a proporção e conclui que a xícara de açúcar pesa menos que a de farinha."),
        "Peça que a turma pese, numa balança de cozinha, uma xícara de farinha e uma de açúcar e compare com o enunciado.",
        "Receitas profissionais preferem medidas em gramas, porque uma xícara de ingredientes diferentes tem massas diferentes.",
        recsp("178"),
        fontes("178")),
    "179": mc(
        "Gráfico de resfriamento do alumínio no molde (temperatura em °C × tempo em segundos), partindo de cerca de 680 °C, para três fluidos refrigerantes (I, II e III) e sem fluido. A peça só sai do molde a **100 °C**, e o desmolde não pode passar de **8 segundos**. No gráfico: a curva **III** chega a 100 °C em cerca de 4 s; a **II** chega a 100 °C perto de 14 s; a **I** e a sem fluido ainda estão acima de 300 °C aos 20 s.\n\nA pergunta: que fluido(s) pode(m) ser usado(s)?",
        "Basta ver qual curva chega a **100 °C antes de 8 s**:\n- III: chega a 100 °C por volta de 4 s (atende);\n- II: só chega perto de 14 s (não atende);\n- I e sem fluido: nem chegam a 100 °C no tempo do gráfico.\nSó o fluido **III** atende. Resposta **C**.",
        {"A": "Os fluidos I e II não resfriam a peça até 100 °C em 8 segundos.",
         "B": "O fluido II só chega a 100 °C por volta de 14 segundos.",
         "D": "Sem fluido, a peça ainda está acima de 500 °C aos 20 segundos.",
         "E": "O fluido III atende: chega a 100 °C antes de 8 segundos."},
        "Trace uma linha horizontal em 100 °C e uma vertical em 8 s. Que curva passa por 100 °C antes dos 8 s?",
        recs("179"),
        [cl(MAT, ALG, "gráficos e funções", "Leitura de curvas de resfriamento"),
         cl(MAT, EST, "representação e análise de dados", "Comparação de curvas num mesmo gráfico")],
        prof("179",
             "ler um gráfico com várias curvas para verificar qual atende a duas condições (100 °C e 8 s).",
             "a curva III cai bem mais rápido que as outras.",
             "B atrai quem vê a curva II chegar a 100 °C sem conferir o tempo."),
        "Peça que a turma meça a temperatura de um copo de água quente a cada minuto e desenhe a curva de resfriamento.",
        "A fundição sob pressão de alumínio é usada na fabricação de peças de carros e eletrodomésticos.",
        recsp("179"),
        fontes("179")),
    "180": mc(
        "O modelo de Kirschner e Webb descreve a interação entre as células não infectadas do sistema imunológico e o vírus HIV. Cinco gráficos (A a E) mostram a quantidade dessas células (células/mL) ao longo do tempo (dias) em cinco pacientes. Quando as células não infectadas são **extintas**, o paciente fica mais suscetível à morte. Nos gráficos: A chega a zero perto de 3 500 dias; B, perto de 2 800; **D, perto de 2 000 a 2 500 dias, após uma queda brusca por volta de 1 200**; C e E estabilizam acima de zero.\n\nA pergunta: que gráfico representa o paciente que ficou mais rapidamente suscetível à morte?",
        "O paciente fica suscetível quando a curva **chega a zero** (células extintas). O mais rápido é aquele cuja curva **toca o eixo do tempo primeiro**. No gráfico **D**, as células caem bruscamente por volta de 1 200 dias e se extinguem antes das dos outros pacientes. Resposta **D**.",
        {"A": "No gráfico A, as células só se extinguem perto de 3 500 dias.",
         "B": "No gráfico B, a extinção ocorre perto de 2 800 dias, depois da do D.",
         "C": "No gráfico C, as células caem, mas se estabilizam acima de zero; não há extinção.",
         "E": "No gráfico E, as células também se estabilizam acima de zero."},
        "Em qual gráfico a curva chega a zero primeiro, olhando o eixo do tempo?",
        recs("180"),
        [cl(MAT, ALG, "gráficos e funções", "Comparação de gráficos: momento em que a função chega a zero"),
         cl(MAT, EST, "representação e análise de dados", "Leitura de gráficos de um modelo matemático")],
        prof("180",
             "comparar gráficos para identificar em qual a função atinge zero mais cedo.",
             "o critério (células extintas) é dado no enunciado.",
             "C e E começam a cair cedo, mas não chegam a zero, e o aluno precisa olhar o fim das curvas."),
        "Mostre à turma como modelos matemáticos com gráficos são usados para prever a evolução de doenças.",
        "Com o tratamento antirretroviral, distribuído gratuitamente pelo SUS desde 1996, pessoas com HIV mantêm o sistema imunológico preservado por décadas.",
        recsp("180"),
        fontes("180")),
}

salvar(PROVA, F)

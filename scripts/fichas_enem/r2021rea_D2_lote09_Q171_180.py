#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 171 a 180."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D2_CD7"
MAT = "Matemática"

# páginas que apareceram nas buscas desta sessão
ASS = {n: f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-enem-2021-ppl/" for n in (171, 172, 173, 180)}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2021 PPL, caderno azul: resolução comentada (Plataforma Assaad)", u, "comentario")
XQ177 = "https://paginas.xequematenem.com.br/blog/questao-177-enem-ppl-2021"
novo("xq177", "Questão 177 do ENEM PPL 2021: gabarito e resolução (Xequemat)", XQ177, "comentario")

SEM = ("\n\n**Resolução publicada:** não encontrei resolução específica desta questão da reaplicação nas buscas; "
       "a resposta foi conferida por dois caminhos (descritos acima) e bate com o gabarito oficial.")


def fontes(n, *extra):
    return ((ASS[n],) if n in ASS else ()) + extra


F = {
    "171": mc(
        "**Descenso noturno** é a queda de **10% ou mais** da pressão arterial sistólica durante o sono, em relação à vigília. O exame MAPA registra a pressão por 24 h; o período de sono aparece **hachurado em cinza**. Cinco gráficos de pacientes são mostrados; só **um** paciente **não** tem descenso.\n\nA pergunta: qual gráfico mostra a **ausência** de descenso noturno?",
        "Compare, em cada gráfico, a pressão **dentro da faixa cinza** (sono) com a pressão **fora dela** (vigília). Nos gráficos A a D, a curva cai claramente ao entrar na faixa cinza e sobe ao sair. No gráfico **E**, a curva quase não muda durante o sono: a queda é pequena, **menor que 10%**. É o paciente sem descenso. Resposta **E**.\n\n*Observação:* nas imagens do banco os números do eixo vertical estão cortados; a leitura é feita pela forma das curvas, como na resolução da Plataforma Assaad.",
        {"A": "Há queda nítida da pressão logo no início do sono (faixa cinza) e recuperação ao acordar: descenso presente.",
         "B": "A pressão cai bem durante o período de sono: descenso presente.",
         "C": "Queda clara ao entrar no sono, que se mantém até o fim da faixa cinza: descenso presente.",
         "D": "Também mostra queda nítida no período de sono."},
        "Olhe só a parte **cinza**: em qual gráfico a curva quase não desce?",
        [rec("ass171", "correta", "Plataforma Assaad"), rec("hipertensao", "dica")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de gráfico de pressão arterial em 24 horas"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Redução de 10% como critério")],
        "**Objetivo:** interpretar gráficos e comparar variações.\n\n**O que facilita:** a diferença visual entre E e os outros é clara.\n\n**O que dificulta:** a faixa de sono muda de horário em cada gráfico; o aluno precisa olhar a faixa, não o relógio.\n\n**Dados do INEP:** H15 (identificar a relação de dependência entre grandezas); fácil (nota 648).\n\n**Problema nos dados:** nas figuras Q171_f1 a f5 os rótulos do eixo vertical (valores da pressão) estão cortados.",
        "Mostre um laudo de MAPA real (anonimizado) e peça que a turma calcule a queda percentual noturna.",
        "A ausência de descenso noturno está associada a maior risco de AVC e infarto, como diz o artigo citado; por isso o MAPA é pedido para hipertensos.",
        recp("ass171", "hipertensao"),
        fontes(171)),
    "172": mc(
        "Um gráfico da ANP mostra o preço médio da gasolina (R$/L) em seis datas: 15/out **3,654**; 5/nov **3,676**; 3/dez **3,655**; 9/dez **3,691**; 30/dez **3,755**; 13/jan/16 **3,773**.\n\nA pergunta: em qual intervalo ocorreu o **maior aumento**, em valor absoluto?",
        "Calcule a variação em cada intervalo:\n\n- 15/out → 5/nov: +0,022\n- 5/nov → 3/dez: **−0,021** (queda)\n- 3/dez → 9/dez: +0,036\n- **9/dez → 30/dez: +0,064**\n- 30/dez → 13/jan: +0,018\n\nO maior aumento é de 9/dez a 30/dez. Resposta **D**.",
        {"A": "Aumento de R$ 0,022, menor que o de D.",
         "B": "Nesse intervalo o preço **caiu** (−0,021).",
         "C": "Aumento de R$ 0,036: o segmento é bem inclinado no gráfico porque o intervalo é curto (6 dias), mas o aumento total é menor que o de D.",
         "E": "Aumento de apenas R$ 0,018."},
        "Faça as subtrações. Não se guie pela **inclinação** do traço: intervalos curtos parecem íngremes.",
        [rec("ass172", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Variação absoluta em gráfico de linha")],
        "**Objetivo:** calcular variações a partir de um gráfico.\n\n**O que facilita:** os valores estão escritos.\n\n**O que dificulta:** C (3/dez a 9/dez) tem a maior inclinação, o que confunde taxa com variação total. Variações conferidas em Python.\n\n**Dados do INEP:** H20 (interpretar gráfico cartesiano que represente relações entre grandezas); facílima (nota 540).",
        "Diferencie com a turma \"maior aumento\" de \"aumento mais rápido\": calcule também o aumento por dia em cada intervalo.",
        "A ANP publica semanalmente o Levantamento de Preços de Combustíveis, base de gráficos como este.",
        recp("ass172"),
        fontes(172)),
    "173": mc(
        "Um gráfico mostra o rendimento de um carro flex: **13 km/L com gasolina** e **9 km/L com álcool**. Numa viagem de **1.009 km**, os primeiros **559 km** foram com gasolina e o restante com álcool.\n\nA pergunta: qual o rendimento médio na viagem toda?",
        "**1. Gasolina:** 559 ÷ 13 = **43 L**.\n\n**2. Álcool:** 1.009 − 559 = 450 km → 450 ÷ 9 = **50 L**.\n\n**3. Total:** 93 L.\n\n**4. Rendimento médio:** 1.009 ÷ 93 ≈ **10,85 km/L** ≈ 10,84. Resposta **C**.",
        {"A": "9,90 km/L não corresponde a um erro que reproduzi.",
         "B": "10,43 km/L = 1.009 ÷ (559/9 + 450/13): trocou os rendimentos de gasolina e álcool (conta conferida).",
         "D": "11,00 km/L = (13 + 9) ÷ 2: média simples dos rendimentos, que não vale porque as distâncias são diferentes (conferido).",
         "E": "12,11 km/L não corresponde a um erro que reproduzi."},
        "Rendimento médio = **distância total ÷ litros totais**. Não faça a média dos rendimentos.",
        [rec("ass173", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Rendimento médio de combustível em trechos diferentes"),
         cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de gráfico de função linear km × L")],
        "**Objetivo:** calcular uma média ponderada (razão entre totais).\n\n**O que facilita:** as divisões são exatas (43 e 50).\n\n**O que dificulta:** a tentação da média simples (D). B e D conferidos em Python; A e E sem origem reproduzida. A resposta exata é 10,849…, que a alternativa C traz como 10,84.\n\n**Dados do INEP:** H20; mediana (nota 706).",
        "Compare com a turma a média simples (11) com a ponderada (10,85) e discuta em que situação as duas coincidem (trechos com o mesmo consumo de litros).",
        "A regra prática dos 70% (o álcool compensa se custar até 70% da gasolina) vem justamente da diferença de rendimento mostrada no gráfico.",
        recp("ass173", "etanol_br"),
        fontes(173)),
    "174": mc(
        "A velocidade de uma partícula de fluido num tubo é **V(x) = K²(R² − x²)**, em que R é o raio do tubo, x a distância da partícula ao centro e K uma constante positiva.\n\nA pergunta: para qual x a velocidade é **máxima**?",
        "K² e R² são constantes positivas. V fica maior quando se subtrai o **menor** valor possível de x². Como x² ≥ 0, o menor valor é **x² = 0**, ou seja, **x = 0**: a partícula no **centro** do tubo é a mais rápida (V máx = K²R²). Resposta **A**.",
        {"B": "Em x = R (na parede do tubo), V = K²(R² − R²) = 0: é a velocidade **mínima**.",
         "C": "x = 2R fica fora do tubo (a distância ao centro não pode passar de R).",
         "D": "KR não anula nem minimiza x²; não é o ponto de máximo.",
         "E": "K²R² é o **valor** da velocidade máxima, não a posição x onde ela ocorre."},
        "V = constante − (algo ao quadrado). Quando esse \"algo\" vale zero, V é máxima.",
        [],
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Máximo de função quadrática: vértice em x = 0")],
        "**Objetivo:** encontrar o ponto de máximo de uma função quadrática.\n\n**O que facilita:** a forma R² − x² torna o máximo evidente.\n\n**O que dificulta:** confundir a posição do máximo com o valor máximo (E). Conferi por dois caminhos: pelo raciocínio x² ≥ 0 e pelo vértice da parábola V = −K²x² + K²R² (x_v = −b/2a = 0).\n\n**Dados do INEP:** H21 (resolver situação-problema cuja modelagem envolva conhecimentos algébricos); mediana (nota 787)." + SEM,
        "Mostre o perfil parabólico de velocidade num rio: no meio a água corre mais rápido que nas margens.",
        "Esse modelo (escoamento de Poiseuille) é usado na medicina para estudar o fluxo de sangue nos vasos.",
        [],
        fontes(174)),
    "175": mc(
        "Um tanque tem massa **33 kg cheio de gasolina** e **37 kg cheio de etanol**. A densidade da gasolina é **7/8** da do etanol.\n\nA pergunta: qual é a massa do tanque **vazio**?",
        "Seja T a massa do tanque vazio e E a massa do etanol que enche o tanque. A gasolina, no mesmo volume, tem massa (7/8)E.\n\n- T + E = 37\n- T + (7/8)E = 33\n\nSubtraindo: (1/8)E = 4 → **E = 32 kg** → T = 37 − 32 = **5 kg**. Resposta **D**.\n\n**Conferência:** gasolina = 7/8 × 32 = 28 kg; 5 + 28 = 33. ✓",
        {"A": "1,0 kg não corresponde a um erro que reproduzi.",
         "B": "3,5 kg = 4 × 7/8; não reproduzi um raciocínio natural que leve a esse valor.",
         "C": "4 kg é a **diferença** entre as massas cheias (37 − 33), que corresponde a 1/8 do etanol, não ao tanque (conta conferida).",
         "E": "9 kg não corresponde a um erro que reproduzi."},
        "Monte duas equações: tanque + etanol = 37; tanque + 7/8 do etanol = 33. Subtraia uma da outra.",
        [],
        [cl(MAT, "Conhecimentos algébricos/geométricos", "paralelismo e perpendicularidade, sistemas de equações", "Sistema linear com massas e densidades"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Densidade da gasolina como 7/8 da do etanol")],
        "**Objetivo:** montar e resolver um sistema de duas equações.\n\n**O que facilita:** a subtração elimina T direto.\n\n**O que dificulta:** traduzir \"densidade 7/8\" em \"massa 7/8 no mesmo volume\". C conferido; A, B e E sem origem reproduzida. Conferi a correta substituindo nas duas equações.\n\n**Dados do INEP:** H21; difícil (nota 815)." + SEM,
        "Peça que a turma resolva testando as alternativas: para cada T, veja se (37 − T) × 7/8 + T dá 33. Só T = 5 funciona.",
        "Gasolina e etanol têm densidades diferentes (cerca de 0,74 e 0,79 kg/L); por isso postos medem a densidade do etanol para detectar adulteração.",
        [],
        fontes(175)),
    "176": mc(
        "Um narrador conta: pôs a pizza no forno às 8 h, quando o cachorro saiu; 15 min depois o telefone tocou (4 min de conversa); 5 min **antes** do telefone, o vizinho tocou a campainha (3 min de conversa) e foi ao correio; voltou 30 min depois, o cachorro entrou e a conversa durou 2 min; a pizza foi tirada do forno **15 min antes da despedida**. Cinco quadrinhos (fora de ordem) mostram: 1 vizinho na porta com o cachorro entrando; 2 pessoa tirando a pizza do forno; 3 pessoa ao telefone; 4 duas pessoas à porta; 5 pessoa pondo a pizza no forno com o cachorro saindo.\n\nA pergunta: qual a ordem cronológica dos quadrinhos?",
        "Monte a linha do tempo:\n\n- **8h00** – pizza no forno, cachorro sai → quadrinho **5**;\n- **8h10** – vizinho na campainha (5 min antes do telefone) → **4**;\n- **8h15** – telefone → **3**;\n- vizinho sai às 8h13 e volta 30 min depois, **8h43**; despedida às **8h45**;\n- pizza retirada 15 min antes da despedida, **8h30** → **2**;\n- **8h43** – vizinho volta e o cachorro entra → **1**.\n\nOrdem: **5; 4; 3; 2; 1**. Resposta **E**.",
        {"A": "Começa pelo quadrinho 2 (tirar a pizza), que é a pizza saindo do forno, não entrando.",
         "B": "Também começa pela retirada da pizza.",
         "C": "Põe o telefone (3) antes da campainha (4), mas a campainha tocou 5 min **antes** do telefone.",
         "D": "Coloca a volta do vizinho (1) antes da retirada da pizza (2); a pizza saiu às 8h30 e o vizinho voltou às 8h43."},
        "Escreva o **horário** de cada acontecimento antes de ordenar. Atenção ao \"5 minutos antes\" e ao \"15 minutos antes\".",
        [],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Linha do tempo com somas e subtrações de minutos"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Medida de intervalos de tempo")],
        "**Objetivo:** organizar eventos numa linha do tempo.\n\n**O que facilita:** as contas são pequenas.\n\n**O que dificulta:** o texto não está em ordem cronológica (\"lembrei que, 5 minutos antes...\") e os quadrinhos 2 e 5 parecem iguais (pizza no forno), diferenciados pelo cachorro. Conferi por dois caminhos: com os horários e pela sequência lógica (a pizza entra antes de sair; o cachorro sai antes de entrar).\n\n**Dados do INEP:** H13; facílima (nota 563)." + SEM,
        "Peça que a turma desenhe uma reta numerada de 8h00 a 8h50 e marque cada evento. Depois calcule quanto tempo a pizza ficou no forno (30 min).",
        "Peritos e jornalistas reconstroem acontecimentos com linhas do tempo, cruzando horários de várias fontes.",
        [],
        fontes(176)),
    "177": mc(
        "Painéis solares geram **5 MWh por m²**. Cada painel mede **3 m × 6 m**. Para o selo verde, cada painel precisa gerar no mínimo **150 MWh**. A empresa vai mudar **só a largura**.\n\nA pergunta: de quantos metros, no mínimo, deve aumentar a largura?",
        "**1. Área necessária:** 150 ÷ 5 = **30 m²**.\n\n**2. Nova largura (comprimento fixo em 6 m):** 30 ÷ 6 = **5 m**.\n\n**3. Aumento:** 5 − 3 = **2 m**. Resposta **A**.\n\n(Hoje o painel tem 18 m² e gera 90 MWh.)",
        {"B": "4 m = 10 − 6: calculou o novo **comprimento** (30 ÷ 3 = 10) e subtraiu 6, alterando a medida errada (conta conferida).",
         "C": "5 m é a **nova largura**, não o aumento (conferido).",
         "D": "10 m = 30 ÷ 3 é o comprimento que seria necessário se a largura ficasse fixa (conferido).",
         "E": "12 m² = (150 − 90) ÷ 5 é a **área** que falta, não uma medida de largura (conferido)."},
        "Ache a **área** necessária, divida pelo comprimento (que não muda) e subtraia a largura atual.",
        [rec("xq177", "correta", "Xequemat")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Aumento da largura de um retângulo para atingir uma área"),
         cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Energia proporcional à área do painel")],
        "**Objetivo:** usar área de retângulo e proporcionalidade.\n\n**O que facilita:** números redondos.\n\n**O que dificulta:** a pergunta pede o **aumento**, e cada valor intermediário é uma alternativa (todos conferidos em Python).\n\n**Dados do INEP:** H14 (avaliar proposta de intervenção na realidade utilizando conhecimentos geométricos); mediana (nota 717).",
        "Peça que a turma calcule quantos painéis de 1 m² seriam necessários para abastecer a escola, usando a conta de luz e a geração típica da região.",
        "Os valores da questão são fictícios: um painel real gera, por ano, da ordem de alguns décimos de MWh por m², bem menos que 5 MWh. Vale discutir com a turma a ordem de grandeza.",
        recp("xq177"),
        fontes(177, XQ177)),
    "178": mc(
        "Um gráfico mostra o volume de dados baixados ao longo de **16 s**. A curva sobe de 0 a 3 s, fica **horizontal de 3 a 6 s**, sobe de 6 a 10 s, fica **horizontal de 10 a 12 s** e sobe de 12 a 16 s.\n\nA pergunta: por quanto tempo o download ficou **travado**?",
        "Download travado = **nenhum dado novo chegando** = volume **constante** = trecho **horizontal** do gráfico.\n\n- De 3 a 6 s: **3 s**.\n- De 10 a 12 s: **2 s**.\n\nTotal: **5 s**. Resposta **B**.",
        {"A": "9 s não corresponde a uma soma de trechos horizontais; os trechos em que a curva sobe somam 11 s.",
         "C": "3 s conta só o primeiro trecho horizontal.",
         "D": "2 s conta só o segundo trecho horizontal.",
         "E": "Zero ignora os trechos horizontais, em que o volume não aumenta."},
        "Procure os trechos **horizontais**: neles o tempo passa, mas o volume baixado não muda.",
        [],
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Trechos constantes de uma função em gráfico")],
        "**Objetivo:** interpretar trechos constantes de um gráfico.\n\n**O que facilita:** os tempos estão marcados no eixo.\n\n**O que dificulta:** contar os **dois** trechos (C e D contam só um). Conferi por dois caminhos: somando os trechos horizontais (3 + 2) e subtraindo do total os trechos de subida (16 − 3 − 4 − 4 = 5).\n\n**Dados do INEP:** H15; facílima (nota 508)." + SEM,
        "Mostre o medidor de download de um navegador e peça que a turma esboce o gráfico de um download que trava e volta.",
        "Medidores de velocidade de internet mostram gráficos parecidos; trechos planos indicam quedas de conexão.",
        [],
        fontes(178)),
    "179": mc(
        "Na loteria **Lotex**, cada aposta tem **50 números**. Se o apostador marca menos, o sistema completa o restante. O cartão mostrado tem alguns números marcados pelo jogador.\n\nA pergunta: qual a razão entre os números que o **sistema** vai marcar e o total de **50**?",
        "**1. Conte os marcados no cartão** (linha a linha): 4 + 1 + 3 + 1 + 4 + 1 + 3 + 1 + 2 + 2 = **22 números**.\n\n**2. O sistema completa:** 50 − 22 = **28**.\n\n**3. Razão:** 28/50 = **14/25**. Resposta **B**.",
        {"A": "11/25 = 22/50 é a fração marcada pelo **jogador**, não pelo sistema (conta conferida).",
         "C": "14/11 = 28/22 compara sistema com jogador, não com o total de 50 (conferido).",
         "D": "25/14 = 50/28 é a razão invertida (conferido).",
         "E": "25/11 = 50/22 é a razão total ÷ jogador (conferido)."},
        "Conte os marcados, ache quantos faltam para 50 e ponha **sobre 50**.",
        [],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Fração de números completados pelo sistema numa aposta"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Simplificação de fração")],
        "**Objetivo:** contar, formar uma razão e simplificar.\n\n**O que facilita:** a contagem é visual.\n\n**O que dificulta:** contar com cuidado e montar a razão na ordem pedida (sistema ÷ total). Todos os distratores conferidos em Python a partir de 22 e 28. Conferi a contagem duas vezes, por linhas e por colunas do cartão.\n\n**Dados do INEP:** H1 (reconhecer, no contexto social, diferentes significados e representações dos números); mediana (nota 706)." + SEM,
        "Projete o cartão e peça que dois grupos contem os números marcados por caminhos diferentes (linhas e colunas). Se der diferente, discutam onde erraram.",
        "Loterias com preenchimento automático (\"surpresinha\") usam o mesmo princípio de completar a aposta aleatoriamente.",
        [],
        fontes(179)),
    "180": mc(
        "Numa calculadora, a **tecla A** eleva ao quadrado e a **tecla B** extrai a raiz cúbica. Uma pessoa digitou **8**, apertou **três vezes a tecla A** e depois **uma vez a tecla B**.\n\nA pergunta: qual expressão representa o cálculo?",
        "**1. Três vezes ao quadrado:** 8 → 8² → (8²)² → ((8²)²)² = 8^(2×2×2) = **8⁸** (potência de potência: **multiplica** os expoentes).\n\n**2. Raiz cúbica:** ∛(8^(2×2×2)). Resposta **B**.\n\n(Valor: 8⁸ = 2²⁴, e a raiz cúbica dá 2⁸ = 256.)",
        {"A": "Raiz **quadrada** de 8^(3+3+3): troca as operações das teclas e soma os expoentes.",
         "C": "Raiz quadrada de uma **soma** de cubos: não representa elevar ao quadrado repetidamente.",
         "D": "∛(8² + 8² + 8²) soma os quadrados, como se cada tecla somasse um 8² novo.",
         "E": "∛(8² × 8² × 8²) = ∛(8⁶): **soma** os expoentes (2 + 2 + 2), mas elevar ao quadrado o resultado anterior **multiplica** os expoentes."},
        "Elevar ao quadrado **o que está no visor** três vezes: (a²)² = a⁴, (a⁴)² = a⁸.",
        [rec("ass180", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Potência de potência e raiz cúbica")],
        "**Objetivo:** aplicar propriedades de potências e raízes.\n\n**O que facilita:** as teclas são descritas no texto.\n\n**O que dificulta:** E (8² × 8² × 8²) parece certa para quem pensa em \"três vezes 8²\". Conferi em Python: ∛(8⁸) = 256 e ∛(8⁶) = 64, valores diferentes.\n\n**Dados do INEP:** H1; fácil (nota 689).",
        "Faça na calculadora do celular: 8, x², x², x², ∛. Depois mostre a diferença entre ((8²)²)² = 8⁸ e 8²·8²·8² = 8⁶.",
        "Calculadoras científicas de celular têm as mesmas teclas; usar a ordem certa das operações é essencial em cálculos de engenharia e finanças.",
        recp("ass180"),
        fontes(180)),
}

salvar(PROVA, F)

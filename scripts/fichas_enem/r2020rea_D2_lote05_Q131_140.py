#!/usr/bin/env python3
"""ENEM 2020, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 131 a 140."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_reaplicacao_D2_CD7"
BIO, QUI, MAT = "Biologia", "Química", "Matemática"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão
ASS = {
    131: "https://plataformaassaad.com.br/questao-131-caderno-azul-do-enem-2020-ppl-dia-2/",
    132: "https://plataformaassaad.com.br/?p=22257",
    133: "https://plataformaassaad.com.br/?p=22256",
    134: "https://plataformaassaad.com.br/?p=22255",
    135: "https://plataformaassaad.com.br/?p=22254",
    136: "https://plataformaassaad.com.br/?p=22253",
    137: "https://plataformaassaad.com.br/?p=22251",
    138: "https://plataformaassaad.com.br/questao-138-caderno-azul-do-enem-2020-ppl-dia-2/",
    139: "https://plataformaassaad.com.br/?p=22249",
    140: "https://plataformaassaad.com.br/?p=22267",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2020 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

AG = {
    132: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-1/15-enem-ppl-2020-uma-atividade-que-vem-crescendo-e-tem-se-tornado-uma-fonte-de-renda-para-muitas.php",
    133: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-1/16-enem-ppl-2020-o-descarte-inadequado-do-lixo-e-um-problema-que-necessita-ser-solucionado.php",
}
for n, u in AG.items():
    novo(f"ag{n}", f"ENEM PPL 2020, questão {n} (caderno azul): resolução (Projeto Agatha)", u, "comentario")
novo("fmp_propranolol", "Questão resolvida: conceitos ácido-base com propranolol (Blog do Vestibular)", "https://www.blogdovestibular.com/questoes/questao-resolvida-conceitos-acido-base-fmp.html", "comentario")
novo("folhav_latas", "Brasil fecha 2020 entre os maiores recicladores de latas de alumínio (Folha Vitória)", "https://www.folhavitoria.com.br/geral/brasil-fecha-2020-entre-os-maiores-recicladores-de-latas-de-aluminio/", "artigo")
novo("usp_dam", "Drenagem ácida de mina (USP, PMI-3328, tema 3C)", "https://edisciplinas.usp.br/pluginfile.php/8067373/mod_resource/content/1/PMI-3328%20Tema%203C%20Drenagem%20%C3%81cida.pdf", "apostila")
novo("ag_combfosseis", "Combustíveis fósseis: questões do ENEM (Projeto Agatha)", "https://www.projetoagathaedu.com.br/questoes-enem/quimica-3/ambiental/combustiveis-fosseis.php", "apostila")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG) if n in d) + extra


F = {
    "131": mc(
        "O **propranolol** (remédio para o coração) é pouco solúvel em água. Tratado com um **ácido de Brönsted-Lowry** (doador de H⁺), o grupo **mais básico** da molécula recebe o próton e forma um derivado solúvel. A estrutura tem: dois anéis aromáticos (naftaleno), um oxigênio de **éter**, uma **hidroxila** alcoólica, um grupo **NH** (amina secundária) e duas metilas terminais.\n\nA pergunta: com que grupo o ácido reage?",
        "Base de Brönsted-Lowry = quem **recebe H⁺**. O átomo mais disposto a aceitar o próton é o **nitrogênio da amina**: ele tem um par de elétrons livre e é menos eletronegativo que o oxigênio, então \"segura\" o par com menos força e o oferece ao H⁺.\n\nR₂NH + H⁺ → R₂NH₂⁺: forma-se um **sal de amônio**, com carga, que se dissolve bem em água. Resposta **D**.",
        {"A": "A hidroxila alcoólica é uma base muito mais fraca que a amina; o oxigênio, mais eletronegativo, segura melhor seus elétrons.",
         "B": "Os anéis aromáticos não têm caráter básico relevante; seus elétrons estão deslocalizados no anel.",
         "C": "Metilas não têm par de elétrons livre; não aceitam próton.",
         "E": "O oxigênio do éter tem pares livres, mas é base bem mais fraca que o nitrogênio da amina."},
        "Entre O e N com pares de elétrons livres, qual é a **base** mais forte? Pense nas aminas como \"amônia orgânica\".",
        [rec("ass131", "correta", "Plataforma Assaad"), rec("fmp_propranolol", "analise", "Blog do Vestibular")],
        [cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos nitrogenados", "Basicidade de aminas: protonação do propranolol"),
         cl(QUI, "Água", "Conceitos de ácidos e base", "Teoria de Brönsted-Lowry"),
         cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Reconhecimento de amina, álcool e éter numa molécula de fármaco")],
        "**Objetivo:** identificar o grupo mais básico de uma molécula orgânica.\n\n**O que facilita:** a amina é a base orgânica \"clássica\".\n\n**O que dificulta:** reconhecer as funções na estrutura e comparar basicidades de N e O.\n\n**Dados do INEP:** H8 (identificar etapas em processos de obtenção, transformação, utilização ou reciclagem de recursos naturais, energéticos ou matérias-primas); difícil (nota 708).",
        "Mostre a bula de um medicamento com \"cloridrato de...\" (como cloridrato de propranolol) e explique que é a amina protonada, forma escolhida por ser mais solúvel.",
        "Muitos fármacos com amina são vendidos como cloridratos justamente para aumentar a solubilidade em água e a absorção.",
        recp("ass131", "fmp_propranolol"),
        fontes(131, "https://www.blogdovestibular.com/questoes/questao-resolvida-conceitos-acido-base-fmp.html")),
    "132": mc(
        "No Brasil, **mais de 95%** das embalagens de alumínio são recicladas para virar embalagens novas, e catar latas virou fonte de renda.\n\nA pergunta: por que as **fábricas** se interessam por esse material reciclável?",
        "Produzir alumínio a partir da **bauxita** exige extração do minério e muita **energia elétrica** (eletrólise). Refundir latas usadas gasta uma fração dessa energia e dispensa parte do minério. Para a fábrica, isso significa **reduzir o custo com matéria-prima**. Resposta **E**.",
        {"A": "A reciclagem gera renda para catadores, mas não \"resolve\" o desemprego; e esse não é o interesse da fábrica.",
         "B": "Reciclar exige coleta, separação e refusão; a vantagem é econômica, não de facilidade ou rapidez.",
         "C": "O alumínio reciclado tem qualidade equivalente à do primário, não melhor.",
         "D": "Exagero: a reciclagem reduz, mas não elimina, a compra de matéria-prima (há perdas e crescimento da demanda)."},
        "Pense no lado da **empresa**: o que ela ganha usando lata velha em vez de minério?",
        [rec("ass132", "correta", "Plataforma Assaad"), rec("ag132", "D", "Projeto Agatha"), rec("folhav_latas", "dica", "Folha Vitória")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Mineração e Metalurgia", "Reciclagem de alumínio e redução de custo de matéria-prima"),
         cl(BIO, "Ecologia e ciências ambientais", "Exploração e uso de recursos naturais", "Reciclagem de embalagens de alumínio")],
        "**Objetivo:** reconhecer a motivação econômica da reciclagem do alumínio.\n\n**O que facilita:** o comando pergunta pelo interesse da fábrica.\n\n**O que dificulta:** D é uma versão exagerada da resposta certa; atenção às palavras absolutas (\"não será mais necessária\").\n\n**Dados do INEP:** H26 (avaliar implicações sociais, ambientais e/ou econômicas na produção ou no consumo de recursos energéticos ou minerais); facílima (nota 450).",
        "Discuta com a turma as palavras absolutas nas alternativas (\"resolve\", \"não será mais\"), que costumam indicar exageros.",
        "O Brasil está entre os países que mais reciclam latas de alumínio, com índices próximos de 100% em vários anos.",
        recp("ass132", "ag132", "folhav_latas"),
        fontes(132)),
    "133": mc(
        "Segundo o texto, só 25% dos municípios descartam o lixo corretamente, e o marco do saneamento (PL 4.162/2019) deu prazo até agosto de 2024 para transformar os **lixões** em **aterros sanitários**.\n\nA pergunta: por que essa medida é necessária?",
        "No **lixão**, o lixo fica a céu aberto sobre o solo: o **chorume** (líquido escuro da decomposição) infiltra e contamina o solo e a água subterrânea, e há gases, mau cheiro, vetores de doenças. No **aterro sanitário**, o solo é **impermeabilizado** com mantas, o chorume é **coletado e tratado**, os gases são drenados e o lixo é coberto. A poluição diminui muito. Resposta **A**.",
        {"B": "O aterro sanitário não reaproveita a matéria orgânica; isso é papel da **compostagem**.",
         "C": "É o contrário: o lixão é mais barato (por isso existe); o aterro custa mais, mas polui muito menos.",
         "D": "Nos lixões há catação de recicláveis (inclusive em condições insalubres); a separação é possível, mas não é a razão da medida.",
         "E": "Áreas de lixão desativado ficam contaminadas e precisam de recuperação; não podem ser usadas logo para plantar."},
        "Compare lixão e aterro: o que acontece com o **chorume** em cada um?",
        [rec("ass133", "correta", "Plataforma Assaad"), rec("ag133", "analise", "Projeto Agatha"), rec("marco_saneamento", "dica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Noções de saneamento básico", "Lixão × aterro sanitário: impermeabilização e tratamento do chorume"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Contaminação do solo e da água pelo chorume")],
        "**Objetivo:** diferenciar lixão de aterro sanitário.\n\n**O que facilita:** a palavra \"chorume\" na alternativa certa.\n\n**O que dificulta:** B confunde aterro com compostagem.\n\n**Dados do INEP:** H4 (avaliar propostas de intervenção no ambiente); fácil (nota 574).",
        "Monte um esquema em corte de um aterro sanitário (manta, drenos de chorume e gás, camadas de lixo e terra) ao lado de um lixão.",
        "O prazo para o fim dos lixões já foi adiado várias vezes desde a Política Nacional de Resíduos Sólidos (2010); muitos municípios ainda não cumpriram.",
        recp("ass133", "ag133", "marco_saneamento"),
        fontes(133)),
    "134": mc(
        "A oxidação da **pirita** (FeS₂) em minas produz **drenagem ácida**, rica em **ácido sulfúrico**:\n4 FeS₂ + 15 O₂ + 2 H₂O → 2 Fe₂(SO₄)₃ + 2 H₂SO₄\nUma intervenção é reagir o ácido com uma **substância básica, pouco solúvel em água**, **sem gerar subprodutos danosos**.\n\nA pergunta: qual equação representa esse processo?",
        "Procure uma **neutralização** do H₂SO₄ com uma substância **básica**, sólida e pouco solúvel, que forme só sal e água:\n\n**CaO + H₂SO₄ → CaSO₄ + H₂O**\n\nO óxido de cálcio (cal virgem) é um **óxido básico**; neutraliza o ácido formando sulfato de cálcio (gesso) e água, sem liberar gás. Resposta **B**.",
        {"A": "Não neutraliza o ácido: é a reação do cálcio **metálico** com água, que libera gás hidrogênio (inflamável). E o cálcio metálico não é uma substância básica.",
         "C": "O calcário também neutraliza o ácido, mas libera **CO₂**, gás de efeito estufa: um subproduto que o enunciado quer evitar. Atrai quem conhece a calagem.",
         "D": "O CaSO₄ é um sal neutro; dissolvê-lo no ácido não neutraliza nada.",
         "E": "Não envolve o ácido da drenagem e libera CO₂; além disso, o bicarbonato de cálcio não existe como sólido estável."},
        "Três exigências: reagir **com o H₂SO₄**, ser **base** pouco solúvel e **não gerar** gás ou poluente.",
        [rec("ass134", "correta", "Plataforma Assaad"), rec("usp_dam", "enunciado", "USP")],
        [cl(QUI, "Água", "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Neutralização da drenagem ácida com óxido de cálcio"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Mineração e Metalurgia", "Drenagem ácida de minas causada pela pirita")],
        "**Objetivo:** escolher a reação de neutralização que cumpre critérios ambientais.\n\n**O que facilita:** reconhecer CaO como óxido básico.\n\n**O que dificulta:** C também é uma neutralização real (calcário), mas libera CO₂; é preciso aplicar o critério \"sem subprodutos danosos\". Segundo a Plataforma Assaad, esse é o ponto que separa B de C.\n\n**Dados do INEP:** H27 (avaliar propostas de intervenção no meio ambiente aplicando conhecimentos químicos); mediana (nota 638).",
        "Liste com a turma as reações das alternativas e classifique cada uma: neutraliza o ácido? Gera gás? Qual?",
        "A drenagem ácida de minas é um dos principais passivos ambientais da mineração de carvão e de metais; o tratamento com cal é comum em minas brasileiras.",
        recp("ass134", "usp_dam"),
        fontes(134)),
    "135": mc(
        "Na queima do carvão considera-se só a **combustão completa do carbono** (C = 12 g/mol; O = 16 g/mol). O carvão **antracito** tem, em média, **90% de carbono**.\n\nA pergunta: queimando **100 g** de antracito, que massa de gás (o que provoca efeito estufa) é liberada?",
        "**1. Carbono em 100 g de carvão:** 90% de 100 g = **90 g de C**.\n\n**2. Combustão completa:** C + O₂ → CO₂. 12 g de C dão 44 g de CO₂ (12 + 2×16).\n\n**3. Proporção:** 90 × 44 ÷ 12 = **330 g de CO₂**. Resposta **D**.",
        {"A": "90 g é a massa de **carbono**, não do gás formado (conta conferida).",
         "B": "210 g = 90 × 28 ÷ 12: é a massa de **CO** (combustão incompleta) a partir de 90 g de carbono (conferido). O texto fala em combustão completa.",
         "C": "233,3 g = 100 × 28 ÷ 12: CO de **100 g** de carbono, errando duas vezes (combustão incompleta e esquecendo os 90%) (conferido).",
         "E": "366,7 g = 100 × 44 ÷ 12: CO₂ de **100 g** de carbono, esquecendo que o carvão só tem 90% de C (conferido)."},
        "Ache primeiro a massa de **carbono** (90%), depois use a proporção **12 g de C → 44 g de CO₂**.",
        [rec("ass135", "correta", "Plataforma Assaad"), rec("ag_combfosseis", "dica", "Projeto Agatha")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Massa de CO₂ na combustão de carvão com 90% de carbono"),
         cl(QUI, "Energias Químicas no Cotidiano", "Impactos ambientais de combustíveis fosseis", "Carvão antracito e emissão de CO₂")],
        "**Objetivo:** estequiometria com pureza (teor de carbono).\n\n**O que facilita:** conta direta.\n\n**O que dificulta:** usar o teor de 90% e a combustão **completa** (CO₂, não CO). Conferi em Python a origem de todos os distratores: 90 (só carbono), 210 e 233,3 (CO), 366,7 (sem os 90%).\n\n**Dados do INEP:** H26 (avaliar implicações sociais, ambientais e/ou econômicas na produção ou no consumo de recursos energéticos ou minerais); mediana (nota 652).",
        "Peça que a turma calcule quanto CO₂ uma termelétrica a carvão emite por tonelada queimada e compare com a massa do próprio carvão (o gás pesa mais que o carvão!).",
        "O carvão é a fonte de energia que mais emite CO₂ por unidade de energia; vários países têm metas para desativar termelétricas a carvão.",
        recp("ass135", "ag_combfosseis"),
        fontes(135)),
    "136": mc(
        "A equipe A fez, de 2007 a 2012: 64, 59, 61, 45, 61 e 58 gols. A equipe B tem **52 gols** em 2013 e ainda tem jogos. O técnico quer que o total de B **ultrapasse a média** de A nesse período.\n\nA pergunta: quantos gols, **no mínimo**, B ainda precisa marcar?",
        "**1. Média de A:** (64 + 59 + 61 + 45 + 61 + 58) ÷ 6 = 348 ÷ 6 = **58 gols**.\n\n**2. Ultrapassar 58:** B precisa de pelo menos **59** gols (gols são inteiros).\n\n**3. Faltam:** 59 − 52 = **7 gols**. Resposta **C**.",
        {"A": "Não reproduzi a origem de 2 gols: B ficaria com 54, bem abaixo da média de 58.",
         "B": "6 gols deixam B com 58, **igual** à média; o enunciado pede **ultrapassar** (conferido).",
         "D": "9 gols levam B a 61, a **moda** dos gols de A (61 aparece duas vezes), não à média (conferido).",
         "E": "10 gols levam B a 62, que ultrapassa a moda (61); não é o mínimo para ultrapassar a média (conferido)."},
        "Calcule a média de A e lembre: **ultrapassar** é ficar acima, não igual.",
        [rec("ass136", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média aritmética de gols e valor mínimo para superá-la"),
         cl(MAT, "Conhecimentos numéricos", "desigualdades", "Desigualdade estrita com números inteiros")],
        "**Objetivo:** calcular média e resolver uma desigualdade estrita em inteiros.\n\n**O que facilita:** a média dá exata (58).\n\n**O que dificulta:** a palavra \"ultrapasse\" (6 × 7). Conferi em Python: média 58, mediana 60, moda 61; as alternativas 6, 9 e 10 correspondem a igualar a média, igualar a moda e superar a moda; 2 não tem origem que eu tenha achado.\n\n**Dados do INEP:** H27 (calcular medidas de tendência central ou de dispersão de um conjunto de dados); mediana (nota 748).",
        "Peça que a turma calcule média, mediana e moda da tabela e responda: quantos gols faltam para superar cada uma delas?",
        "Tabelas de campeonato e estatísticas de times usam médias o tempo todo, por exemplo na média de gols por jogo.",
        recp("ass136"),
        fontes(136)),
    "137": mc(
        "O provedor **A** cobra **R$ 50,00** de taxa + **R$ 0,10 por clique**. O provedor **B** cobra **R$ 20,00** de taxa + um valor por clique. Para um anúncio com **100 cliques**, B quer receber **pelo menos** o mesmo que A.\n\nA pergunta: qual o valor mínimo por clique que B deve cobrar?",
        "**1. Quanto A recebe:** 50 + 0,10 × 100 = **R$ 60,00**.\n\n**2. B precisa de:** 20 + 100·x ≥ 60 → 100·x ≥ 40 → x ≥ **0,40**.\n\n\"Pelo menos o mesmo\" inclui a igualdade, então o mínimo é **R$ 0,40**. Resposta **D**.",
        {"A": "R$ 0,11 pode vir de \"cobrar um centavo a mais que A\" (0,10 + 0,01), ignorando as taxas. Com 0,11, B receberia 20 + 11 = R$ 31,00, menos que 60.",
         "B": "Não reproduzi a origem de R$ 0,14; com esse valor B receberia 20 + 14 = R$ 34,00, bem abaixo de R$ 60,00.",
         "C": "R$ 0,30 = (50 − 20) ÷ 100: compensa só a diferença das taxas e esquece os R$ 10,00 de cliques de A (conferido). B receberia R$ 50,00.",
         "E": "R$ 0,41 seria o mínimo para receber **mais** que A; mas \"pelo menos o mesmo\" permite a igualdade, e 0,40 já basta."},
        "Calcule o total de A com 100 cliques e monte a inequação **20 + 100x ≥ total de A**.",
        [rec("ass137", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos algébricos", "equações e inequações", "Inequação do 1º grau comparando duas propostas de preço"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Função afim: taxa fixa + valor por unidade")],
        "**Objetivo:** modelar duas funções afins e resolver uma inequação.\n\n**O que facilita:** números pequenos.\n\n**O que dificulta:** interpretar \"pelo menos o mesmo\" (≥, não >), que separa D de E. Conferi em Python: 0,30 vem da diferença de taxas; 0,11 e 0,14 não alcançam R$ 60,00.\n\n**Dados do INEP:** H18 (avaliar propostas de intervenção na realidade envolvendo variação de grandezas); fácil (nota 641).",
        "Faça o gráfico das duas funções (custo × cliques) e mostre o ponto de encontro em 100 cliques quando x = 0,40.",
        "Plataformas de anúncios on-line cobram por clique (CPC); empresas comparam propostas exatamente assim.",
        recp("ass137"),
        fontes(137)),
    "138": mc(
        "O gráfico mostra o índice de chuva (mm) de uma cidade no 1º semestre: jan. 70, fev. 50, mar. 30, abr. 70, maio 90, jun. 10. A previsão: **julho = junho + o maior acréscimo** entre dois meses consecutivos do semestre.\n\nA pergunta: qual o índice previsto para julho?",
        "**1. Variações mês a mês:** jan→fev −20; fev→mar −20; mar→abr **+40**; abr→maio +20; maio→jun −80.\n\n**2. Maior acréscimo** (variação positiva): **+40 mm** (março → abril).\n\n**3. Julho:** 10 + 40 = **50 mm**. Resposta **B**.",
        {"A": "30 = 10 + 20: usa o acréscimo de abril para maio (+20), que não é o maior (conferido).",
         "C": "70 = 10 + 60: soma a subida de março a maio (30 → 90), que envolve três meses, não dois consecutivos (conferido).",
         "D": "80 é a maior variação **em valor absoluto** (a queda de maio para junho), sem somar a junho; e ela é um decréscimo, não acréscimo.",
         "E": "90 = 10 + 80: usa a maior variação em módulo, que é uma **queda** (90 → 10), não um acréscimo (conferido)."},
        "Liste as diferenças entre meses vizinhos e pegue a **maior positiva**.",
        [rec("ass138", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Variação entre meses consecutivos num gráfico de colunas"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Variações positivas e negativas")],
        "**Objetivo:** calcular variações num gráfico de colunas e aplicar uma regra de previsão.\n\n**O que facilita:** linhas tracejadas marcam os valores.\n\n**O que dificulta:** distinguir acréscimo (positivo) de variação em módulo (E) e usar só meses consecutivos (C).\n\n**Dados do INEP:** H20 (interpretar gráfico cartesiano que represente relações entre grandezas); fácil (nota 692).",
        "Peça que a turma desenhe setas entre as colunas com as variações (+ ou −) e marque a maior subida.",
        "Previsões climáticas reais usam modelos físicos e séries longas de dados, não só a variação de um semestre; vale discutir os limites dessa \"previsão\".",
        recp("ass138"),
        fontes(138)),
    "139": mc(
        "Cada uma das **5 pessoas** de uma família toma **2 banhos por dia**, de **15 minutos**. Cada **hora** de banho gasta cerca de **540 L** de água. Mês de **30 dias**.\n\nA pergunta: quantos litros a família gasta em banhos num mês?",
        "**1. Tempo de banho por dia:** 5 × 2 × 15 min = 150 min = **2,5 h**.\n\n**2. Por mês:** 2,5 h × 30 = **75 h**.\n\n**3. Água:** 75 × 540 = **40 500 L**. Resposta **E**.",
        {"A": "1 350 L é o consumo de **um dia** (2,5 × 540), sem multiplicar por 30 (conferido).",
         "B": "2 700 L = 2 × 1 350: dois dias de consumo, ou um dia contando os banhos em dobro; não corresponde ao mês.",
         "C": "20 250 L é metade do correto: considera **um** banho por dia por pessoa (conferido).",
         "D": "Não reproduzi a origem de 20 520 L (que é 540 × 38); parece uma troca de algarismos de 20 250, e de todo modo é cerca de metade do consumo real."},
        "Some todo o tempo de banho do mês **em horas** e multiplique por 540.",
        [rec("ass139", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Consumo de água proporcional ao tempo de banho"),
         cl(MAT, "Conhecimentos geométricos", "grandezas, unidades de medida e escalas", "Conversão de minutos para horas")],
        "**Objetivo:** encadear multiplicações e conversão de unidade de tempo.\n\n**O que facilita:** números redondos.\n\n**O que dificulta:** não esquecer nenhum fator (pessoas, banhos, dias). Conferi em Python: 40 500 L; A e C reproduzidas; D (20 520) sem origem achada.\n\n**Dados do INEP:** H16 (resolver situação-problema que envolva a variação de grandezas, direta ou inversamente proporcionais); facílima (nota 585).",
        "Peça que cada aluno estime o próprio gasto mensal de água no banho e compare com o de uma família.",
        "Em crises hídricas, como a de São Paulo em 2014–2015, campanhas pediam banhos de até 5 minutos.",
        recp("ass139"),
        fontes(139)),
    "140": mc(
        "Os maias usavam **base 20**: símbolos de 0 a 19 feitos com **pontos (valem 1)** e **traços (valem 5)**. Números de 20 a 359 eram escritos numa coluna com **duas figuras**: a de **cima** conta **grupos de 20** e a de **baixo**, as **unidades**. Ex.: 44 = 2 × 20 + 4.\n\nA pergunta: como se escreve **359**?",
        "**1. Divida por 20:** 359 = **17 × 20 + 19**.\n\n**2. Figura de cima (17):** 3 traços (15) + 2 pontos = 17.\n\n**3. Figura de baixo (19):** 3 traços (15) + 4 pontos = 19.\n\nA alternativa **A** mostra exatamente isso: em cima 2 pontos sobre 3 traços; embaixo 4 pontos sobre 3 traços. Resposta **A**.",
        {"B": "Escreve os algarismos **decimais** 3, 5 e 9 (3 pontos, um traço e 4 pontos sobre um traço), como se o sistema maia fosse de base 10.",
         "C": "Em cima, 1 ponto sobre 3 traços = 16; embaixo, 4 pontos sobre 1 traço = 9. Vale 16 × 20 + 9 = 329, não 359 (conta conferida).",
         "D": "Usa mais de duas figuras (3 pontos; 2 pontos; e 19), fugindo da regra de duas figuras; não representa 17 × 20 + 19.",
         "E": "Separa o 17 em pedaços (3 traços = 15 numa figura e os 2 pontos junto da figura das unidades), o que muda a leitura e não segue a regra de duas figuras."},
        "Divida 359 por 20: o **quociente** vai em cima e o **resto** embaixo. Depois monte cada um com traços (5) e pontos (1).",
        [rec("ass140", "correta", "Plataforma Assaad")],
        [cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Sistema de numeração maia (base 20)"),
         cl(MAT, "Conhecimentos numéricos", "divisibilidade", "Divisão com resto: 359 = 17 × 20 + 19")],
        "**Objetivo:** representar um número num sistema posicional de base 20.\n\n**O que facilita:** os exemplos resolvidos no enunciado.\n\n**O que dificulta:** fazer a divisão por 20 e compor cada algarismo maia com traços e pontos; B atrai quem escreve os algarismos decimais.\n\n**Dados do INEP:** H1 (reconhecer, no contexto social, diferentes significados e representações dos números e operações); fácil (nota 690).",
        "Peça que a turma escreva a idade, o ano de nascimento (até 359) ou o número da chamada em maia; depois compare com a base 2 e a base 10.",
        "Sistemas de base 20 deixaram marcas até hoje, como no francês (quatre-vingts = 4 × 20 = 80).",
        recp("ass140"),
        fontes(140)),
}

salvar(PROVA, F)

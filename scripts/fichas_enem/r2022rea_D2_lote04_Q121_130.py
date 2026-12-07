#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 121 a 130."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
ASS = "https://plataformaassaad.com.br/?p={p}"
AGQ = "https://projetoagathaedu.com.br/questoes-enem/resolucao-quimica/por-ano/2022-2.php"
AGF = "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/por-ano/2022-2.php"
AG129 = "https://projetoagathaedu.com.br/resolucao-biologia/glicidios/15-enem-ppl-2022-os-fabricantes-de-bebidas-so-podem-chamar-de-suco-de-frutas-os-produtos-que-tiverem-cerca-de-50-de-polpa-a.php"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão (questão -> id do post)
PID = {121: 20077, 122: 20079, 123: 20080, 124: 20083, 125: 20085, 126: 20086, 127: 20087, 128: 20089, 129: 20090, 130: 20088}
for n, p in PID.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2022 PPL, dia 2: resolução comentada (Plataforma Assaad)", ASS.format(p=p), "comentario")
novo("agq22", "Química no ENEM PPL 2022: questões resolvidas (Projeto Agatha Edu)", AGQ, "comentario")
novo("agf22", "Física no ENEM PPL 2022: questões resolvidas (Projeto Agatha Edu)", AGF, "comentario")
novo("ag129", "ENEM PPL 2022: suco e néctar de frutas, resolução (Projeto Agatha Edu)", AG129, "comentario")
novo("ag_newton", "Leis de Newton: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/mecanica/leis-de-newton.php", "comentario")
novo("ag_fq2", "Físico-química II: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-quimica/simulado/fisico-quimica-2.php", "comentario")
novo("ag_digest", "Sistema digestório e nutrição: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/fisiologia/sistema-digestorio-nutricao.php", "comentario")
novo("desc14_66", "Questão do ENEM 2014 sobre aquecimento da água e oxigênio dissolvido (Descomplica)", "https://descomplica.com.br/gabarito-enem/questoes/2014/primeiro-dia/a-elevacao-da-temperatura-das-aguas-de-rios-lagos-e-mares-diminui-a-solubilidade-do-oxigenio/", "comentario")
# leitura de apoio
novo("celiaca_ufrgs", "O que é doença celíaca (UFRGS, projeto Laranja na Colher)", "https://www.ufrgs.br/laranjanacolher/2025/09/25/o-que-e-doenca-celiaca/", "artigo")
novo("suco_cultivar", "Suco, néctar, refresco e refrigerante têm porcentagens diferentes de fruta (Revista Cultivar)", "https://www.revistacultivar.com.br/noticias/suco-nectar-refresco-e-refrigerante-tem-porcentagens-diferentes-de-fruta", "artigo")
novo("atrito_qb", "Força de atrito (Quero Bolsa)", "https://querobolsa.com.br/enem/fisica/forca-de-atrito", "artigo")


def fontes(n, *extra):
    return (ASS.format(p=PID[n]),) + extra


F = {
    "121": mc(
        "Numa usina nuclear, a **fissão** do urânio libera muito calor. Para resfriar o reator, a usina capta **água de rios ou do mar**, que circula num sistema e depois **volta ao ambiente**.\n\nA pergunta: se esse sistema não funcionar direito, que impacto negativo acontece?",
        "A água de resfriamento sai da usina **mais quente** do que entrou. Se ela voltar ao ambiente sem ser resfriada o suficiente, **aquece rios, lagos ou o mar** (poluição térmica). Água mais quente **dissolve menos oxigênio** e acelera o metabolismo dos organismos, o que pode matar peixes e alterar todo o ecossistema. Resposta **C**.",
        {"A": "A água de resfriamento não participa da reação nuclear e não gera gases tóxicos; o que sai das torres é vapor d'água.",
         "B": "A água é devolvida ao ambiente, então a reserva hídrica não diminui de forma relevante; o problema é a temperatura dela.",
         "D": "Aumento de nutrientes (eutrofização) vem de esgoto e fertilizantes, não da água de resfriamento.",
         "E": "A água de resfriamento circula num sistema fechado e não traz microrganismos novos; o efeito é térmico."},
        "Usina térmica ou nuclear + água de resfriamento → pense em **poluição térmica**: água quente, menos oxigênio dissolvido.",
        [rec("ass121", "correta", "Plataforma Assaad"), rec("desc14_66", "analise", "Descomplica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Poluição térmica da água de resfriamento de usinas"),
         cl(QUI, "Energias Químicas no Cotidiano", "Vantagens e desvantagens do uso de energia nuclear", "Impacto ambiental do sistema de arrefecimento de usinas nucleares")],
        "**Objetivo:** identificar o impacto ambiental do resfriamento de usinas.\n\n**O que facilita:** o texto descreve o calor e a devolução da água.\n\n**O que dificulta:** a associação \"nuclear = contaminação\" leva a A e E.\n\n**Dados do INEP:** H23 (avaliar possibilidades de geração, uso ou transformação de energia em ambientes específicos, considerando implicações éticas, ambientais, sociais e/ou econômicas); dificuldade mediana.",
        "Aqueça um pouco de água com gás (ou refrigerante) e compare com uma garrafa gelada: o gás escapa muito mais da quente. Use para explicar por que a água aquecida perde oxigênio dissolvido.",
        "As usinas de Angra dos Reis usam água do mar para resfriamento, e o monitoramento da temperatura da água devolvida à baía faz parte do licenciamento ambiental.",
        recp("desc14_66"),
        fontes(121)),
    "122": mc(
        "Uma rampa para cadeiras de rodas deve garantir que os pneus **não deslizem** com força motora de até **200 N**. A força normal é **800 N**. A tabela dá o coeficiente de atrito estático e o custo de cada revestimento: cimento 0,20 ($); mármore 0,30 ($$$$$); madeira 0,35 ($$); carpete 0,45 ($$$$); lona 0,55 ($$$).\n\nA pergunta: qual é o revestimento **mais barato** que não deixa escorregar?",
        "**1. Atrito necessário:** o atrito estático máximo é Fat = μ·N. Para não deslizar, Fat ≥ 200 N:\n\nμ ≥ 200 ÷ 800 = **0,25**.\n\n**2. Materiais que servem:** mármore (0,30), madeira (0,35), carpete (0,45) e lona (0,55). O cimento (0,20) não serve.\n\n**3. Mais barato entre os que servem:** madeira ($$). Resposta **C**.",
        {"A": "O cimento é o mais barato, mas μ = 0,20 dá atrito máximo de 160 N, menor que os 200 N: os pneus escorregariam.",
         "B": "O mármore até serve (0,30 ≥ 0,25), mas é o mais caro da tabela.",
         "D": "O carpete serve, mas custa $$$$, mais que a madeira.",
         "E": "A lona tem o maior atrito, mas custa $$$; quem escolhe só pelo atrito esquece o critério de custo."},
        "Duas condições: primeiro **filtre** quem atende à segurança (μ ≥ 0,25), depois **escolha** o mais barato entre eles.",
        [rec("atrito_qb", "correta"), rec("ass122", "analise", "Plataforma Assaad"), rec("ag_newton", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força de atrito, força peso, força normal de contato e tração", "Coeficiente de atrito estático mínimo: μ ≥ F/N")],
        "**Objetivo:** usar a força de atrito estático máximo como critério de escolha de material.\n\n**O que facilita:** a conta é uma divisão.\n\n**O que dificulta:** combinar dois critérios (segurança e custo); quem pega o maior atrito marca E, quem pega o menor custo marca A.\n\n**Dados do INEP:** H7 (selecionar testes de controle, parâmetros ou critérios para a comparação de materiais e produtos); difícil.",
        "Puxe um tênis com um dinamômetro (ou elástico) sobre superfícies diferentes da escola e compare a força para começar a deslizar. Ligue com acessibilidade: normas técnicas exigem pisos antiderrapantes em rampas.",
        "A norma brasileira de acessibilidade (ABNT NBR 9050) trata de inclinação e de pisos antiderrapantes em rampas, justamente para evitar escorregamentos.",
        recp("atrito_qb", "ag_newton"),
        fontes(122)),
    "123": mc(
        "O airbag infla com o gás N₂ da reação **2 NaN₃ → 2 Na + 3 N₂**. O dispositivo tem cerca de **100 g de NaN₃** (65 g/mol). Dados: PV = nRT, P = 1 atm, T = 25 °C, R = 0,0821 atm·L/(K·mol).\n\nA pergunta: qual volume de gás é produzido, em litros?",
        "**1. Mols de NaN₃:** 100 ÷ 65 ≈ **1,54 mol**.\n\n**2. Mols de N₂:** pela equação, 2 mol de NaN₃ dão 3 mol de N₂ → 1,54 × 3/2 ≈ **2,31 mol**.\n\n**3. Temperatura em kelvin:** 25 + 273 = **298 K**.\n\n**4. Volume:** V = nRT/P = 2,31 × 0,0821 × 298 ÷ 1 ≈ **56,5 L**. Resposta **D**.",
        {"A": "4,7 L é o resultado com os mols certos de N₂, mas usando **25** (em °C) no lugar de 298 K.",
         "B": "9,4 L é o dobro de 4,7 e fica perto de usar 3 mol de N₂ por mol de NaN₃ (esquecendo o 2 da equação) junto com T = 25: essa conta dá 9,47 L.",
         "C": "18,8 L sai de achar que 2 mol de NaN₃ dão só 1 mol de N₂ (0,77 mol de N₂): é um terço do valor correto.",
         "E": "113 L sai de usar 3 mol de N₂ por mol de NaN₃ (o dobro do certo), esquecendo o coeficiente 2 do NaN₃."},
        "Três cuidados: **proporção da equação** (2 → 3), **temperatura em kelvin** e conferir a unidade de R.",
        [rec("ass123", "correta", "Plataforma Assaad"), rec("ag_fq2", "analise", "Projeto Agatha Edu")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Estequiometria do airbag: NaN₃ → N₂"),
         cl(QUI, "Transformações Químicas", "Equação geral dos gases ideais, Princípio de Avogadro, conceito de molécula; massa molar, volume molar dos gases", "Volume de N₂ por PV = nRT a 298 K")],
        "**Objetivo:** combinar estequiometria e equação dos gases ideais.\n\n**O que facilita:** todos os dados estão no enunciado.\n\n**O que dificulta:** cada erro comum tem uma alternativa: esquecer o kelvin (A), errar a proporção (C, E). Todas as contas foram conferidas em Python; B só fica próxima (9,47) de uma combinação de dois erros.\n\n**Dados do INEP:** H25 (caracterizar materiais ou substâncias, identificando etapas, rendimentos ou implicações biológicas, sociais, econômicas ou ambientais de sua obtenção ou produção); difícil.",
        "Peça que os alunos comparem os 56,5 L com o volume de um airbag real (de 35 a 70 L, aproximadamente, para o motorista) e discutam por que a reação precisa ser tão rápida (milissegundos).",
        "Airbags modernos substituíram parte da azida de sódio por outros geradores de gás, por causa da toxicidade do NaN₃; recalls de airbags defeituosos foram notícia no mundo todo.",
        recp("ag_fq2"),
        fontes(123, "https://projetoagathaedu.com.br/questoes-enem/resolucao-quimica/simulado/fisico-quimica-2.php")),
    "124": mc(
        "Diz o costume popular: não se deve deixar dentro da compoteira o talher que foi à boca, senão o doce **azeda**.\n\nA pergunta: que explicação científica sustenta esse costume?",
        "A boca tem muitas **bactérias e fungos**. O talher que foi à boca leva esses microrganismos para o doce, um meio cheio de açúcar. Eles se multiplicam e **fermentam** o açúcar, produzindo ácidos (e às vezes álcool e gás). É isso que deixa o doce azedo. Resposta **B**.",
        {"A": "O ar também tem microrganismos, mas o costume fala do talher levado à boca; a oxidação pelo ar não é o que faz o doce azedar nesse caso.",
         "C": "As enzimas da saliva (como a amilase) digerem amido, não azedam o doce; e elas não se multiplicam como os microrganismos.",
         "D": "Conservantes não \"evaporam\" e não mantêm um equilíbrio químico do doce; o açúcar é o principal conservante da compota.",
         "E": "Talheres de inox praticamente não reagem com o doce."},
        "\"Azedar\" um alimento açucarado quase sempre é **fermentação** por microrganismos.",
        [rec("ass124", "correta", "Plataforma Assaad"), rec("fermentacao", "dica")],
        [cl(BIO, "Identidade dos seres vivos", "Vírus, procariontes e eucariontes", "Microrganismos da boca contaminando alimentos"),
         cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Fermentação de açúcares produzindo ácidos")],
        "**Objetivo:** confrontar um saber popular com uma explicação científica.\n\n**O que facilita:** \"azedar\" lembra fermentação.\n\n**O que dificulta:** C (enzimas da saliva) é uma explicação \"científica\" plausível para quem não sabe o que a amilase faz.\n\n**Dados do INEP:** H3 (confrontar interpretações científicas com interpretações baseadas no senso comum, ao longo do tempo ou em diferentes culturas); dificuldade mediana.",
        "Monte dois potinhos de gelatina ou doce: num, mergulhe uma colher limpa; no outro, uma colher que passou na boca. Deixe alguns dias fora da geladeira e compare. (Descarte sem provar.)",
        "A vigilância sanitária orienta usar talheres limpos para servir e não reaproveitar utensílios que foram à boca em alimentos compartilhados; é a mesma lógica em bufês e restaurantes.",
        recp("fermentacao"),
        fontes(124)),
    "125": mc(
        "A **doença celíaca** é uma doença autoimune: o **glúten** inflama o intestino. O glúten é uma proteína do **trigo, cevada e centeio**. A pessoa comeu arroz, bife com creme de leite, salada de alface e tomate, **lasanha** e ovo cozido.\n\nA pergunta: que alimento o médico precisou tirar da dieta?",
        "Dos alimentos citados, só a **lasanha** é feita com **farinha de trigo** (a massa), que contém glúten. Arroz, carne, creme de leite, verduras e ovo não têm glúten naturalmente. Resposta **B**.",
        {"A": "O arroz é um cereal **sem glúten**; é base da dieta de muitos celíacos.",
         "C": "Ovo é proteína animal, sem glúten.",
         "D": "Carne e creme de leite não têm glúten (o creme de leite seria problema para intolerantes à **lactose**, outra condição).",
         "E": "Verduras e legumes frescos não têm glúten."},
        "Glúten = **trigo, cevada, centeio** (e derivados: pão, massa, bolo, cerveja). Procure quem é feito com farinha de trigo.",
        [rec("celiaca_ufrgs", "correta"), rec("ass125", "analise", "Plataforma Assaad"), rec("ag_digest", "analise", "Projeto Agatha Edu")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Doença celíaca: inflamação intestinal causada pelo glúten"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Grupos sanguíneos, transplantes e doenças autoimunes", "Doença celíaca como doença autoimune")],
        "**Objetivo:** aplicar uma informação do texto (fontes de glúten) a uma dieta.\n\n**O que facilita:** o texto lista os cereais com glúten.\n\n**O que dificulta:** quase nada; D pode atrair quem confunde doença celíaca com intolerância à lactose.\n\n**Dados do INEP:** H30 (avaliar propostas de alcance individual ou coletivo, identificando aquelas que visam à preservação e à implementação da saúde individual, coletiva ou do ambiente); fácil.",
        "Peça que os alunos tragam embalagens e procurem a frase obrigatória \"contém glúten\" ou \"não contém glúten\". Discuta a diferença entre doença celíaca, alergia ao trigo e intolerância à lactose.",
        "No Brasil, a Lei nº 10.674/2003 obriga os rótulos a informar se o alimento contém glúten, uma proteção para as pessoas com doença celíaca.",
        recp("celiaca_ufrgs"),
        fontes(125)),
    "126": mc(
        "O **benzopireno** (I), do alcatrão e da fumaça, é transformado no organismo no composto **II**, o verdadeiro causador do câncer. Comparando as estruturas: I tem só carbono e hidrogênio; II tem um **anel de três átomos com oxigênio (epóxido)** e **dois grupos –OH**.\n\nA pergunta: que tipo de reação transforma I em II?",
        "O composto I é um **hidrocarboneto** (só C e H). O II ganhou **três átomos de oxigênio**: um no epóxido e dois nas hidroxilas. Em química orgânica, **ganhar oxigênio** (ou perder hidrogênio) caracteriza uma **oxidação**. No corpo, essa reação é feita por enzimas do fígado. Resposta **B**.",
        {"A": "Até há adição de grupos a uma dupla ligação, mas o que define a transformação é a entrada de **oxigênio**: o nome mais preciso é oxidação.",
         "C": "Eliminação retira átomos e forma dupla ligação; aqui a molécula **ganhou** átomos.",
         "D": "Substituição troca um H do anel por outro grupo, mantendo o anel aromático; em II, a parte que muda perdeu o caráter aromático e ganhou O.",
         "E": "Hidrogenação é adição de H₂; aqui entra **oxigênio**, não hidrogênio."},
        "Em orgânica: **ganhou O ou perdeu H → oxidação**; ganhou H ou perdeu O → redução.",
        [rec("ass126", "correta", "Plataforma Assaad"), rec("agq22", "analise", "Projeto Agatha Edu")],
        [cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos oxigenados", "Oxidação do benzopireno a diol-epóxido"),
         cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Oxidação em química orgânica: entrada de oxigênio")],
        "**Objetivo:** reconhecer uma oxidação orgânica comparando estruturas.\n\n**O que facilita:** a diferença entre I e II é visível (aparecem oxigênios).\n\n**O que dificulta:** a estrutura complexa intimida; quem foca na dupla ligação que \"sumiu\" pode marcar adição.\n\n**Dados do INEP:** H24 (utilizar códigos e nomenclatura da química para caracterizar materiais, substâncias ou transformações químicas); difícil.",
        "Mostre a história de Percivall Pott (1775), que ligou o câncer de escroto dos limpadores de chaminé à fuligem: é considerado um dos primeiros estudos de câncer ocupacional.",
        "O benzopireno também se forma em carnes muito queimadas no churrasco e está na fumaça do cigarro; agências de saúde o classificam como cancerígeno para humanos.",
        recp("agq22", "tabagismo"),
        fontes(126, AGQ)),
    "127": mc(
        "No detector de fumaça por ionização, o **amerício** emite **partículas alfa**, que ionizam o ar da câmara. Os íons e elétrons se movem entre dois eletrodos e formam uma **corrente**. Enquanto há corrente, o alarme fica quieto. Quando entra fumaça, as partículas grudam nos íons, o circuito percebe a mudança e o alarme toca.\n\nA pergunta: o sensor percebe a fumaça quando ela interrompe o quê?",
        "O texto explica o mecanismo: os íons em movimento formam uma **corrente elétrica**. A fumaça prende os íons e **reduz/interrompe essa corrente**, e é essa mudança que o circuito detecta. Resposta **B**.",
        {"A": "Não há fissão de hélio; as partículas alfa (núcleos de hélio) são emitidas pelo amerício, e o hélio não se divide.",
         "C": "As moléculas do ar são **ionizadas** (perdem elétrons), não transmutadas em outros elementos.",
         "D": "O decaimento do amerício é um processo nuclear espontâneo; a fumaça não tem como interrompê-lo.",
         "E": "Não ocorre fusão entre hélio e amerício."},
        "Leia o funcionamento como uma cadeia: amerício → alfa → íons → **corrente** → alarme. Pergunte em qual elo a fumaça entra.",
        [rec("ass127", "correta", "Plataforma Assaad"), rec("radiacao", "dica")],
        [cl(QUI, "Transformações Químicas e Energia", "Conceitos fundamentais da radioatividade", "Partículas alfa ionizando o ar num detector de fumaça"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Carga elétrica e corrente elétrica", "Corrente de íons entre eletrodos")],
        "**Objetivo:** interpretar o funcionamento de um dispositivo a partir de um texto técnico.\n\n**O que facilita:** o próprio texto diz que a corrente se estabelece pelos íons.\n\n**O que dificulta:** o vocabulário nuclear (fissão, fusão, decaimento) atrai quem não lê o texto com atenção.\n\n**Dados do INEP:** H22 (compreender fenômenos decorrentes da interação entre a radiação e a matéria em suas manifestações em processos naturais ou tecnológicos); difícil.",
        "Desenhe o detector como um circuito com um \"interruptor de íons\". Compare com detectores ópticos (que usam luz e fotocélula) e discuta vantagens de cada um.",
        "A quantidade de amerício num detector doméstico é muito pequena e as partículas alfa são barradas pela carcaça; ainda assim, o descarte desses aparelhos tem regras próprias em vários países.",
        recp("radiacao"),
        fontes(127)),
    "128": mc(
        "O **audiograma** mostra, para cada frequência, a intensidade mínima que uma porcentagem da população consegue ouvir. Quanto **mais baixa** a curva, **mais sensível** é a audição (basta um som fraco para ser ouvido). A curva \"Dor\" fica no alto.\n\nA pergunta: em que faixa de frequência a maioria das pessoas tem maior sensibilidade?",
        "Procure onde as curvas tracejadas atingem o **ponto mais baixo**. Todas as curvas fazem um \"vale\" por volta de **3.000 a 4.000 Hz**: ali, a maioria das pessoas ouve sons de intensidade muito baixa (perto de 0 a 20 dB para várias curvas). Depois de 4.000 Hz, as curvas sobem rapidamente. A faixa entre 2.000 e 4.000 Hz é a de maior sensibilidade. Resposta **C**.",
        {"A": "Abaixo de 80 Hz as curvas estão **altas** (é preciso som forte para ouvir): baixa sensibilidade.",
         "B": "Entre 80 e 100 Hz as curvas ainda estão altas (cerca de 40 a 70 dB para muitas curvas).",
         "D": "Logo depois de 4.000 Hz as curvas **sobem** rapidamente: a sensibilidade cai.",
         "E": "Acima de 10.000 Hz as curvas estão bem altas, inclusive perto da curva de dor para parte da população."},
        "Em gráfico de limiar de audição, **mais baixo = mais sensível**. Procure o \"fundo do vale\".",
        [rec("ass128", "correta", "Plataforma Assaad"), rec("agf22", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura de audiograma em escala logarítmica de frequência"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Faixa de frequência de maior sensibilidade auditiva")],
        "**Objetivo:** ler um gráfico com eixo de frequência em escala logarítmica.\n\n**O que facilita:** o vale das curvas é bem marcado.\n\n**O que dificulta:** entender que \"mais sensível\" corresponde à curva **mais baixa** (e não mais alta), e ler a escala logarítmica do eixo horizontal.\n\n**Dados do INEP:** H17 (relacionar informações apresentadas em diferentes formas de linguagem e representação); dificuldade mediana.",
        "Use um aplicativo gerador de tom e um celular: toque 100 Hz, 1.000 Hz, 3.000 Hz e 12.000 Hz no mesmo volume e peça que os alunos digam qual parece mais forte. Discuta a perda auditiva de frequências altas com a idade.",
        "A exposição prolongada a fones de ouvido em volume alto é uma causa crescente de perda auditiva em jovens; a OMS recomenda limitar volume e tempo de uso.",
        recp("agf22"),
        fontes(128)),
    "129": mc(
        "Só pode se chamar **suco** a bebida com cerca de **50% de polpa** de fruta. O **néctar** tem 20% a 30% de polpa e **açúcar adicionado**. As calorias são parecidas; muda a quantidade e a qualidade do açúcar.\n\nA pergunta: como diferem os açúcares das duas bebidas, de uma mesma fruta?",
        "O açúcar típico das frutas é a **frutose**. Como o suco tem **mais polpa**, tem **mais frutose**. O néctar tem menos polpa, mas recebe **açúcar de mesa (sacarose)** para compensar o sabor e as calorias, então tem **mais sacarose**. Resposta **A**.",
        {"B": "Inverte tudo: quem tem mais polpa (o suco) tem mais frutose; quem recebe açúcar adicionado (o néctar) tem mais sacarose.",
         "C": "A sacarose adicionada está no néctar, não no suco; e a frutose não é igual, pois a quantidade de polpa é diferente.",
         "D": "A frutose está certa (maior no suco), mas a sacarose não é igual: o néctar recebe açúcar adicionado.",
         "E": "O néctar tem menos polpa, logo menos frutose; e a sacarose não é igual nos dois."},
        "Polpa traz **frutose**; \"açúcar adicionado\" é **sacarose**. Compare quem tem mais de cada coisa.",
        [rec("ag129", "correta", "Projeto Agatha Edu"), rec("suco_cultivar", "enunciado"), rec("ass129", "analise", "Plataforma Assaad")],
        [cl(BIO, "Moléculas, células e tecidos", "Aspectos bioquímicos das estruturas celulares", "Açúcares: frutose da fruta e sacarose adicionada"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química nos alimentos", "Composição de suco e néctar de frutas")],
        "**Objetivo:** relacionar a composição de alimentos ao tipo de açúcar.\n\n**O que facilita:** o texto diz que o néctar tem açúcar adicionado.\n\n**O que dificulta:** saber que o açúcar adicionado é sacarose e o da fruta é principalmente frutose (as frutas também têm glicose e sacarose, mas a simplificação é a esperada).\n\n**Dados do INEP:** H25 (caracterizar materiais ou substâncias, identificando etapas, rendimentos ou implicações biológicas, sociais, econômicas ou ambientais de sua obtenção ou produção); fácil.",
        "Leve embalagens de suco integral, néctar e refresco e compare as listas de ingredientes e a tabela nutricional (açúcares totais e açúcares adicionados, que passaram a ser obrigatórios no rótulo).",
        "A nova rotulagem nutricional da Anvisa exige informar os **açúcares adicionados** e usa a lupa na frente da embalagem para alto teor de açúcar, o que ajuda a diferenciar suco e néctar.",
        recp("suco_cultivar", "anvisa_rotulagem"),
        fontes(129, AG129)),
    "130": mc(
        "O esquema mostra a **fenilalanina** virando **tirosina** (enzima E1, alelo A). A partir da tirosina saem três caminhos: **melanina** (E2, alelo **B**), **tiroxina** (E3, alelo C) e **adrenalina** (E4, alelo D). Cada enzima depende do alelo dominante.\n\nA pergunta: o que acontece com uma criança **recessiva para B** (bb)?",
        "Sem o alelo B dominante, a criança **não produz a enzima E2**. Sem E2, a tirosina **não é transformada em melanina**, o pigmento da pele, cabelos e olhos. Resultado: **ausência de pigmentação** (albinismo). As outras vias (tiroxina e adrenalina) continuam funcionando. Resposta **D**.",
        {"A": "Taquicardia estaria ligada à **adrenalina** (via do alelo D), que continua normal.",
         "B": "Retardo mental é associado à **fenilcetonúria**, falha na primeira enzima (alelo A), que transforma fenilalanina em tirosina.",
         "C": "Alterações de peso estariam ligadas à **tiroxina** (via do alelo C), que continua normal.",
         "E": "\"Disfunção dos processos metabólicos\" é genérico demais; só uma via específica (a da melanina) é afetada."},
        "Siga a **seta do alelo pedido** no esquema e veja qual produto deixa de ser feito.",
        [rec("melanina", "correta"), rec("ass130", "analise", "Plataforma Assaad")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Aspectos genéticos do funcionamento do corpo humano", "Alelo recessivo sem enzima: albinismo na via da tirosina"),
         cl(BIO, "Moléculas, células e tecidos", "Síntese proteica", "Gene → enzima → produto metabólico")],
        "**Objetivo:** relacionar gene, enzima e produto numa via metabólica.\n\n**O que facilita:** o esquema mostra direto qual produto depende de B.\n\n**O que dificulta:** quase nada; foi classificada como \"para não zerar\", o nível mais fácil da escala.\n\n**Dados do INEP:** H15 (interpretar modelos e experimentos para explicar fenômenos ou processos biológicos em qualquer nível de organização dos sistemas biológicos).",
        "Use o esquema para perguntar o que acontece com crianças recessivas para A, C ou D. Ligue o alelo A ao teste do pezinho, que detecta a fenilcetonúria.",
        "Pessoas com albinismo precisam de proteção solar constante; no Brasil, há programas e associações que lutam por acesso gratuito a protetor solar e acompanhamento dermatológico.",
        recp("melanina", "teste_pezinho"),
        fontes(130)),
}

salvar(PROVA, F)

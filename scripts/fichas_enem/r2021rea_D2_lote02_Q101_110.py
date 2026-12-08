#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão
ASS = {
    101: "https://plataformaassaad.com.br/questao-101-caderno-azul-enem-2021-ppl/",
    106: "https://plataformaassaad.com.br/questao-106-caderno-azul-enem-2021-ppl/",
    107: "https://plataformaassaad.com.br/questao-107-caderno-azul-enem-2021-ppl/",
    109: "https://plataformaassaad.com.br/questao-109-caderno-azul-enem-2021-ppl/",
    110: "https://plataformaassaad.com.br/questao-110-caderno-azul-enem-2021-ppl/",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2021 PPL, caderno azul: resolução comentada (Plataforma Assaad)", u, "comentario")
novo("radiacoes", "Radiações alfa, beta e gama (Prepara Enem)", "https://www.preparaenem.com/quimica/radiacoes-alfa-beta-gama.htm", "artigo")
novo("naoh", "Hidróxido de sódio", "https://pt.wikipedia.org/wiki/Hidr%C3%B3xido_de_s%C3%B3dio", "wikipedia")
novo("dens_usp", "Determinação da densidade de sólidos usando o princípio de Arquimedes (roteiro de laboratório, USP)", "https://edisciplinas.usp.br/pluginfile.php/4971215/mod_resource/content/2/Determina%C3%A7%C3%A3o%20da%20densidade%20de%20s%C3%B3lidos%20usando%20o%20princ%C3%ADpio%20de%20Arquimedes.pdf", "apostila")
novo("cond_tm", "Condução térmica: fundamentos, aplicações e exercícios (Toda Matéria)", "https://www.todamateria.com.br/conducao-termica/", "artigo")
novo("corrosivo", "Substância corrosiva", "https://pt.wikipedia.org/wiki/Corrosivo", "wikipedia")

SEM = ("\n\n**Resolução publicada:** não encontrei resolução desta questão da reaplicação nas buscas; "
       "a resposta foi conferida por dois caminhos (descritos acima) e bate com o gabarito oficial.")


def fontes(n, *extra):
    return ((ASS[n],) if n in ASS else ()) + extra


F = {
    "101": mc(
        "O texto apresenta as radiações ionizantes (gama, raios X, alfa, elétrons e nêutrons) e um quadro com a **massa** e a **carga** de cada uma: gama 0 e 0; raios X 0 e 0; alfa 4 u e +2; elétrons 1/2000 u e −1; nêutrons 1 u e 0.\n\nA pergunta: para a mesma intensidade, qual radiação **penetra menos** nos tecidos?",
        "Quanto **maior a massa e a carga**, mais a partícula interage com os átomos do caminho e mais depressa perde energia. A **alfa** tem a maior massa (4 u) e a maior carga (+2): ela \"esbarra\" em tudo e para logo; uma folha de papel ou a camada externa da pele já a barra. Resposta **A**.",
        {"B": "Gama não tem massa nem carga: é a **mais penetrante** das radiações comuns, exige chumbo ou concreto para ser barrada.",
         "C": "Raios X também não têm massa nem carga e atravessam o corpo (por isso servem para radiografias).",
         "D": "Elétrons (radiação beta) têm massa e carga pequenas: penetram mais que a alfa.",
         "E": "Nêutrons não têm carga e por isso interagem pouco com a matéria: são muito penetrantes."},
        "Use o quadro: procure a radiação com **mais massa e mais carga**. Ela é a que perde energia mais rápido.",
        [rec("radiacoes", "correta"), rec("ass101", "analise", "Plataforma Assaad")],
        [cl(QUI, "Transformações Químicas e Energia", "Conceitos fundamentais da radioatividade", "Poder de penetração das radiações alfa, beta, gama, X e nêutrons")],
        "**Objetivo:** relacionar massa e carga da radiação ao seu poder de penetração.\n\n**O que facilita:** o quadro dá os dados; basta saber que massa e carga aumentam a interação.\n\n**O que dificulta:** o aluno pode achar que \"partícula mais pesada penetra mais\", raciocínio de bola de boliche que aqui leva ao erro.\n\n**Dados do INEP:** H22 (compreender fenômenos decorrentes da interação entre a radiação e a matéria); mediana (nota 632).",
        "Mostre a escada clássica de blindagem: papel para alfa, alumínio para beta, chumbo para gama, água ou concreto para nêutrons. Peça que a turma explique cada degrau pela massa e pela carga.",
        "A alfa é pouco penetrante por fora, mas perigosa se a fonte for **ingerida ou inalada**: é o caso do radônio em ambientes fechados e do polônio-210 da fumaça do cigarro.",
        recp("radiacoes", "rad_em"),
        fontes(101)),
    "102": mc(
        "Um **cladograma** mostra o parentesco entre sardinha, sapo, jacaré, pardal e coelho, com as novidades evolutivas em cada ramo: vértebras; membros locomotores e pulmões; ovo amniótico; glândulas mamárias (ramo do coelho); adaptação para voo (ramo do pardal).\n\nA pergunta: quais dois animais têm **maior semelhança genética**?",
        "No cladograma, os mais aparentados são os que se separam no **ramo mais recente** (mais perto das pontas). O **jacaré** e o **pardal** saem do mesmo ponto, depois que o ramo do coelho já tinha se separado: têm o ancestral comum mais recente. Faz sentido: aves e crocodilos são o grupo dos arcossauros. Resposta **B**.",
        {"A": "Sapo e jacaré se separam antes, no ponto do ovo amniótico: o jacaré é mais próximo do pardal e do coelho que do sapo.",
         "C": "Pardal e coelho são amniotas, mas o coelho se separou antes do par jacaré-pardal.",
         "D": "Sardinha e sapo dividem apenas as vértebras: a sardinha é o grupo mais distante de todos.",
         "E": "Coelho e sardinha estão nas duas pontas do cladograma: só têm em comum a base (vértebras)."},
        "Procure o par que se junta **mais perto das pontas**. Quanto mais recente o \"nó\", maior o parentesco.",
        [rec("arvore_vida", "correta")],
        [cl(BIO, "Identidade dos seres vivos", "Sistemática e as grandes linhas da evolução dos seres vivos", "Leitura de cladograma de vertebrados: aves e crocodilianos")],
        "**Objetivo:** ler um cladograma e identificar o ancestral comum mais recente.\n\n**O que facilita:** o desenho é simples, com cinco grupos.\n\n**O que dificulta:** a intuição de que jacaré \"é réptil, parece com sapo\" ou de que aves e mamíferos se parecem por serem de \"sangue quente\" (C). Conferi lendo o cladograma por dois caminhos: pelo nó mais recente e pelo número de novidades compartilhadas (jacaré e pardal dividem vértebras, membros e pulmões e ovo amniótico, e estão no mesmo ramo depois da saída do coelho).\n\n**Dados do INEP:** H16 (compreender o papel da evolução na produção de padrões e processos biológicos); mediana (nota 605)." + SEM,
        "Desenhe o cladograma no quadro e peça que a turma \"suba\" do par jacaré-pardal até achar o nó comum; depois faça o mesmo com jacaré-sapo. O nó mais baixo indica parentesco mais distante.",
        "Achados de dinossauros com penas, inclusive no Brasil, reforçam que as aves são dinossauros vivos e os crocodilianos, seus parentes mais próximos atuais.",
        recp("arvore_vida", "darwinismo"),
        fontes(102)),
    "103": mc(
        "Um estudante mediu a massa de uma amostra sólida: **27,8 g**. Depois mergulhou a amostra numa proveta com água: o nível passou de **35 mL** (volume inicial) para **45 mL** (volume final).\n\nA pergunta: qual é a densidade da amostra, em g/mL?",
        "**1. Volume da amostra:** é o volume de água que ela deslocou: 45 − 35 = **10 mL**.\n\n**2. Densidade = massa ÷ volume:** 27,8 g ÷ 10 mL = **2,78 g/mL**. Resposta **E**.",
        {"A": "0,36 = 10 ÷ 27,8: inverteu a fórmula (volume ÷ massa). Conta conferida.",
         "B": "0,56 = 27,8 ÷ 50: usou a capacidade total da proveta (50 mL) como volume (conferido).",
         "C": "0,62 = 27,8 ÷ 45: usou o volume final inteiro, que inclui a água (conferido).",
         "D": "0,79 = 27,8 ÷ 35: usou o volume inicial, que é só de água (conferido)."},
        "O volume do sólido é a **diferença** entre a leitura final e a inicial da proveta.",
        [rec("dens_usp", "correta")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Propriedades de materiais", "Densidade de um sólido pelo deslocamento de água na proveta")],
        "**Objetivo:** medir volume por deslocamento de líquido e calcular densidade.\n\n**O que facilita:** números simples (27,8 ÷ 10).\n\n**O que dificulta:** cada leitura da figura gera um distrator. Conferi em Python as quatro contas erradas: 10/27,8 = 0,36; 27,8/50 = 0,56; 27,8/45 = 0,62; 27,8/35 = 0,79. A correta foi conferida também pelo caminho inverso: com d = 2,78 g/mL, 27,8 g ocupam 10 mL, exatamente o deslocamento lido.\n\n**Dados do INEP:** H17 (relacionar informações em diferentes linguagens: tabelas, gráficos, figuras); mediana (nota 595)." + SEM,
        "Faça na sala com uma pedra, uma balança de cozinha e um copo medidor. Compare a densidade obtida com a da água e pergunte se a pedra afunda.",
        "O método do deslocamento é atribuído, numa história famosa, a Arquimedes, que teria descoberto se uma coroa era de ouro puro medindo seu volume na água.",
        recp("dens_usp"),
        fontes(103)),
    "104": mc(
        "Um quadro traz a condutividade térmica k, em kcal/(h·m·°C), de cinco materiais: I cobre 332,0; II alumínio 175,0; III ferro 40,0; IV vidro 0,65; V cerâmica 0,40.\n\nA pergunta: com recipientes de mesma espessura, qual material mantém o alimento **aquecido por mais tempo**?",
        "Para o alimento ficar quente por mais tempo, o recipiente deve deixar o calor **escapar devagar**, ou seja, ser um **mau condutor** (bom isolante). O material com **menor k** é a **cerâmica (0,40)**. Resposta **E** (V).",
        {"A": "O cobre tem a **maior** condutividade (332): é o que perde calor mais rápido. Ótimo para cozinhar, ruim para manter quente.",
         "B": "O alumínio também é ótimo condutor (175): o alimento esfria rápido.",
         "C": "O ferro conduz bem menos que o cobre, mas ainda 100 vezes mais que a cerâmica.",
         "D": "O vidro é bom isolante (0,65), mas a cerâmica conduz ainda menos (0,40)."},
        "Manter quente = **segurar** o calor = escolher o **menor** k.",
        [rec("cond_tm", "correta")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Condução do calor", "Escolha de material isolante pela menor condutividade térmica")],
        "**Objetivo:** usar a condutividade térmica para escolher um material isolante.\n\n**O que facilita:** basta ler a tabela e achar o menor valor.\n\n**O que dificulta:** o aluno pode inverter a lógica e escolher o maior k (A), pensando em \"esquentar\". Conferi por dois caminhos: pela lei de Fourier (fluxo de calor proporcional a k, com mesma espessura e mesma diferença de temperatura, o menor k perde menos calor por segundo) e pela comparação direta da tabela.\n\n**Dados do INEP:** H17; mediana (nota 604)." + SEM,
        "Coloque água quente em canecas de metal, vidro e cerâmica e meça a temperatura a cada 5 minutos. Monte um gráfico com a turma.",
        "Panelas de barro, como as capixabas, são tradicionais para servir moqueca justamente porque mantêm o calor na mesa.",
        recp("cond_tm"),
        fontes(104)),
    "105": mc(
        "O texto descreve um produto obtido na **eletrólise de solução aquosa de cloreto de sódio** (salmoura), usado para fazer papel, tecidos e **sabões**, para **desentupir canos** (reage com gorduras), **muito corrosivo** e que, deixado aberto, **absorve CO₂** e vira um **sal**.\n\nA pergunta: que produto é esse?",
        "É o **hidróxido de sódio (NaOH)**, a soda cáustica:\n\n- a eletrólise da salmoura produz NaOH, Cl₂ e H₂;\n- como base forte, reage com gorduras (saponificação), por isso desentope canos e serve para fazer sabão;\n- é corrosivo para a pele;\n- reage com o CO₂ do ar: 2 NaOH + CO₂ → Na₂CO₃ + H₂O, formando um sal.\n\nResposta **D**.",
        {"A": "O cloro (Cl₂) também sai da eletrólise, mas é um gás; não desentope canos reagindo com gordura e não vira sal ao absorver CO₂.",
         "B": "HCl é ácido; não faz saponificação de gorduras nem absorve CO₂ (que também é ácido).",
         "C": "Ácido sulfúrico não é produto da eletrólise da salmoura (não há enxofre) e não reage com CO₂.",
         "E": "Carbonato de sódio é justamente o **sal** que se forma quando o NaOH absorve CO₂; não é o produto da eletrólise."},
        "Junte as pistas: **reage com gordura** + **absorve CO₂** (que é ácido) → só pode ser uma **base**.",
        [rec("naoh", "correta"), rec("corrosivo", "dica")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Indústria Química: obtenção e utilização do cloro, hidróxido de sódio, ácido sulfúrico, amônia e ácido nítrico", "Soda cáustica obtida na eletrólise da salmoura"),
         cl(QUI, "Água", "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "NaOH reage com CO₂ formando carbonato de sódio")],
        "**Objetivo:** identificar uma substância industrial pelas propriedades e pela reação com CO₂.\n\n**O que facilita:** \"soda cáustica para desentupir pia\" é do cotidiano.\n\n**O que dificulta:** o Cl₂ (A), que também sai da eletrólise, e o Na₂CO₃ (E), que é o produto da reação com CO₂. Conferi por dois caminhos: pelos produtos da eletrólise da salmoura (NaOH, Cl₂, H₂) e pela reação com CO₂, que só uma base como o NaOH faz entre as opções.\n\n**Dados do INEP:** H18 (relacionar propriedades físicas, químicas ou biológicas de produtos ao seu uso); mediana (nota 674)." + SEM,
        "Mostre o rótulo de um desentupidor de pia: composição, símbolo de corrosivo e instruções de primeiros socorros. Escreva com a turma a reação com CO₂ do ar.",
        "Acidentes domésticos com soda cáustica, sobretudo com crianças, são frequentes; os rótulos devem trazer advertências e a embalagem deve ser guardada fechada e fora do alcance.",
        recp("naoh", "corrosivo"),
        fontes(105, "https://pt.wikipedia.org/wiki/Hidr%C3%B3xido_de_s%C3%B3dio")),
    "106": mc(
        "A Floresta Amazônica funciona como uma **\"bomba\"** que puxa água do ar vindo do Atlântico e do solo e a faz circular pela América do Sul, levando chuva até regiões distantes, como São Paulo (que sofria com a seca em 2014).\n\nA pergunta: por que o desmatamento compromete essa função?",
        "As árvores puxam água do solo pelas raízes e a liberam como vapor pelas folhas, na **transpiração**. Esse vapor forma os chamados **\"rios voadores\"**, que levam umidade para longe. Sem árvores, **diminui a área de folhas que transpiram**, e menos vapor vai para a atmosfera. Resposta **C**.",
        {"A": "A água guardada nos caules é pequena; o que importa é o fluxo contínuo de água que sai pelas folhas.",
         "B": "Menos raízes no solo é uma consequência, mas o efeito sobre as chuvas vem da transpiração das folhas.",
         "D": "Sem floresta a evaporação de rios não aumenta de modo a compensar; e o texto fala de a floresta \"sugar\" e liberar água.",
         "E": "Assoreamento é um problema real do desmatamento, mas afeta os rios, não a circulação de umidade no ar."},
        "\"Bomba que suga água do solo e põe no ar\": qual processo da planta faz isso?",
        [rec("ass106", "correta", "Plataforma Assaad")],
        [cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Transpiração da floresta e os rios voadores"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Desmatamento da Amazônia e chuvas no Sudeste")],
        "**Objetivo:** ligar a transpiração vegetal ao ciclo da água em escala continental.\n\n**O que facilita:** a metáfora da \"bomba\".\n\n**O que dificulta:** E (assoreamento) é um efeito verdadeiro do desmatamento, mas não responde à pergunta.\n\n**Dados do INEP:** H9 (compreender a importância dos ciclos biogeoquímicos); fácil (nota 561).",
        "Faça a experiência do saco plástico amarrado num galho com folhas: em poucas horas aparecem gotas. Calcule com a turma quanta água uma árvore grande pode transpirar num dia.",
        "Secas recentes na Amazônia e na bacia do Paraná reacenderam o debate sobre como o desmatamento reduz os rios voadores que abastecem o Centro-Sul.",
        recp("ass106", "ciclo_carbono"),
        fontes(106)),
    "107": mc(
        "O solvente **tetracloroeteno** (C₂Cl₄), usado em lavagem a seco, degrada-se em alta temperatura com oxigênio e água:\n\nC₂Cl₄ + O₂ + H₂O → 2 HCl + Cl₂ + CO + CO₂\n\nA pergunta: lançados no ambiente, esses produtos contribuem para quê?",
        "Os produtos incluem **HCl** (cloreto de hidrogênio, que na água forma ácido clorídrico), **Cl₂** (que na água também gera ácidos) e **CO₂** (que forma ácido carbônico). Dissolvidos na água da chuva, eles **baixam o pH**: contribuem para a **chuva ácida**. Resposta **B**.",
        {"A": "Os produtos são ácidos: **baixam** o pH do solo, não elevam.",
         "C": "Eutrofização vem do excesso de **nutrientes** (nitrogênio, fósforo), que não aparecem nos produtos.",
         "D": "Nenhum dos produtos forma ozônio; o cloro, aliás, está associado à **destruição** do ozônio na estratosfera.",
         "E": "Não há enxofre na equação: não se formam óxidos de enxofre."},
        "Olhe os produtos: HCl, Cl₂, CO₂. Em água, o que eles têm em comum?",
        [rec("ass107", "correta", "Plataforma Assaad"), rec("eutrofizacao", "C")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica", "Gases ácidos da degradação do percloroetileno e chuva ácida")],
        "**Objetivo:** reconhecer gases que acidificam a chuva.\n\n**O que facilita:** HCl é um ácido conhecido.\n\n**O que dificulta:** quem decorou que chuva ácida é \"de enxofre\" pode cair em E, mas a equação não tem S.\n\n**Dados do INEP:** H10 (analisar perturbações ambientais); mediana (nota 608).",
        "Liste com a turma as fontes de chuva ácida: SO₂ (carvão, diesel), NOx (motores) e gases como HCl. Discuta por que a questão não tem enxofre e mesmo assim a resposta é chuva ácida.",
        "O percloroetileno é classificado como provável cancerígeno, e vários países vêm restringindo seu uso em lavanderias e substituindo-o por processos com água ou CO₂ líquido.",
        recp("ass107", "poluicao_atm"),
        fontes(107)),
    "108": mc(
        "Na tecnologia do **DNA recombinante**, um fragmento de DNA (por exemplo, o **gene da insulina humana**) é inserido num vetor e levado para uma bactéria, que passa a produzir a insulina.\n\nA pergunta: de onde, na célula humana, se podem retirar esses fragmentos de DNA?",
        "Nas células humanas (eucariontes), os genes, como o da insulina, estão nos **cromossomos**, que ficam dentro do **núcleo**. É dali que se tira o DNA com o gene de interesse. Resposta **A**.\n\n(Observação: há também um pouco de DNA nas mitocôndrias, mas ele não aparece nas alternativas e não contém o gene da insulina.)",
        {"B": "O ribossomo é feito de RNA e proteínas; ele **lê** o RNA mensageiro, mas não guarda DNA.",
         "C": "O citoplasma não guarda os genes nas células humanas; ele recebe o RNA mensageiro vindo do núcleo.",
         "D": "O complexo golgiense modifica e embala proteínas; não tem DNA.",
         "E": "O retículo endoplasmático rugoso produz proteínas com seus ribossomos, mas não contém genes."},
        "Onde ficam os **cromossomos** numa célula humana?",
        [rec("plasmideo", "dica")],
        [cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Gene da insulina retirado do núcleo e inserido em bactéria"),
         cl(BIO, "Moléculas, células e tecidos", "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Núcleo como local do DNA em eucariontes")],
        "**Objetivo:** localizar o material genético na célula eucariótica no contexto da biotecnologia.\n\n**O que facilita:** \"DNA está no núcleo\" é conteúdo básico.\n\n**O que dificulta:** ribossomo e RER (B, E) aparecem porque o texto fala em tradução; o aluno pode confundir onde o gene **está** com onde a proteína é **feita**. Conferi por dois caminhos: pela localização dos cromossomos e pela eliminação (nenhuma das outras organelas tem DNA).\n\n**Dados do INEP:** H11 (reconhecer benefícios, limitações e aspectos éticos da biotecnologia); fácil (nota 547)." + SEM,
        "Desenhe o caminho: núcleo (gene) → RNA mensageiro → ribossomo (proteína). Depois mostre o mesmo gene dentro de um plasmídeo numa bactéria, que não tem núcleo.",
        "A insulina humana recombinante, produzida desde os anos 1980, substituiu a insulina extraída do pâncreas de bois e porcos; hoje o Brasil busca ampliar a produção nacional do medicamento.",
        recp("plasmideo", "diabetes2"),
        fontes(108)),
    "109": mc(
        "Numa aula de campo, alunos anotaram sobre um lago: I muitos peixes mortos e intensa decomposição; II muitas algas impedindo a luz de chegar ao fundo; III **esgoto doméstico** sendo lançado; IV bolhas saindo do fundo; V lago isolado do oceano por um cordão de areia.\n\nA pergunta: que processo o lago está sofrendo?",
        "É a **eutrofização**:\n\n1. o **esgoto** traz nutrientes (nitrogênio e fósforo);\n2. as **algas** se multiplicam na superfície e bloqueiam a luz;\n3. as algas do fundo param de fazer fotossíntese e morrem; a **decomposição** por bactérias consome o oxigênio;\n4. **peixes morrem** por falta de O₂;\n5. no fundo sem oxigênio, bactérias anaeróbicas liberam gases (**bolhas**, como metano e gás sulfídrico).\n\nResposta **C**.",
        {"A": "Autodepuração é a recuperação natural do corpo d'água; o quadro descrito é de piora, não de recuperação.",
         "B": "Potabilização é o tratamento da água para beber; não ocorre num lago recebendo esgoto.",
         "D": "O que acontece é o contrário: o oxigênio **diminui** e os peixes morrem.",
         "E": "O cordão de areia (V) pode sugerir laguna costeira, mas nenhuma anotação mostra entrada de sal; as pistas I a IV são de eutrofização."},
        "Siga a sequência: **esgoto → algas → falta de luz → decomposição → falta de oxigênio → peixes mortos**.",
        [rec("eutrofizacao", "correta"), rec("ass109", "analise", "Plataforma Assaad")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Eutrofização de lago por esgoto doméstico")],
        "**Objetivo:** reconhecer a eutrofização pelas suas etapas.\n\n**O que facilita:** o quadro é o clássico dos livros.\n\n**O que dificulta:** a anotação V (cordão arenoso) é uma pista falsa que pode levar a \"salinização\" (E).\n\n**Dados do INEP:** H12 (avaliar impactos em ambientes naturais decorrentes de atividades sociais ou econômicas); fácil (nota 572).",
        "Dê as cinco anotações em tiras de papel e peça que os grupos as ordenem como causa e consequência. A anotação V deve sobrar.",
        "Florações de algas e cianobactérias em reservatórios urbanos brasileiros são acompanhadas por companhias de saneamento, porque algumas liberam toxinas.",
        recp("eutrofizacao", "poluicao_nutriente", "marco_saneamento"),
        fontes(109)),
    "110": mc(
        "Numa aula, testou-se o efeito do calor sobre duas bactérias: *E. coli* (ensaio A) e *Bacillus subtilis* (ensaio B). Tubos: 1 controle; 2 fervura por 5 min; 3 fervura por 20 min; 4 autoclave.\n\nResultados de crescimento: *E. coli*: positivo, positivo, negativo, negativo. *B. subtilis*: positivo, positivo, positivo, negativo.\n\nA pergunta: o que o experimento demonstrou?",
        "No **tubo 2** (fervura por 5 minutos), as **duas** espécies cresceram (positivo): ambas **resistiram** a 5 minutos de fervura. Resposta **B**.\n\nO resto da tabela: a *E. coli* morreu com 20 minutos de fervura; o *B. subtilis* resistiu até aos 20 minutos (ele forma **esporos**, muito resistentes); só a autoclave matou as duas.",
        {"A": "Na autoclave (tubo 4) as duas deram **negativo**: nenhuma é resistente à autoclavação.",
         "C": "A alternativa diz que o *B. subtilis* é sensível à fervura (no banco aparece grafado \"E. subtilis\"). É o contrário: ele cresceu mesmo após 20 minutos fervendo.",
         "D": "Ao contrário: a *E. coli* morreu com 20 minutos de fervura e o *B. subtilis*, não. Quem resiste mais é o *B. subtilis*.",
         "E": "Com 20 minutos de fervura, o *B. subtilis* ainda cresceu; só a *E. coli* foi eliminada."},
        "Leia a tabela **linha por linha**: em qual tratamento as duas colunas dizem \"positivo\" (cresceu)?",
        [rec("ass110", "correta", "Plataforma Assaad")],
        [cl(BIO, "Identidade dos seres vivos", "Vírus, procariontes e eucariontes", "Resistência de bactérias ao calor: esporos de Bacillus e autoclave"),
         cl(BIO, "Origem e evolução da vida", "A biologia como ciência: história, métodos, técnicas e experimentação", "Leitura de experimento com tubo controle")],
        "**Objetivo:** interpretar uma tabela de resultados experimentais.\n\n**O que facilita:** basta comparar linha a linha.\n\n**O que dificulta:** confundir \"positivo\" (houve crescimento = bactéria sobreviveu) com \"teste positivo para morte\".\n\n**Dados do INEP:** H15 (interpretar modelos e experimentos para explicar fenômenos); fácil (nota 521).\n\n**Problema nos dados:** no banco, o texto das alternativas D e E está desalinhado (o fim de D foi para o início de E) e a alternativa C traz \"E. subtilis\"; a ficha segue a ordem lógica da prova: D = \"a bactéria E. coli é mais resistente ao calor do que B. subtilis\"; E = \"os dois microrganismos são eliminados pela fervura por 20 minutos\".",
        "Explique por que hospitais e consultórios usam **autoclave** (calor úmido sob pressão, cerca de 121 °C) e não apenas fervura: os esporos bacterianos sobrevivem a 100 °C.",
        "Bactérias formadoras de esporos, como *Clostridium botulinum*, são a razão de conservas caseiras exigirem cuidado especial; a fervura comum não elimina os esporos.",
        recp("ass110", "antibiotico"),
        fontes(110)),
}

salvar(PROVA, F)

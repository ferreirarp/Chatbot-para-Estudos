#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 1º dia (caderno 2, amarelo): fichas das questões 46 a 55 (Ciências da Natureza).

Contas conferidas em Python antes de gravar:
- Q48: série 3 x 7 / (3 + 7) = 2,1 µF; 1/3 + 1/7 = 0,476 (B, sem inverter); 1/(3 + 7) = 0,10 (A); 3 + 7 = 10 (D);
  3 x 7 = 21 (E).
- Q52 (anulada): leitura do gráfico, 1990 -> 2010: CO2 354 -> 388 ppm (+9,6%); CH4 1715 -> 1800 ppb (+5,0%);
  N2O 308 -> 323 ppb (+4,9%); CFC-12 480 -> 535 ppt (+11,5%); CFC-11 265 -> 245 ppt (-7,5%).
"""
from base import cl, mc, salvar
from r2016seg_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar, topico

# Firecrawl sem créditos em 31/12/2026: endereços das páginas do Descomplica vistos no WebSearch (31/12; 8 buscas).
# O Descomplica numera pelo caderno azul; cada página foi casada pelo começo do enunciado. A letra apareceu só em
# resumo automático da busca (Q46 C, Q47 A, Q48 C, Q50 A, Q55 E), não no texto da página aberta: todas ficam com
# sem_letra=True. Q51 e Q52: nenhuma página apareceu nas buscas.
for _k, _f in (("46", "algumas-praticas-agricolas-fazem-uso-de-queimadas-apesar-de-produzirem-grandes-efeitos-negativos/"),
               ("47", "um-jovem-suspeita-que-nao-e-filho-biologico-de-seus-pais-pois-descobriu-que-o-seu-tipo-sanguineo/"),
               ("48", "um-cosmonauta-russo-estava-bordo-da-estacao-espacial-mir-quando-um-de-seus-radios-de-comunicacao/"),
               ("49", "em-1950-erwin-chargaff-e-colaboradores-estudavam-composicao-quimica-dna-e-observaram-que/"),
               ("50", "nas-rodovias-e-comum-motoristas-terem-visao-ofuscada-ao-receberem-luz-refletida/"),
               ("53", "no-dia-27-de-junho-de-2011-o-asteroide-2011-md-com-cerca-de-10-m-de-diametro-passou-12-mil/"),
               ("54", "darwin-em-viagem-ilhas-galapagos-observou-que-os-tentilhoes-apresentavam-bicos-com-formatos/"),
               ("55", "obtencao-aluminio-da-se-partir-da-bauxita-al2o3-3h2-que-e-purificada-e-eletrolisada-numa/")):
    registrar(_k, _f, sem_letra=True)

# Conteúdos (exatamente como em data/enem/taxonomia.json)
TQ = "Transformações Químicas"
QCOT = "Energias Químicas no Cotidiano"
QTEC = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
QENER = "Transformações Químicas e Energia"
MAT = "Materiais, suas propriedades e usos"
HERED = "Hereditariedade e diversidade da vida"
MOL = "Moléculas, células e tecidos"
ECO = "Ecologia e ciências ambientais"
EVO = "Origem e evolução da vida"
ELE = "Fenômenos Elétricos e Magnéticos"
OND = "Oscilações, ondas, óptica e radiação"
UNIV = "A Mecânica e o funcionamento do Universo"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"

SEM_CONTA = "Não identificamos a conta que leva a esse valor com os dados do enunciado."


def T(prefixo):
    return topico("CN", prefixo)


F = {
    "46": mc(
        "Algumas práticas agrícolas usam queimadas. Na queima da palha da cana-de-açúcar, usada na produção de etanol, são lançados na atmosfera poluentes como CO₂, SOₓ, NOₓ e materiais particulados (MP). Assim, a produção de biocombustíveis pode vir acompanhada da emissão de vários poluentes.\n\nA pergunta: na obtenção e no consumo desse biocombustível, em que situação há **transformação química**?",
        "Transformação química é aquela em que se formam **substâncias novas**. Quando a palha da cana e o etanol são usados como fonte de energia, eles são **queimados** (combustão): reagem com o oxigênio do ar e formam CO₂, água e outros produtos. Resposta **C**.",
        {"A": "Guardar o etanol num tanque não muda as substâncias: é só armazenamento.",
         "B": "Secar a palha ao sol é perder água por evaporação, uma mudança física; a palha continua sendo a mesma substância.",
         "D": "Se os poluentes ficam \"intactos\", nenhuma substância nova se forma; espalhar-se no ar é um fenômeno físico.",
         "E": "Espalhar-se no ar e depositar-se no solo (deposição seca) são movimentos das partículas, sem formar substâncias novas."},
        "Em qual das situações aparecem substâncias novas? Pense no que acontece quando algo queima.",
        recs("46"),
        [cl(QUI, TQ, T("Evidências de transformações químicas"), "Diferença entre transformação química e física"),
         cl(QUI, QCOT, T("Biocombustíveis"), "Queima da palha da cana e do etanol")],
        prof("46",
             "distinguir transformação química (formação de substâncias novas) de mudanças físicas no ciclo do etanol.",
             "só uma alternativa envolve queima; as outras descrevem armazenamento, secagem e dispersão.",
             "o texto fala de poluentes e de impactos ambientais, o que pode desviar a atenção do conceito pedido; B (secagem) atrai quem confunde perda de água com reação.",
             "A H26 pede avaliar implicações sociais, ambientais e/ou econômicas na produção ou no consumo de recursos energéticos, identificando transformações químicas ou de energia envolvidas; aqui o passo decisivo é reconhecer a combustão como a transformação química do processo."),
        "Liste no quadro várias etapas da produção do etanol (plantio, colheita, moagem, fermentação, destilação, queima no motor) e peça que a turma classifique cada uma como física ou química.",
        "Em São Paulo, a lei estadual 11.241/2002 fixou prazos para acabar com a queima da palha da cana, e a colheita mecanizada passou a substituir as queimadas.",
        recsp("46"),
        fontes("46")),
    "47": mc(
        "Um jovem desconfia que não é filho biológico dos pais: o tipo sanguíneo dele é **O Rh negativo**, o da mãe é **B Rh positivo** e o do pai é **A Rh positivo**.\n\nA pergunta: que condição genética dos pais torna possível que ele seja, de fato, filho biológico deles?",
        "O tipo O Rh negativo tem genótipo **ii rr**: o jovem recebeu um alelo **i** e um alelo **r** de cada um dos pais.\n- A mãe é do tipo B e Rh positivo; para ter i e r, ela precisa ser **Iᴮi Rr**.\n- O pai é do tipo A e Rh positivo; pelo mesmo motivo, precisa ser **Iᴬi Rr**.\n\nOs dois são **heterozigotos para o sistema ABO e para o fator Rh**. Resposta **A**.",
        {"B": "Se os dois fossem homozigotos para o Rh positivo (RR), nenhum teria o alelo r, e o filho não poderia ser Rh negativo.",
         "C": "Um pai homozigoto (IᴬIᴬ RR) não tem os alelos i e r para passar ao filho.",
         "D": "Um pai homozigoto para as duas características não tem i nem r; e uma mãe homozigota para o Rh positivo (RR) também não teria r.",
         "E": "A mãe homozigota para as duas características (IᴮIᴮ RR) não tem i nem r; e o pai homozigoto no sistema ABO (IᴬIᴬ) também não tem i."},
        "Escreva o genótipo do jovem. De quem veio cada alelo dele?",
        recs("47"),
        [cl(BIO, HERED, T("Grupos sanguíneos"), "Sistema ABO e fator Rh"),
         cl(BIO, HERED, T("Princípios básicos"), "Genótipo dos pais a partir do genótipo do filho")],
        prof("47",
             "deduzir o genótipo dos pais a partir do fenótipo recessivo do filho nos sistemas ABO e Rh.",
             "o filho tem os dois fenótipos recessivos (O e Rh negativo), o que fixa o genótipo dele (ii rr).",
             "as alternativas combinam homozigose e heterozigose em cada sistema; o aluno precisa analisar cada caso para os dois pais e para as duas características.",
             "A H14 pede identificar padrões em fenômenos e processos vitais dos organismos, como manutenção do equilíbrio interno, defesa, relações com o ambiente, sexualidade, entre outros; aqui o passo decisivo é aplicar o padrão de herança dos alelos recessivos i e r."),
        "Monte com a turma o quadro de cruzamento IᴬiRr × IᴮiRr e calcule a chance de nascer um filho O Rh negativo (1/4 × 1/4 = 1/16).",
        "Hoje a paternidade é confirmada por exames de DNA; a tipagem sanguínea só consegue excluir uma paternidade, sem confirmá-la.",
        recsp("47"),
        fontes("47")),
    "48": mc(
        "Um cosmonauta russo estava na estação espacial MIR quando um rádio de comunicação quebrou. Dois capacitores, de **3 µF** e **7 µF**, **ligados em série**, estavam queimados. Ele precisou trocá-los por um único capacitor que fizesse a mesma função.\n\nA pergunta: qual era a capacitância, em µF, desse capacitor?",
        "O capacitor único deve ter a **capacitância equivalente** da associação em série. Em série, vale:\n\n1/C = 1/3 + 1/7 = 10/21, ou seja, C = 3 × 7 ÷ (3 + 7) = 21 ÷ 10 = **2,1 µF**.\n\nResposta **C**.",
        {"A": "É 1 ÷ (3 + 7) = 0,10: soma as capacitâncias e inverte, o que não corresponde a nenhuma associação.",
         "B": "É a soma 1/3 + 1/7 ≈ 0,48 (arredondada para 0,50), sem inverter o resultado no fim.",
         "D": "É a soma 3 + 7 = 10 µF, que vale para capacitores em paralelo, e não em série.",
         "E": "É só o produto 3 × 7 = 21, sem dividir pela soma."},
        "Em série, capacitores se combinam como resistores em paralelo. O resultado deve ser menor que o menor dos dois.",
        recs("48"),
        [cl(FIS, ELE, T("Capacitores"), "Capacitância equivalente em série")],
        prof("48",
             "calcular a capacitância equivalente de dois capacitores em série.",
             "são só dois capacitores, e a fórmula produto sobre soma dá a conta direta.",
             "o aluno que usa a regra dos resistores em série chega a 10 µF (D); B atrai quem esquece de inverter a soma dos inversos.",
             "A H6 pede relacionar informações para compreender manuais de instalação ou utilização de aparelhos, ou sistemas tecnológicos de uso comum; aqui o passo decisivo é saber que a peça de troca deve ter a capacitância equivalente da associação em série."),
        "Peça que os alunos comparem, numa tabela, as regras de associação de resistores e de capacitores (série e paralelo) e confiram que em série a capacitância equivalente é menor que a menor delas.",
        "A estação MIR foi desativada e caiu de forma controlada no oceano Pacífico em 2001; hoje a Estação Espacial Internacional faz esse papel.",
        recsp("48"),
        fontes("48")),
    "49": mc(
        "Erwin Chargaff e colaboradores observaram que, na maioria das duplas fitas de DNA, a quantidade de adenina (A) é igual à de timina (T), e a de guanina (G) é igual à de citosina (C). Um professor deu como exemplo uma **fita simples** de DNA com 20 adeninas, 25 timinas, 30 guaninas e 25 citosinas.\n\nA pergunta: quantos nucleotídeos de cada tipo há na **dupla fita** formada a partir dessa fita simples?",
        "A fita complementar pareia **A com T** e **G com C**:\n- as 20 A da fita dada pedem 20 T; as 25 T pedem 25 A;\n- as 30 G pedem 30 C; as 25 C pedem 25 G.\n\nSomando as duas fitas:\n- **adenina:** 20 + 25 = 45; **timina:** 25 + 20 = 45;\n- **guanina:** 30 + 25 = 55; **citosina:** 25 + 30 = 55.\n\nResposta **C**.",
        {"A": "Mostra números de uma só fita, e não da dupla fita; além disso, G e C estão trocados em relação à fita dada.",
         "B": "A e T (25 e 20) são os números da fita complementar sozinha; G e C (45) não correspondem a nenhuma das fitas. " + SEM_CONTA,
         "D": "Supõe que os quatro nucleotídeos aparecem em igual número (200 ÷ 4 = 50); a regra de Chargaff só diz que A = T e G = C.",
         "E": "Troca os totais: o par A–T soma 45 e o par G–C soma 55, e não o contrário."},
        "Monte a fita complementar (A com T, G com C) e some as duas fitas.",
        recs("49"),
        [cl(BIO, MOL, T("Codificação da informação genética"), "Pareamento de bases e regra de Chargaff")],
        prof("49",
             "aplicar o pareamento de bases para contar os nucleotídeos de uma dupla fita a partir de uma fita simples.",
             "a regra de Chargaff está explicada no texto, e as contas são somas simples.",
             "o aluno precisa montar a fita complementar antes de somar; D atrai quem acha que a regra exige quantidades iguais dos quatro nucleotídeos, e E inverte os totais dos pares.",
             "A H15 pede interpretar modelos e experimentos para explicar fenômenos ou processos biológicos em qualquer nível de organização dos sistemas biológicos; aqui o passo decisivo é usar o modelo da dupla-hélice (A com T, G com C) para chegar às quantidades."),
        "Dê a cada dupla de alunos uma fita simples diferente (em tiras de papel) e peça que montem a complementar e confiram que A = T e G = C na dupla fita, mas não na fita simples.",
        "Os dados de Chargaff ajudaram James Watson e Francis Crick a propor, em 1953, o modelo da dupla-hélice do DNA.",
        recsp("49"),
        fontes("49")),
    "50": mc(
        "Nas rodovias, a luz refletida na água empoçada no asfalto ofusca os motoristas. Essa luz refletida fica com **polarização horizontal**. Uma solução são óculos com lentes de **filtros polarizadores**; nas figuras, as linhas desenhadas nas lentes representam o eixo de polarização de cada lente. As alternativas mostram: (A) as duas lentes com linhas **verticais**; (B) as duas com linhas **inclinadas**; (C) uma lente com linhas verticais e a outra com linhas horizontais; (D) as duas com linhas **horizontais**; (E) lentes sem linhas.\n\nA pergunta: quais lentes resolvem o problema?",
        "Um filtro polarizador deixa passar a luz que vibra na direção do seu eixo e bloqueia a que vibra na direção perpendicular a ele. Para bloquear a luz com polarização **horizontal**, o eixo das lentes deve ser **vertical**, nas duas lentes. Resposta **A**.",
        {"B": "Com o eixo inclinado, parte da luz horizontal ainda passa; o bloqueio não é completo.",
         "C": "A lente com eixo horizontal deixa passar justamente a luz refletida; só um olho ficaria protegido.",
         "D": "O eixo horizontal deixa passar toda a luz com polarização horizontal, e o ofuscamento continua.",
         "E": "Lentes sem eixo de polarização não são filtros polarizadores; só escurecem a imagem por igual."},
        "O filtro deixa passar a luz que vibra na direção do seu eixo. Que direção deve ter o eixo para barrar uma luz horizontal?",
        recs("50"),
        [cl(FIS, OND, T("Fenômenos ondulatórios"), "Polarização da luz refletida")],
        prof("50",
             "escolher a orientação do eixo de um filtro polarizador para bloquear luz com polarização horizontal.",
             "o texto já informa a direção de polarização da luz refletida e explica o que as linhas nas lentes representam.",
             "o aluno pode achar que o eixo deve ter a mesma direção da luz que se quer barrar (D), quando é o contrário: o eixo é a direção que passa.",
             "A H22 pede compreender fenômenos decorrentes da interação entre a radiação e a matéria em suas manifestações em processos naturais ou tecnológicos; aqui o passo decisivo é relacionar a polarização por reflexão ao bloqueio feito pelo filtro."),
        "Leve dois filtros polarizadores (ou duas lentes de óculos polarizados) e mostre à turma que, girando um sobre o outro, a luz que passa varia até quase sumir quando os eixos ficam perpendiculares.",
        "Óculos com lentes polarizadas são vendidos para motoristas e pescadores justamente para reduzir o reflexo da luz em superfícies de água e no asfalto.",
        recsp("50"),
        fontes("50")),
    "51": mc(
        "O texto poético \"Companheira viajante\" descreve uma \"clandestina e estranha alma\" que vive dentro das nossas células. Ela trabalha na \"fogosa cozinha metabólica\", tem uma \"fornalha\", cumpre ciclos noturnos e diurnos, tem **origem microbiana** e se adaptou às células eucariontes como uma \"serva\" a serviço da nossa evolução.\n\nA pergunta: que organela o texto descreve?",
        "As pistas apontam para a **mitocôndria**:\n- a \"fornalha\" e a \"cozinha metabólica\" lembram a **respiração celular**, que libera a energia dos alimentos e produz ATP;\n- a \"origem microbiana\" lembra a **teoria endossimbiótica**: a mitocôndria teria surgido de uma bactéria que passou a viver dentro de uma célula maior (ela ainda tem DNA e ribossomos próprios).\n\nResposta **C**.",
        {"A": "O centríolo participa da divisão celular e da formação de cílios e flagelos; não é a \"fornalha\" da célula.",
         "B": "O lisossomo faz a digestão dentro da célula; não está ligado à liberação de energia nem tem origem microbiana.",
         "D": "O complexo golgiense modifica, empacota e envia substâncias; não tem origem bacteriana.",
         "E": "O retículo endoplasmático liso produz lipídios e ajuda a eliminar substâncias tóxicas; não é a organela da respiração celular."},
        "Qual organela \"queima\" os alimentos para liberar energia? Qual delas tem DNA próprio, como uma bactéria?",
        recs("51"),
        [cl(BIO, MOL, T("Origem e evolução das células"), "Teoria endossimbiótica da mitocôndria"),
         cl(BIO, MOL, T("Metabolismo energético"), "Respiração celular na mitocôndria")],
        prof("51",
             "identificar a mitocôndria a partir de pistas metafóricas sobre sua função energética e sua origem.",
             "as pistas \"fornalha\" e \"origem microbiana\" são fortes e apontam para a mesma organela.",
             "a linguagem poética exige traduzir metáforas em conceitos de biologia celular; o aluno que não conhece a teoria endossimbiótica depende só da pista energética.",
             "A H14 pede identificar padrões em fenômenos e processos vitais dos organismos, como manutenção do equilíbrio interno, defesa, relações com o ambiente, sexualidade, entre outros; aqui o passo decisivo é ligar o processo vital da respiração celular à organela que o realiza."),
        "Peça que cada aluno escreva uma adivinha poética sobre outra organela (lisossomo, cloroplasto, ribossomo) e que a turma tente adivinhar qual é.",
        "A teoria endossimbiótica foi defendida pela bióloga Lynn Margulis a partir dos anos 1960 e hoje é aceita para a origem das mitocôndrias e dos cloroplastos.",
        recsp("51"),
        fontes("51")),
    "52": mc(
        "**Questão anulada no gabarito oficial.** Quatro gráficos mostram, de 1978 a 2010, a concentração na atmosfera dos cinco gases responsáveis por 97% do efeito estufa: dióxido de carbono (CO₂, em ppm), óxido nitroso (N₂O, em ppb), metano (CH₄, em ppb) e os clorofluorcarbonos CFC-12 e CFC-11 (em ppt).\n\nA pergunta: qual gás teve o **maior aumento percentual** de concentração nas últimas duas décadas?",
        "**Não há gabarito oficial: a questão aparece como anulada.** Como exercício de leitura de gráfico, a conta pedida fica assim, de 1990 a 2010 (valores lidos nos gráficos, aproximados):\n- **CO₂:** de cerca de 354 para 388 ppm, aumento de cerca de **10%**;\n- **CH₄:** de cerca de 1 715 para 1 800 ppb, cerca de **5%**;\n- **N₂O:** de cerca de 308 para 323 ppb, cerca de **5%**;\n- **CFC-12:** de cerca de 480 para 535 ppt, cerca de **11%**;\n- **CFC-11:** de cerca de 265 para 245 ppt, uma **queda**.\n\nO CO₂ e o CFC-12 ficam muito próximos, e a ordem entre eles depende de onde se lê cada ponto; por isso a leitura do gráfico não permite apontar uma única resposta com segurança.",
        {"A": "O CO₂ teve aumento de cerca de 10% de 1990 a 2010, muito perto do CFC-12; a leitura do gráfico não separa bem os dois. A questão foi anulada.",
         "B": "O metano subiu cerca de 5% no período, menos que o CO₂ e o CFC-12.",
         "C": "O óxido nitroso subiu cerca de 5% no período, menos que o CO₂ e o CFC-12.",
         "D": "O CFC-12 subiu cerca de 11% de 1990 a 2010, mas parou de subir nos anos 2000 e caiu no fim; o valor fica muito perto do CO₂. A questão foi anulada.",
         "E": "O CFC-11 caiu de 1990 a 2010: não teve aumento."},
        "Questão anulada, mas a leitura vale como treino: para comparar aumentos percentuais, divida o aumento pelo valor inicial de cada gás, e não compare os números absolutos (as unidades são diferentes).",
        recs("52"),
        [cl(QUI, QTEC, T("Poluição atmosférica"), "Concentração de gases de efeito estufa (questão anulada)"),
         cl(BIO, ECO, T("Problemas ambientais"), "Efeito estufa e aumento dos gases na atmosfera")],
        prof("52",
             "calcular e comparar aumentos percentuais a partir de gráficos com escalas e unidades diferentes.",
             "os quatro gráficos têm o mesmo eixo de tempo, e o CFC-11 claramente cai, o que elimina E.",
             "as escalas verticais não começam em zero e as unidades mudam (ppm, ppb, ppt); o aumento percentual do CO₂ (cerca de 10%) e o do CFC-12 (cerca de 11%) ficam tão próximos que dependem da precisão da leitura.",
             "A H17 pede relacionar informações apresentadas em diferentes formas de linguagem e representação usadas nas ciências físicas, químicas ou biológicas, como texto discursivo, gráficos, tabelas, relações matemáticas ou linguagem simbólica; aqui o passo decisivo é transformar leituras de gráficos em aumentos percentuais comparáveis.",
             extra="**Questão anulada.** O caderno e o gabarito oficial marcam a questão como anulada. A conferência dos microdados do INEP indica que, apesar disso, a nota foi calculada como se o gabarito fosse A. Não encontramos comunicado oficial com o motivo da anulação; a proximidade entre os aumentos do CO₂ e do CFC-12, vista na leitura acima, é uma explicação provável, mas não confirmada. Ao usar a questão em sala, apresente-a como exercício de leitura de gráfico, e não como item com resposta oficial.",
             anulada=True),
        "Use a questão como exercício (avisando que foi anulada): peça que os alunos leiam os valores de 1990 e de 2010 em cada gráfico, calculem os aumentos percentuais e discutam por que dois deles ficam tão próximos.",
        "O Protocolo de Montreal (1987) proibiu aos poucos a produção dos CFCs, que destroem a camada de ozônio; por isso a concentração do CFC-11 e, depois, a do CFC-12 começaram a cair, como mostram os gráficos.",
        recsp("52"),
        fontes("52")),
    "53": mc(
        "Em 27 de junho de 2011, o asteroide 2011 MD, com cerca de 10 m de diâmetro, passou a 12 mil quilômetros da Terra, mais perto que a órbita de alguns satélites. A figura mostra a trajetória dele: o asteroide se aproxima da Terra, faz uma curva fechada perto dela e se afasta.\n\nA pergunta: qual é a explicação física para essa trajetória?",
        "A trajetória é **curva**. Um corpo só faz curva quando a força resultante sobre ele tem **direção diferente** da direção da sua velocidade. Aqui, essa força é a **atração gravitacional da Terra**, que puxa o asteroide para o centro do planeta enquanto ele passa ao lado. Resposta **E**.",
        {"A": "No espaço a resistência do ar é praticamente nula, mas isso não explica a curva: sem nenhuma força, o asteroide andaria em linha reta.",
         "B": "Há interação gravitacional, sim: é justamente a atração da Terra que encurva a trajetória.",
         "C": "Uma força no mesmo sentido da velocidade só aumentaria a rapidez do asteroide em linha reta; não faria curva.",
         "D": "Uma força no sentido contrário ao da velocidade só frearia o asteroide em linha reta; também não faria curva."},
        "Que tipo de força faz um corpo mudar de direção, e não apenas de rapidez?",
        recs("53"),
        [cl(FIS, UNIV, T("Lei da Gravitação"), "Desvio da trajetória de um asteroide pela gravidade da Terra"),
         cl(FIS, MOV, T("Leis de Newton"), "Força resultante e mudança de direção da velocidade")],
        prof("53",
             "relacionar a trajetória curva de um corpo à ação de uma força resultante com direção diferente da velocidade.",
             "a figura mostra com clareza a curva perto da Terra.",
             "o aluno precisa separar o efeito da força sobre a rapidez (forças na direção da velocidade, C e D) do efeito sobre a direção do movimento; A e B atraem quem acha que no espaço não há forças.",
             "A H20 pede caracterizar causas ou efeitos dos movimentos de partículas, substâncias, objetos ou corpos celestes; aqui o passo decisivo é apontar a gravidade da Terra como causa da curva na trajetória do asteroide."),
        "Role uma bolinha de aço numa mesa e aproxime um ímã pelo lado: a turma vê a trajetória encurvar, como a do asteroide perto da Terra.",
        "Em setembro de 2022, a sonda DART, da NASA, lançada no ano anterior, colidiu de propósito com o asteroide Dimorphos e mudou a órbita dele, no primeiro teste de defesa planetária.",
        recsp("53"),
        fontes("53")),
    "54": mc(
        "Darwin observou, nas Ilhas Galápagos, que os tentilhões tinham bicos de formatos diferentes em cada ilha, de acordo com o alimento disponível. Lamarck explicou que o pescoço da girafa teria se esticado para alcançar folhas e frutos no alto das árvores.\n\nA pergunta: que ideia comum às teorias de Darwin e de Lamarck, ligada à relação entre os organismos e o ambiente, o texto aponta?",
        "Os dois exemplos mostram seres vivos com características ajustadas ao ambiente: o bico ao tipo de alimento e o pescoço às árvores altas. Darwin e Lamarck explicaram esse ajuste de modos diferentes, mas os dois trataram da **adaptação** dos organismos ao ambiente. Resposta **B**.",
        {"A": "A mutação só foi descrita no século XX, depois de Darwin e Lamarck; não faz parte de nenhuma das duas teorias originais.",
         "C": "A seleção natural é a explicação de Darwin; Lamarck explicava a mudança pelo uso e desuso dos órgãos e pela herança dos caracteres adquiridos.",
         "D": "A recombinação gênica pertence à genética, posterior às duas teorias.",
         "E": "A variabilidade genética também é um conceito da genética, incorporado depois pela teoria sintética da evolução."},
        "Qual conceito aparece tanto na explicação do pescoço da girafa quanto na dos bicos dos tentilhões?",
        recs("54"),
        [cl(BIO, EVO, T("Teorias de evolução"), "Adaptação em Darwin e em Lamarck"),
         cl(BIO, EVO, T("Explicações pré-darwinistas"), "Lamarck: uso e desuso")],
        prof("54",
             "reconhecer a adaptação como ideia comum às teorias de Darwin e de Lamarck.",
             "os dois exemplos do texto mostram claramente características ajustadas ao ambiente.",
             "C atrai quem associa automaticamente Darwin à seleção natural, sem notar que a pergunta pede uma ideia comum aos dois; A, D e E exigem saber que a genética é posterior às duas teorias.",
             "A H16 pede compreender o papel da evolução na produção de padrões, processos biológicos ou na organização taxonômica dos seres vivos; aqui o passo decisivo é separar o fenômeno observado (adaptação) das explicações de cada autor."),
        "Monte um quadro com duas colunas (Lamarck e Darwin) e peça que a turma explique o pescoço da girafa e o bico dos tentilhões pelas duas teorias, marcando o que elas têm em comum.",
        "A resistência de bactérias aos antibióticos, que preocupa a Organização Mundial da Saúde, é usada como exemplo atual de seleção natural.",
        recsp("54"),
        fontes("54")),
    "55": mc(
        "O alumínio é obtido da bauxita (Al₂O₃·3H₂O), que é purificada e passa por **eletrólise** a 1 000 °C. Na célula eletrolítica, o **ânodo** é formado por barras de grafita ou carvão, que são consumidas no processo com formação de gás carbônico; o **cátodo** é uma caixa de aço coberta de grafita.\n\nA pergunta: onde e como ocorre a etapa de obtenção do alumínio?",
        "Na eletrólise, o **cátodo** é o eletrodo onde ocorre **redução** (ganho de elétrons). O alumínio do minério está como íon Al³⁺, que recebe elétrons e vira alumínio metálico:\n\nAl³⁺ + 3 e⁻ → Al\n\nIsso acontece na **caixa de aço** (cátodo). Os elétrons saem das **barras de grafita** (ânodo), onde ocorre a oxidação, e chegam à caixa de aço pelo circuito. Resposta **E**.",
        {"A": "No ânodo forma-se gás carbônico, mas essa é a oxidação do carbono, e não a obtenção do alumínio.",
         "B": "No cátodo quem se reduz é o íon alumínio, e não o carvão; o carvão é consumido no ânodo.",
         "C": "O alumínio é obtido por redução (Al³⁺ ganha elétrons), e não por oxidação.",
         "D": "O alumínio se deposita no cátodo (caixa de aço), e não nas barras de grafita do ânodo."},
        "O alumínio no minério está como Al³⁺. Para virar metal, ele ganha ou perde elétrons? Em qual eletrodo isso acontece?",
        recs("55"),
        [cl(QUI, QENER, T("Eletrólise"), "Obtenção do alumínio por eletrólise"),
         cl(QUI, MAT, T("Ferro, cobre e alumínio"), "Bauxita e produção do alumínio")],
        prof("55",
             "identificar o eletrodo e o processo (redução no cátodo) em que se obtém o alumínio na eletrólise da bauxita.",
             "o texto descreve os dois eletrodos e o que acontece no ânodo.",
             "as alternativas trocam ânodo e cátodo, oxidação e redução, e o sentido dos elétrons; A atrai porque repete uma informação verdadeira do texto, mas que não responde à pergunta.",
             "A H8 pede identificar etapas em processos de obtenção, transformação, utilização ou reciclagem de recursos naturais, energéticos ou matérias-primas, considerando processos biológicos, químicos ou físicos neles envolvidos; aqui o passo decisivo é localizar a etapa de redução do Al³⁺ no cátodo."),
        "Desenhe a cuba eletrolítica no quadro e peça que os alunos marquem o polo de cada eletrodo, o sentido dos elétrons e a semirreação que ocorre em cada um.",
        "Como produzir alumínio a partir da bauxita gasta muita energia elétrica, a reciclagem das latas, muito praticada no Brasil, economiza grande parte dessa energia.",
        recsp("55"),
        fontes("55")),
}

salvar(PROVA, F)

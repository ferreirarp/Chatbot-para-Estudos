#!/usr/bin/env python3
"""ENEM 2020, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 91 a 100."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_reaplicacao_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão (questão -> URL)
ASS = {
    91: "https://plataformaassaad.com.br/questao-91-caderno-azul-do-enem-2020-ppl-dia-2/",
    92: "https://plataformaassaad.com.br/questao-92-caderno-azul-do-enem-2020-ppl-dia-2/",
    93: "https://plataformaassaad.com.br/?p=21626",
    94: "https://plataformaassaad.com.br/?p=21629",
    95: "https://plataformaassaad.com.br/?p=21628",
    96: "https://plataformaassaad.com.br/?p=21627",
    97: "https://plataformaassaad.com.br/?p=21637",
    98: "https://plataformaassaad.com.br/questao-98-caderno-azul-do-enem-2020-ppl-dia-2/",
    99: "https://plataformaassaad.com.br/questao-99-caderno-azul-do-enem-2020-ppl-dia-2/",
    100: "https://plataformaassaad.com.br/questao-100-caderno-azul-do-enem-2020-ppl-dia-2/",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2020 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

# Projeto Agatha: páginas de resolução que apareceram nas buscas
AG = {
    91: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/gravitacao/01-enem-ppl-2020-em-20-de-julho-de-1969-neil-armstrong-tornou-se-o-primeiro-homem-a-pisar-na-superficie-da-lua.php",
    95: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletrodinamica/03-enem-ppl-2020-um-cordao-de-200-pequenas-lampadas-e-utilizado-em-arvores-de-natal-uma-pessoa-verifica-que-ao.php",
    97: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-2/10-enem-2020-ppl-gralha-do-cerrado-cyanocorax-cristatellus-e-uma-especie-de-ave-que-tem-um-caracteristico.php",
    98: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/genetica-1/08-enem-2020-ppl-em-um-grupo-de-roedores-a-presenca-de-um-gene-dominante-a-determina-individuos-com-pelagem-na.php",
}
for n, u in AG.items():
    novo(f"ag{n}", f"ENEM PPL 2020, questão {n} (caderno azul): resolução (Projeto Agatha)", u, "comentario")
novo("ag_oxirred", "Oxirredução: questões do ENEM resolvidas (Projeto Agatha)", "https://www.projetoagathaedu.com.br/questoes-enem/quimica-2/fisico-quimica/oxirreducao.php", "apostila")
novo("ag_amidas", "Amidas e aminas: questões do ENEM (Projeto Agatha)", "https://www.projetoagathaedu.com.br/questoes-enem/quimica-3/funcoes-organicas/amidas-e-aminas.php", "apostila")
novo("ag_nicho", "Habitat e nicho ecológico: questões do ENEM (Projeto Agatha)", "https://www.projetoagathaedu.com.br/questoes-enem/biologia/ecologia/habitat-nicho-ecologico.php", "apostila")
novo("ifrn_letais", "Genes letais: lista de exercícios (IFRN, prof. Carlos Bezerra)", "https://docentes.ifrn.edu.br/carlosbezerra/listas-de-exercicios/genetica/genes-letais", "apostila")
novo("tm_obliquo", "Exercícios sobre lançamento oblíquo (Toda Matéria)", "https://www.todamateria.com.br/exercicios-sobre-lancamento-obliquo-com-questoes-respondidas/", "artigo")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG) if n in d) + extra


F = {
    "91": mc(
        "Na Lua não há atmosfera e a **aceleração da gravidade é 1/6** da terrestre.\n\nA pergunta: comparado com a Terra, como fica o **alcance** de um salto oblíquo (para a frente e para cima) na Lua, e por quê?",
        "No lançamento oblíquo, o alcance é **A = v²·sen(2θ)/g**: com a mesma velocidade inicial v e o mesmo ângulo θ, o alcance é **inversamente proporcional a g**.\n\nCom g seis vezes menor, o astronauta demora mais para \"cair de volta\" (tempo de voo maior) e anda mais na horizontal nesse tempo: o alcance fica **6 vezes maior**. Resposta **D**.",
        {"A": "A normal menor não reduz o alcance; o que manda no voo, depois que o pé sai do chão, é a gravidade, que é menor e aumenta o alcance.",
         "B": "A altura maior acompanha um alcance **maior**, não menor: os dois crescem porque g diminuiu.",
         "C": "Mesmo que a velocidade de saída fosse igual, o alcance muda, porque depende de g.",
         "E": "É verdade que na Lua não há resistência do ar, mas ela é pequena num salto humano; a causa principal (e a que o texto destaca) é a gravidade 6 vezes menor."},
        "Lembre a fórmula do alcance: g está **no denominador**.",
        [rec("ass91", "correta", "Plataforma Assaad"), rec("ag91", "E", "Projeto Agatha"), rec("tm_obliquo", "dica", "Toda Matéria")],
        [cl(FIS, "A Mecânica e o funcionamento do Universo", "Aceleração gravitacional", "Gravidade lunar (g/6) e alcance de um salto"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "Lançamento oblíquo: alcance inversamente proporcional a g")],
        "**Objetivo:** prever o efeito de uma gravidade menor no alcance de um lançamento oblíquo.\n\n**O que facilita:** a ideia intuitiva de que \"na Lua se pula mais longe\".\n\n**O que dificulta:** a alternativa E traz uma afirmação verdadeira (não há ar na Lua), mas não é a causa principal destacada; o aluno precisa escolher a justificativa mais adequada.\n\n**Dados do INEP:** H20 (caracterizar causas ou efeitos dos movimentos de partículas, substâncias, objetos ou corpos celestes); mediana (nota 609).",
        "Mostre vídeos da NASA com astronautas da Apollo saltando na Lua e peça que a turma estime, com A = v²·sen(2θ)/g, quanto mais longe o salto chegaria.",
        "Novas missões tripuladas à Lua, como o programa Artemis, retomam os estudos de locomoção em baixa gravidade.",
        recp("ass91", "ag91"),
        fontes(91)),
    "92": mc(
        "Um gráfico de barras mostra, para cada fonte de energia, o **custo** (em centavos de real) e o **carbono liberado** (em gramas):\n- Termoelétrica: 18 centavos; 276 g\n- Solar: 37 centavos; sem carbono\n- Eólica: 23 centavos; sem carbono\n- Biomassa: 12 centavos; 83 g\n- Nuclear: 15 centavos; sem carbono\n- Hidrelétrica: 6 centavos; 33 g\n\nA pergunta: o que se pode dizer da energia **eólica** (do vento)?",
        "Ordenando os custos do maior para o menor: solar (37), **eólica (23)**, termoelétrica (18), nuclear (15), biomassa (12), hidrelétrica (6). A eólica é a **segunda mais cara**. E no gráfico ela não tem barra cinza: **não emite carbono** na produção. Resposta **B**.",
        {"A": "A eólica é mais cara que a nuclear (23 > 15), mas não emite carbono, segundo o gráfico.",
         "C": "Ao contrário: a solar (37) é mais cara que a eólica (23). A parte \"ambas livres de carbono\" está certa.",
         "D": "Ela é a segunda mais cara, não a mais barata, e não emite carbono.",
         "E": "A mais barata é a hidrelétrica (6 centavos)."},
        "Leia as **duas** informações de cada barra: o número branco (custo) e a parte cinza (carbono).",
        [rec("ass92", "correta", "Plataforma Assaad")],
        [cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura de gráfico de barras de custo e emissão de carbono"),
         cl(QUI, "Energias Químicas no Cotidiano", "Impactos ambientais de combustíveis fosseis", "Comparação entre fontes de energia")],
        "**Objetivo:** interpretar um gráfico de barras com duas grandezas.\n\n**O que facilita:** os valores estão escritos nas barras.\n\n**O que dificulta:** quase nada; é preciso só ordenar os custos e notar a ausência de barra cinza.\n\n**Dados do INEP:** H17 (relacionar informações em diferentes linguagens); facílima (nota 503).",
        "Peça que a turma refaça o gráfico ordenado por custo e depois por emissão, e discuta qual fonte escolheria se o critério fosse só preço, só clima, ou os dois.",
        "A energia eólica ficou muito mais barata desde 2007 (data do texto) e hoje é uma das fontes mais competitivas no Brasil, especialmente no Nordeste.",
        recp("ass92", "efeito_estufa"),
        fontes(92)),
    "93": mc(
        "A **pentano-5-lactama** é uma amida cíclica (anel de 6 átomos: 5 carbonos e 1 nitrogênio, com C=O ao lado do NH). Ela se forma por **desidratação intramolecular** entre um grupo **ácido carboxílico** e uma **amina primária** de um composto de cadeia **alifática, saturada, normal e homogênea**.\n\nA pergunta: qual é esse composto?",
        "Para fechar o anel, o mesmo composto precisa ter **—NH₂ numa ponta e —COOH na outra**, separados de modo a dar **5 carbonos** no total. A reação tira uma água (OH do ácido + H da amina) e liga N ao C=O.\n\nCH₂(NH₂)–CH₂–CH₂–CH₂–COOH tem 5 carbonos em cadeia reta, sem ramificação, sem dupla ligação e sem heteroátomo no meio da cadeia: atende a todas as condições. Resposta **D**.",
        {"A": "CH₃NH– é uma amina **secundária** (N ligado a dois carbonos) e o N fica dentro da cadeia (cadeia heterogênea); o enunciado pede amina primária.",
         "B": "Tem dupla ligação C=C (não é saturada), não tem ácido carboxílico (é amida) e tem grupo OH de enol.",
         "C": "Tem dupla ligação C=C: cadeia **insaturada**.",
         "E": "Tem um grupo CH₃ lateral: cadeia **ramificada**, não normal; além disso só tem 4 carbonos na cadeia principal."},
        "Procure a opção com **NH₂ numa ponta, COOH na outra**, 5 carbonos em fila e só ligações simples.",
        [rec("ass93", "correta", "Plataforma Assaad"), rec("ag_amidas", "dica", "Projeto Agatha")],
        [cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos nitrogenados", "Lactama formada a partir de aminoácido (ácido 5-aminopentanoico)"),
         cl(QUI, "Compostos de Carbono", "Características gerais dos compostos orgânicos", "Classificação de cadeias: alifática, saturada, normal, homogênea")],
        "**Objetivo:** reconhecer o precursor de uma amida cíclica usando funções orgânicas e classificação de cadeias.\n\n**O que facilita:** as quatro condições da cadeia eliminam as alternativas uma a uma.\n\n**O que dificulta:** diferenciar amina primária e secundária (A) e contar os carbonos (E).\n\n**Dados do INEP:** H24 (utilizar códigos e nomenclatura da química); mediana (nota 678).",
        "Use modelos moleculares (ou bolinhas e palitos) para fechar o anel do ácido 5-aminopentanoico e mostrar a saída da água.",
        "Lactamas são a base de vários fármacos, como os antibióticos beta-lactâmicos (penicilinas), e de polímeros como o náilon-6, feito da caprolactama.",
        recp("ass93", "ag_amidas"),
        fontes(93)),
    "94": mc(
        "Tanques de gasolina de **aço** (ferro) podem ser protegidos com um **metal de sacrifício**. A tabela dá os potenciais de redução: Fe²⁺/Fe −0,44 V; Zn²⁺/Zn −0,76 V; Cu²⁺/Cu +0,34 V; Ni²⁺/Ni −0,25 V; Cd²⁺/Cd −0,40 V; Hg²⁺/Hg +0,86 V.\n\nA pergunta: qual metal protege o tanque?",
        "O metal de sacrifício precisa **oxidar no lugar do ferro**, ou seja, ter **mais tendência a perder elétrons** que o ferro. Isso corresponde a um **potencial de redução menor (mais negativo)** que −0,44 V.\n\nO único da lista abaixo de −0,44 V é o **zinco (−0,76 V)**. Ele se oxida e o ferro fica protegido (é o princípio da galvanização). Resposta **A**.",
        {"B": "Cobre (+0,34 V) tem potencial maior que o do ferro: o ferro é que se oxidaria, e a corrosão do tanque seria acelerada.",
         "C": "Níquel (−0,25 V) é mais nobre que o ferro; não se sacrifica.",
         "D": "Cádmio (−0,40 V) parece próximo, mas −0,40 é **maior** que −0,44: o cádmio é menos reativo que o ferro e não o protege. Armadilha de leitura de números negativos.",
         "E": "Mercúrio (+0,86 V) é o mais nobre da tabela; jamais se oxidaria no lugar do ferro."},
        "Metal de sacrifício = potencial de redução **mais negativo** que o do metal protegido.",
        [rec("ass94", "correta", "Plataforma Assaad"), rec("ag_oxirred", "dica", "Projeto Agatha")],
        [cl(QUI, "Transformações Químicas e Energia", "Potenciais padrão de redução", "Metal de sacrifício: zinco protegendo o aço"),
         cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Corrosão do ferro e proteção catódica")],
        "**Objetivo:** usar potenciais de redução para escolher um metal de sacrifício.\n\n**O que facilita:** a tabela traz todos os valores.\n\n**O que dificulta:** comparar números negativos (−0,40 > −0,44) e lembrar que o metal de sacrifício é o de **menor** potencial de redução; o cádmio (D) é a armadilha.\n\n**Dados do INEP:** H7 (selecionar testes de controle, parâmetros ou critérios para a comparação de materiais e produtos); difícil (nota 681).",
        "Coloque pregos em água salgada: um sozinho, outro enrolado em fio de cobre e outro preso a uma tira de zinco (ou palha de aço galvanizada). Compare a ferrugem depois de alguns dias.",
        "Cascos de navios, plataformas de petróleo e tubulações enterradas usam blocos de zinco ou magnésio como ânodos de sacrifício.",
        recp("ass94", "ag_oxirred"),
        fontes(94)),
    "95": mc(
        "Um cordão tem **200 lâmpadas**. Retirando **uma** lâmpada qualquer, **outras 9** apagam, mas as demais **190** continuam acesas.\n\nA pergunta: qual a razão entre a corrente em **uma lâmpada** e a corrente **total** do cordão?",
        "**1. Estrutura:** se uma lâmpada apaga outras 9, ela está **em série** com elas: grupos de **10 lâmpadas em série**. Como as outras 190 seguem acesas, os grupos estão **em paralelo** entre si.\n\n**2. Número de ramos:** 200 ÷ 10 = **20 ramos** em paralelo.\n\n**3. Correntes:** dentro de um ramo, a corrente é a mesma em todas as lâmpadas (série). Os 20 ramos são iguais, então a corrente total se divide igualmente: I_total = 20·I_lâmpada. A razão é **1/20**. Resposta **C**.",
        {"A": "1/200 seria o caso de **todas** as lâmpadas em paralelo; aí, tirar uma não apagaria nenhuma outra.",
         "B": "1/100 não sai de nenhuma estrutura compatível com o texto: corresponderia a 100 ramos de 2 lâmpadas, e então tirar uma apagaria só 1 outra, não 9.",
         "D": "1/10 confunde o número de lâmpadas por ramo (10) com o número de ramos (20).",
         "E": "Razão 1 seria o caso de todas em **série**; aí tirar uma apagaria as 199 restantes."},
        "Quantas lâmpadas há em cada ramo em série? E quantos ramos em paralelo existem?",
        [rec("ass95", "correta", "Plataforma Assaad"), rec("ag95", "analise", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Associação mista: ramos em série ligados em paralelo"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Carga elétrica e corrente elétrica", "Divisão da corrente entre ramos iguais")],
        "**Objetivo:** deduzir a estrutura de um circuito pelo comportamento ao retirar uma lâmpada e relacionar correntes.\n\n**O que facilita:** o enunciado dá números redondos (200, 10, 190).\n\n**O que dificulta:** montar o modelo mentalmente (série dentro do ramo, paralelo entre ramos) e não confundir 10 com 20 (D). Conferi: 200/10 = 20 ramos; a alternativa B (1/100) exigiria ramos de 2 lâmpadas, incompatível com o texto.\n\n**Dados do INEP:** H5 (dimensionar circuitos ou dispositivos elétricos de uso cotidiano); difícil (nota 684).",
        "Monte com a turma o desenho do circuito: 20 ramos de 10 lâmpadas. Se houver um pisca-pisca velho, abra e conte as lâmpadas de cada segmento.",
        "Os cordões de LED atuais também usam segmentos em série ligados em paralelo, por isso uma parte pode apagar enquanto o resto funciona.",
        recp("ass95", "ag95"),
        fontes(95)),
    "96": mc(
        "Cientistas comprimiram um cristal de **difluoreto de xenônio (XeF₂)** numa bigorna de diamante, a pressões altíssimas, e obtiveram um cristal **supercompacto** com **muita energia acumulada**.\n\nA pergunta: esse processo de acumular energia é análogo ao de qual situação? (A) carrinho de montanha-russa; (B) água no reservatório de hidrelétrica; (C) queima de um palito de fósforo; (D) reatores nucleares; (E) mola comprimida.",
        "**Questão anulada.** O INEP anulou este item; ele não contou na nota. Não encontrei comunicado oficial com o motivo. Segundo a resolução da Plataforma Assaad, o problema foi a **ambiguidade**: o enunciado não diz que tipo de energia acumulada deve ser comparado. Se a ideia é \"energia armazenada por **compressão** mecânica\", a analogia é a **mola comprimida** (E, energia potencial elástica); se é qualquer \"energia armazenada para uso posterior\", a **água da represa** (B, energia potencial gravitacional) também poderia ser defendida. Como mais de uma alternativa pode ser justificada, o item foi anulado.\n\nO que vale aprender: o trabalho feito para comprimir o cristal fica guardado no material (nas ligações e na estrutura compactada), assim como o trabalho de comprimir uma mola fica guardado nela.",
        {"A": "No carrinho da montanha-russa a energia se transforma o tempo todo (potencial ↔ cinética); não é uma energia acumulada por compressão.",
         "B": "A água da represa guarda energia **potencial gravitacional**, por estar no alto. Segundo a Plataforma Assaad, essa leitura também era defensável, o que gerou a ambiguidade.",
         "C": "A queima do fósforo **libera** energia química; o texto fala em energia **acumulada** por compressão.",
         "D": "Reatores nucleares liberam energia do núcleo por fissão; nada a ver com compressão mecânica de um cristal.",
         "E": "A mola comprimida guarda energia **potencial elástica** pelo trabalho de compressão, a analogia mais próxima do cristal comprimido. Mesmo assim, como B também podia ser defendida, a questão foi anulada."},
        "Questão anulada também ensina: compare o **modo** como a energia é armazenada (compressão, altura, ligação química, núcleo).",
        [rec("ass96", "correta", "Plataforma Assaad")],
        [cl(FIS, "Energia, trabalho e potência", "Conceito de energia potencial e de energia cinética", "Energia potencial elástica armazenada por compressão (questão anulada)"),
         cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Formas de armazenamento de energia")],
        "**Questão anulada.** O item foi anulado pelo INEP (não há gabarito oficial). Não localizei comunicado oficial com a justificativa; segundo a Plataforma Assaad, o motivo foi a ambiguidade entre energia potencial gravitacional (B) e elástica (E), já que o enunciado não especifica o tipo de energia acumulada.\n\n**Objetivo pretendido:** reconhecer energia acumulada por compressão como análoga à energia potencial elástica.\n\n**Valor didático:** bom ponto de partida para discutir a precisão dos enunciados e as diferentes formas de energia potencial.\n\n**Dados do INEP:** H23 (avaliar possibilidades de geração, uso ou transformação de energia).",
        "Use a questão em debate: metade da turma defende B, metade defende E. Depois peça que reescrevam o comando para que só uma alternativa fique correta.",
        "Materiais formados a pressões extremas, como os obtidos em bigornas de diamante, são estudados para armazenar energia e para entender o interior de planetas.",
        recp("ass96"),
        fontes(96)),
    "97": mc(
        "A **gralha-do-cerrado** é descrita pela aparência (topete, cores, até 35 cm) e pela **dieta onívora**: frutos, insetos, sementes, pequenos répteis e ovos de outras aves.\n\nA pergunta: além da morfologia, a descrição trata de quê?",
        "**Nicho ecológico** é o \"modo de vida\" da espécie: o que come, de quem é presa, quando e como age, que papel tem na comunidade. A descrição da dieta ampla (e, portanto, das relações com frutos, insetos, répteis e outras aves) informa o **nicho** da gralha. Resposta **D**.\n\nO hábitat seria o **lugar** onde ela vive (o cerrado), que o texto quase não descreve.",
        {"A": "Hábitat é o \"endereço\" (o lugar onde a espécie vive); o texto descreve o que ela come, não o ambiente.",
         "B": "Ecótopo é o conjunto das condições físicas de um local; o texto não descreve o ambiente físico.",
         "C": "Nível trófico é só a posição na cadeia; como onívora, a gralha ocupa **vários** níveis. O texto mostra mais do que isso: o conjunto de relações (nicho).",
         "E": "Ecossistema é o conjunto de todos os seres e o ambiente físico de uma região, não a descrição de uma espécie."},
        "Hábitat = **endereço**; nicho = **profissão** (o que a espécie faz e come).",
        [rec("ass97", "correta", "Plataforma Assaad"), rec("ag97", "C", "Projeto Agatha"), rec("ag_nicho", "dica", "Projeto Agatha")],
        [cl(BIO, "Ecologia e ciências ambientais", "Habitat e nicho ecológico", "Dieta onívora como descrição do nicho ecológico")],
        "**Objetivo:** distinguir nicho ecológico de hábitat, nível trófico e ecossistema.\n\n**O que facilita:** a ênfase na dieta.\n\n**O que dificulta:** \"nível trófico\" (C) também se relaciona à alimentação; é preciso perceber que a descrição vai além de uma posição na cadeia.\n\n**Dados do INEP:** H14 (identificar padrões em fenômenos e processos vitais dos organismos); mediana (nota 631).",
        "Dê fichas de três animais do cerrado e peça que a turma separe, em duas colunas, as informações de hábitat e as de nicho.",
        "O Cerrado perdeu cerca de metade de sua vegetação nativa; aves generalistas como a gralha resistem melhor que espécies de nicho estreito.",
        recp("ass97", "ag_nicho", "cerrado"),
        fontes(97)),
    "98": mc(
        "Em roedores, o alelo **A** (dominante) dá pelagem **amarela**, mas **AA é letal** (morre no útero). O alelo **a** dá pelagem **preta**. No heredograma, o casal **7** (macho amarelo, filho de 1 amarelo × 2 preta) e **8** (fêmea amarela, filha de 3 amarelo × 4 preta) é amarelo.\n\nA pergunta: qual a probabilidade de nascer uma **fêmea amarela** na próxima ninhada? (A 1/4; B 1/3; C 1/2; D 2/3; E 3/4)",
        "**1. Genótipos:** todo amarelo vivo é **Aa** (AA morre). Então 7 e 8 são **Aa**.\n\n**2. Cruzamento Aa × Aa:** 1/4 AA (morre), 1/2 Aa (amarelo), 1/4 aa (preto). Entre os que **nascem**, a chance de amarelo é (1/2) ÷ (3/4) = **2/3**.\n\n**3. Sexo:** fêmea = 1/2.\n\n**4. Total:** 2/3 × 1/2 = **1/3**. Resposta **B**.",
        {"A": "1/4 = 1/2 (Aa) × 1/2 (fêmea): esquece que os AA não nascem e por isso não entram no total (conta conferida).",
         "C": "1/2 é a chance de Aa entre **todos** os embriões, sem tirar os AA e sem considerar o sexo.",
         "D": "2/3 é a chance de ser amarelo entre os nascidos, mas falta multiplicar por 1/2 (fêmea).",
         "E": "3/4 é a proporção de fenótipo dominante num cruzamento Aa × Aa comum, ignorando a letalidade e o sexo."},
        "Amarelo vivo é sempre **Aa**. Tire os AA do total antes de calcular e não esqueça o **sexo**.",
        [rec("ass98", "correta", "Plataforma Assaad"), rec("ag98", "analise", "Projeto Agatha"), rec("ifrn_letais", "dica", "IFRN")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Gene letal em homozigose: proporção 2:1"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "noções de probabilidade", "Probabilidade condicional (entre os nascidos vivos) e regra do produto")],
        "**Objetivo:** calcular probabilidade em cruzamento com gene letal, usando heredograma.\n\n**O que facilita:** os pais são ambos amarelos, logo Aa.\n\n**O que dificulta:** descartar os AA do total (2/3, não 1/2) e lembrar de multiplicar pelo sexo. Conferi as alternativas: 1/4, 1/2, 2/3 e 3/4 correspondem a esquecer uma ou mais dessas etapas.\n\n**Dados do INEP:** H13 (reconhecer mecanismos de transmissão da vida, prevendo ou explicando a manifestação de características dos seres vivos); difícil (nota 721).",
        "Conte a história real de Lucien Cuénot (1905), que descobriu a letalidade do alelo amarelo em camundongos ao notar a proporção 2:1 em vez de 3:1.",
        "Genes letais em homozigose existem em humanos também, como em algumas formas de acondroplasia; o aconselhamento genético usa esse mesmo tipo de cálculo.",
        recp("ass98", "ag98", "mendel"),
        fontes(98, "https://docentes.ifrn.edu.br/carlosbezerra/listas-de-exercicios/genetica/genes-letais")),
    "99": mc(
        "A figura mostra as transições da água à pressão constante: **1** vapor → líquido; **2** líquido → vapor; **3** líquido → gelo; **4** gelo → líquido.\n\nA pergunta: a energia **absorvida na etapa 2** é igual a qual outra?",
        "A etapa 2 é a **vaporização**: a água absorve o calor latente de vaporização. O processo inverso, a etapa 1 (**condensação**), **libera exatamente a mesma quantidade** de energia (mesma massa, mesmo calor latente, sinal trocado). Resposta **E**: liberada na etapa 1.",
        {"A": "A etapa 4 é a **fusão**, que **absorve** energia (não libera), e envolve o calor latente de fusão, bem menor que o de vaporização.",
         "B": "A etapa 3 (solidificação) **libera** energia, não absorve.",
         "C": "A etapa 3 libera, mas a quantidade é o calor latente de **fusão** (cerca de 80 cal/g), muito menor que o de vaporização (cerca de 540 cal/g).",
         "D": "A etapa 1 (condensação) **libera** energia; não absorve."},
        "Processos inversos trocam a **mesma** quantidade de energia, com sentidos opostos.",
        [rec("ass99", "correta", "Plataforma Assaad")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Mudanças de estado físico e calor latente de transformação", "Vaporização e condensação: mesma energia em sentidos opostos")],
        "**Objetivo:** relacionar mudanças de estado inversas e o calor latente.\n\n**O que facilita:** a figura mostra as setas.\n\n**O que dificulta:** confundir \"absorvida\" e \"liberada\" e achar que qualquer mudança de estado troca a mesma energia (C).\n\n**Dados do INEP:** H21 (utilizar leis físicas e/ou químicas para interpretar processos naturais ou tecnológicos); fácil (nota 593).",
        "Mostre a tampa de uma panela com água fervendo: o vapor condensa na tampa e a aquece; é a energia da vaporização sendo devolvida.",
        "A condensação de vapor libera muita energia; é por isso que queimaduras com vapor são mais graves que com água a 100 °C.",
        recp("ass99"),
        fontes(99)),
    "100": mc(
        "Pela **teoria endossimbiótica** (Lynn Margulis), mitocôndrias e cloroplastos descendem de procariontes que passaram a viver dentro de outra célula. Essas organelas **se multiplicam** dentro da célula.\n\nA pergunta: o que permite essa multiplicação?",
        "Para se duplicar, uma estrutura precisa ter as **instruções** para fazer cópias de si mesma. Mitocôndrias e cloroplastos têm **DNA próprio** (circular, como o das bactérias), que se replica independentemente do núcleo; assim, a organela pode crescer e se dividir. Resposta **A**.",
        {"B": "Os ribossomos próprios permitem fabricar parte das proteínas da organela, mas são **comandados** pelo DNA; sem DNA próprio não haveria a multiplicação.",
         "C": "A membrana dupla é uma **evidência** da endossimbiose (a segunda membrana viria da célula hospedeira), não a causa da multiplicação.",
         "D": "O código genético das organelas tem pequenas diferenças, mas isso não explica a capacidade de se multiplicar.",
         "E": "Reparar DNA corrige erros; não é o que permite a duplicação da organela."},
        "Para se replicar, é preciso ter a **informação genética** própria.",
        [rec("ass100", "correta", "Plataforma Assaad"), rec("dna_mito", "analise")],
        [cl(BIO, "Moléculas, células e tecidos", "Origem e evolução das células", "Teoria endossimbiótica: DNA próprio de mitocôndrias e cloroplastos")],
        "**Objetivo:** associar a autonomia de replicação das organelas ao DNA próprio.\n\n**O que facilita:** o texto já destaca a semelhança genética com bactérias.\n\n**O que dificulta:** B e C também são características reais dessas organelas; o aluno precisa escolher a que **explica** a multiplicação.\n\n**Dados do INEP:** H16 (compreender o papel da evolução na produção de padrões, processos biológicos ou na organização taxonômica dos seres vivos); mediana (nota 625).",
        "Monte uma tabela comparando bactéria, mitocôndria e cloroplasto: DNA circular, ribossomos 70S, membrana dupla, divisão por fissão.",
        "O DNA mitocondrial, herdado só da mãe, é usado em estudos de ancestralidade e em perícia forense.",
        recp("ass100", "dna_mito"),
        fontes(100)),
}

salvar(PROVA, F)

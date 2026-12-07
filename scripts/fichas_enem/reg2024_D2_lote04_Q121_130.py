#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 121 a 130 (129 anulada)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-2-10-11-2024-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2024"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/segundo-dia/{s}/"
APT = "https://aprovatotal.com.br/?p=54486"
DS = {
    121: "na-tirinha-calvin-se-divertia-em-um-balanco-antes-de-soltar-se-dele-e-cair-ao-chao-em-sua-fala",
    122: "tirinha-ilustra-esquimos-dentro-de-um-iglu-habitacao-de-formato-hemisferico-construida-durante",
    123: "os-pesticidas-naturais-vem-sendo-utilizados-no-controle-de-pragas-e-doencas-agricolas-como",
    124: "em-relacao-ao-metabolismo-energetico-os-microrganismos-presentes-nos-tubos-1-2-e-3-sao",
    125: "placas-que-indicam-saida-de-emergencia-brilham-no-escuro-pois-apresentam-substancias-que",
    126: "nessas-vacinas-essa-proteina-viral-induz",
    128: "placas-solares-comuns-dependem-de-dias-ensolarados-para-gerar-energia-mas-podemos-gerar",
    129: "um-estudante-comprou-uma-cafeteira-eletrica-de-700-w-de-potencia-e-com-capacidade-de-05-l-de-agua",
    130: "o-diagrama-p-v-seguir-representa-o-ciclo-de-otto-para-um-motor-de-combustao-interna-como-os-moto",
}
for n, s in DS.items():
    novo(f"desc{n}", f"Questão {n}: resolução (Descomplica)", DESC.format(s=s), "comentario")
for n in (128, 130):
    novo(f"ass{n}", f"Questão {n}: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
for n in (121, 122, 123, 124, 126, 127, 128, 130):
    novo(f"pol{n}", f"Questão {n}: resolução (Poliedro Resolve)", POL.format(n=n), "comentario")
novo("qc122", "Questão 122: gabarito comentado (QConcursos)", "https://www.qconcursos.com/questoes-do-enem/questoes/5ec4f078-d8", "comentario")
novo("aprova", "Gabarito comentado do ENEM 2024 (Aprova Total)", APT, "comentario")
novo("canalsolar", "A questão sobre energia solar e grafeno no ENEM (Canal Solar)", "https://canalsolar.com.br/enem-energia-solar-questao-prova/", "artigo")
novo("estrat129", "Inep anula questão de Física do ENEM 2024 (Estratégia Vestibulares)", "https://vestibulares.estrategia.com/portal/noticias/inep-anula-questao-de-fisica-enem-2024/", "artigo")
novo("estrat129b", "Questão de Física não tem resposta; professores pedem anulação (Estratégia Vestibulares)", "https://vestibulares.estrategia.com/portal/noticias/enem-2024-questao-de-fisica-nao-tem-resposta-professores-pedem-anulacao/", "artigo")
novo("dn129", "Questão de Física sobre cafeteira elétrica pode ser anulada (Diário do Nordeste)", "https://diariodonordeste.verdesmares.com.br/papo-carreira/enem-2024-questao-de-fisica-sobre-cafeteira-eletrica-pode-ser-anulada-entenda-1.3581520", "artigo")
novo("folhape129", "Professores defendem que questão de Física do ENEM seja anulada (Folha de Pernambuco)", "https://www.folhape.com.br/noticias/enem/371680/", "artigo")
novo("qb129", "Questão da prova verde do ENEM 2024 não tem resposta (Quero Bolsa)", "https://querobolsa.com.br/revista/questao-124-da-prova-verde-do-enem-2024-nao-tem-resposta", "artigo")

novo("forca_normal", "Força normal", "https://pt.wikipedia.org/wiki/For%C3%A7a_normal", "wikipedia")
novo("atrito", "Atrito", "https://pt.wikipedia.org/wiki/Atrito", "wikipedia")
novo("artico", "Ártico (inclui a neve como isolante térmico)", "https://pt.wikipedia.org/wiki/%C3%81rtico", "wikipedia")
novo("calor_latente", "Calor latente (mudança de estado)", "https://pt.wikipedia.org/wiki/Calor_latente", "wikipedia")
novo("salicilico", "Ácido salicílico (hormônio de defesa das plantas)", "https://pt.wikipedia.org/wiki/%C3%81cido_salic%C3%ADlico", "wikipedia")
novo("fitormonio", "Fitormônio (inclui o ácido jasmônico)", "https://pt.wikipedia.org/wiki/Fitormona", "wikipedia")
novo("acido_org", "Ácido orgânico (grupo carboxila)", "https://pt.wikipedia.org/wiki/%C3%81cidos_org%C3%A2nicos", "wikipedia")
novo("anaer_fac", "Anaeróbio facultativo (inclui o teste em tubo de tioglicolato)", "https://pt.wikipedia.org/wiki/Anaer%C3%B3bio_facultativo", "wikipedia")
novo("aer_obrig", "Aeróbio obrigatório", "https://pt.wikipedia.org/wiki/Aer%C3%B3bio_obrigat%C3%B3rio", "wikipedia")
novo("anaerobiose", "Anaerobiose", "https://pt.wikipedia.org/wiki/Anaerobiose", "wikipedia")
novo("fosforescencia", "Fosforescência (inclui o sulfeto de zinco)", "https://pt.wikipedia.org/wiki/Fosforesc%C3%AAncia", "wikipedia")
novo("zns", "Sulfeto de zinco", "https://pt.wikipedia.org/wiki/Sulfeto_de_zinco", "wikipedia")
novo("luminescencia", "Luminescência", "https://pt.wikipedia.org/wiki/Luminesc%C3%AAncia", "wikipedia")
novo("gaiola", "Gaiola de Faraday", "https://pt.wikipedia.org/wiki/Gaiola_de_Faraday", "wikipedia")
novo("blindagem", "Blindagem eletromagnética", "https://pt.wikipedia.org/wiki/Blindagem_eletromagn%C3%A9tica", "wikipedia")
novo("campo_eletrico", "Campo elétrico", "https://pt.wikipedia.org/wiki/Campos_el%C3%A9tricos", "wikipedia")
novo("grafeno", "Grafeno", "https://pt.wikipedia.org/wiki/Grafeno", "wikipedia")
novo("calor_esp", "Calor específico", "https://pt.wikipedia.org/wiki/Calor_espec%C3%ADfico", "wikipedia")
novo("maq_termica", "Máquina térmica (rendimento)", "https://pt.wikipedia.org/wiki/M%C3%A1quina_t%C3%A9rmica", "wikipedia")
novo("termodinamica", "Leis da termodinâmica", "https://pt.wikipedia.org/wiki/Leis_da_termodin%C3%A2mica", "wikipedia")
novo("otto", "Ciclo de Otto", "https://pt.wikipedia.org/wiki/Ciclo_de_Otto", "wikipedia")

F = {
    "121": mc(
        "Na tirinha, Calvin solta o balanço achando que continuaria \"em órbita\", mas cai e bate no chão de costas, ainda se deslocando para o lado (a figura mostra que ele chega com velocidade para baixo **e** na horizontal, para a esquerda).\n\nA pergunta: qual vetor representa a **força resultante que o chão faz** sobre Calvin no instante do contato?",
        "O chão faz duas forças sobre quem o toca:\n- a **normal**, perpendicular ao chão, **para cima** (impede Calvin de atravessar o solo);\n- o **atrito**, paralelo ao chão, **contrário ao deslizamento**. Como Calvin chega se movendo para a **esquerda**, o atrito aponta para a **direita**.\n\nSomando uma força para cima com uma para a direita, a resultante aponta **para cima e para a direita**, inclinada. É o vetor da alternativa **A**.",
        {"B": "Um vetor horizontal para a esquerda teria o sentido do próprio movimento de Calvin. O atrito faz o contrário, e ainda faltaria a normal.",
         "C": "Para cima e para a esquerda combina a normal com um \"atrito\" no sentido do movimento, o que está errado: o atrito se opõe ao deslizamento.",
         "D": "Vertical para cima é só a normal. Ela existe, mas o chão também atrita com Calvin, que chega deslizando na horizontal.",
         "E": "Horizontal para a direita é só o atrito. Falta a normal, que é a força principal no impacto."},
        "Força de **contato** de uma superfície = **normal** (perpendicular) + **atrito** (paralelo, contra o deslizamento). Desenhe as duas e some.",
        [rec("forca_normal", "correta"), rec("atrito", "C"), rec("desc121", "analise", "Descomplica"), rec("pol121", "correta", "Poliedro")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força de atrito, força peso, força normal de contato e tração", "Força de contato do chão: soma de normal e atrito"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Diagramas de forças", "Resultante vetorial de duas forças perpendiculares")],
        "**Objetivo:** identificar as componentes da força de contato (normal e atrito) e a direção da resultante.\n\n**O que facilita:** as alternativas são só cinco direções; a normal para cima elimina B e E rapidamente.\n\n**O que dificulta:** é preciso ler na tirinha o sentido do movimento horizontal de Calvin e lembrar que o atrito se opõe a ele. Quem marca D esquece o atrito; quem marca C põe o atrito a favor do movimento.\n\n**Dados do INEP:** H20 (caracterizar causas ou efeitos dos movimentos de partículas, substâncias, objetos ou corpos celestes); dificuldade muito alta (nota 693).",
        "Peça que um aluno deslize a mão sobre a mesa enquanto aperta para baixo: ele sente a mesa empurrar para cima e \"segurar\" o deslizamento. Desenhe os dois vetores e a resultante; depois aplique à aterrissagem de um salto em distância.",
        "Tênis de corrida e pisos de quadras são projetados para controlar o atrito: atrito de menos faz escorregar, atrito demais aumenta o risco de torções.",
        recp("forca_normal", "atrito"),
        (DESC.format(s=DS[121]), POL.format(n=121), APT)),
    "122": mc(
        "Na tirinha, esquimós (inuítes) compraram uma **geladeira** para ter gelo dentro do **iglu**, uma casa feita de neve e blocos de gelo, em uma das regiões mais frias do planeta. As crianças usam os cubos para brincar de construir \"iglus\".\n\nA pergunta: por que a geladeira é necessária para fazer gelo, se a casa é de gelo?",
        "O iglu é construído justamente para **proteger do frio**: a neve compactada é um bom isolante térmico e segura o calor do corpo das pessoas e de lamparinas. Por isso, a temperatura **dentro** do iglu fica bem mais alta que a de fora, e pode ficar **acima de 0 °C**, a temperatura de solidificação da água (à pressão normal).\n\nSe o ar interno está acima de 0 °C, a água ali não congela. Para fazer gelo é preciso um lugar mais frio: a geladeira (o congelador). Resposta **A**.",
        {"B": "A umidade do ar não impede a água de congelar; o que decide é a temperatura estar abaixo de 0 °C.",
         "C": "O ar parado é isolante, mas isso não \"segura\" o calor da água de forma a impedir o congelamento: se o ambiente estivesse abaixo de 0 °C, a água perderia calor e congelaria, só que mais devagar.",
         "D": "A temperatura interna não é perfeitamente uniforme, e a falta de convecção também não impediria o congelamento. O ponto é que o interior está mais quente que 0 °C.",
         "E": "A pressão dentro do iglu é praticamente a pressão atmosférica. Não é baixa a ponto de mudar a solidificação da água."},
        "Água congela quando o ambiente está **abaixo de 0 °C** (à pressão normal). Abrigo isolante existe para deixar o interior **mais quente** que o exterior.",
        [rec("artico", "correta"), rec("calor_latente", "dica"), rec("desc122", "analise", "Descomplica"), rec("pol122", "E", "Poliedro"), rec("qc122", "C", "QConcursos")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Mudanças de estado físico e calor latente de transformação", "Solidificação da água só abaixo de 0 °C"),
         cl(FIS, "O calor e os fenômenos térmicos", "Transferência de calor e equilíbrio térmico", "Isolamento térmico do iglu mantém o interior mais quente que o exterior")],
        "**Objetivo:** relacionar isolamento térmico, temperatura interna de um abrigo e condição de solidificação da água.\n\n**O que facilita:** a ideia de que o iglu \"esquenta\" por dentro é intuitiva.\n\n**O que dificulta:** o humor da tirinha cria a falsa ideia de que \"dentro de uma casa de gelo tudo congela\". A alternativa C mistura um fato verdadeiro (ar isolante) com uma conclusão errada.\n\n**Dados do INEP:** H23 (avaliar possibilidades de geração, uso ou transformação de energia em ambientes específicos, considerando implicações éticas, ambientais, sociais e/ou econômicas); dificuldade mediana (nota 602).",
        "Compare duas garrafas de água quente: uma enrolada em jornal (ou dentro de isopor) e outra exposta. Meça a temperatura depois de 30 minutos. Associe ao iglu: o isolante não \"produz\" calor, ele reduz a troca com o ambiente.",
        "Abrigos de neve ainda são usados por montanhistas e povos do Ártico em emergências; a mesma ideia de isolamento térmico orienta projetos de casas eficientes, que gastam menos energia com aquecimento ou refrigeração.",
        recp("artico", "calor_latente"),
        (DESC.format(s=DS[122]), POL.format(n=122), "https://www.qconcursos.com/questoes-do-enem/questoes/5ec4f078-d8")),
    "123": mc(
        "Duas substâncias de defesa das plantas são usadas como pesticidas naturais:\n- **composto 1**: um anel benzênico com –COOH e –OH ligado direto ao anel (é o ácido salicílico);\n- **composto 2**: um anel de cinco carbonos com C=O, uma cadeia com dupla ligação C=C e um grupo –CH₂–COOH (é o ácido jasmônico).\n\nA pergunta: qual função orgânica é **comum** aos dois?",
        "Liste os grupos de cada um:\n- **Composto 1:** **carboxila (–COOH)** → ácido carboxílico; –OH preso ao anel aromático → **fenol**.\n- **Composto 2:** C=O no anel, entre dois carbonos → **cetona**; C=C na cadeia → **alceno**; **–COOH** → ácido carboxílico.\n\nO único grupo que aparece nos **dois** é a carboxila: **ácido carboxílico**. Resposta **A**.",
        {"B": "A cetona (C=O entre dois carbonos) só aparece no composto 2.",
         "C": "A dupla C=C da cadeia (alceno) só aparece no composto 2. As \"duplas\" do anel benzênico do composto 1 fazem parte de um sistema aromático, que não é classificado como alceno.",
         "D": "Não há álcool em nenhum dos dois: no composto 1 o –OH está no anel aromático (fenol), e o –OH da carboxila pertence ao grupo –COOH.",
         "E": "Fenol só existe no composto 1 (–OH ligado direto ao anel aromático). O composto 2 não tem anel aromático."},
        "Ao procurar grupos funcionais, **não separe o –OH do –COOH**: a carboxila é um grupo só. Depois faça uma lista por composto e procure o que se repete.",
        [rec("acido_org", "correta"), rec("salicilico", "enunciado"), rec("fitormonio", "enunciado"), rec("desc123", "analise", "Descomplica"), rec("pol123", "E", "Poliedro")],
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Identificação de ácido carboxílico, fenol, cetona e alceno em pesticidas naturais"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Hormônios vegetais de defesa como pesticidas naturais")],
        "**Objetivo:** reconhecer funções orgânicas em estruturas reais e achar a comum.\n\n**O que facilita:** os dois compostos mostram o –COOH de forma clara.\n\n**O que dificulta:** o fenol do composto 1 chama atenção e o –OH da carboxila confunde quem separa os átomos do grupo (D e E).\n\n**Dados do INEP:** H24 (utilizar códigos e nomenclatura da química para caracterizar materiais, substâncias ou transformações químicas); dificuldade alta (nota 626).",
        "Projete as duas estruturas e peça que os alunos circulem os grupos com cores diferentes (uma cor por função). A carboxila aparece com a mesma cor nos dois. Conte que o composto 1 é \"parente\" da aspirina (ácido acetilsalicílico).",
        "O ácido salicílico e o ácido jasmônico são hormônios vegetais de defesa; pesquisas buscam usá-los (ou induzir sua produção) para reduzir o uso de agrotóxicos sintéticos.",
        recp("acido_org", "salicilico", "fitormonio"),
        (DESC.format(s=DS[123]), POL.format(n=123), APT)),
    "124": mc(
        "Três tipos de bactéria cresceram no **mesmo meio nutritivo**, em tubos de ensaio. O oxigênio do ar entra pela **boca do tubo**, então há mais O₂ em cima e quase nada no fundo. As bactérias (pontinhos) ficaram:\n- **tubo 1:** só no **topo**;\n- **tubo 2:** só no **fundo**;\n- **tubo 3:** **espalhadas** pelo tubo todo, com mais no topo.\n\nA pergunta: como classificar o metabolismo de cada uma?",
        "A posição mostra a relação de cada bactéria com o oxigênio:\n- **Tubo 1:** só cresce onde há O₂ → precisa dele → **aeróbio estrito**.\n- **Tubo 2:** só cresce longe do O₂ → o oxigênio a prejudica → **anaeróbio estrito**.\n- **Tubo 3:** cresce com e sem O₂ (mais em cima, onde a respiração aeróbica rende mais energia) → **anaeróbio facultativo**.\n\nSequência: aeróbio estrito, anaeróbio estrito, anaeróbio facultativo. Resposta **C**.",
        {"A": "Chama de facultativo a bactéria do tubo 1, que só cresce no topo, e inverte os tubos 2 e 3.",
         "B": "Chama de facultativo o tubo 1 e de aeróbio o tubo 2, cujas bactérias estão justamente onde não há oxigênio.",
         "D": "Inverte os tubos 1 e 2: a do topo (com O₂) seria anaeróbia e a do fundo, aeróbia.",
         "E": "Acerta o tubo 1, mas inverte 2 e 3: a bactéria do fundo não é facultativa (não cresce onde há O₂), e a espalhada não é anaeróbia estrita."},
        "Em tubo de cultura, **topo = oxigênio**. Só no topo → precisa de O₂; só no fundo → O₂ atrapalha; por todo o tubo → vive com ou sem.",
        [rec("aer_obrig", "correta"), rec("anaer_fac", "correta"), rec("anaerobiose", "D"), rec("desc124", "analise", "Descomplica"), rec("pol124", "A", "Poliedro")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Aeróbios estritos, anaeróbios estritos e facultativos em cultura bacteriana"),
         cl(BIO, "Identidade dos seres vivos", "Vírus, procariontes e eucariontes", "Relação das bactérias com o oxigênio")],
        "**Objetivo:** interpretar a distribuição de bactérias num tubo em função da disponibilidade de oxigênio.\n\n**O que facilita:** os três padrões são bem distintos.\n\n**O que dificulta:** é preciso saber que o O₂ entra por cima, e as alternativas misturam as mesmas três palavras em ordens diferentes, o que favorece trocas por desatenção.\n\n**Dados do INEP:** H15 (interpretar modelos e experimentos para explicar fenômenos ou processos biológicos em qualquer nível de organização dos sistemas biológicos); dificuldade mediana (nota 581).",
        "Peça que os alunos montem uma tabela \"onde cresce × o que isso diz sobre o O₂\" antes de olhar as alternativas. Depois relacione com exemplos: fermento de pão (levedura facultativa), bactéria do tétano (anaeróbia estrita, por isso o perigo de ferimentos profundos).",
        "O bacilo do tétano é anaeróbio estrito e se multiplica em ferimentos profundos e sem oxigênio; por isso a vacina antitetânica é indicada para quem se fere com objetos perfurantes.",
        recp("aer_obrig", "anaer_fac", "anaerobiose"),
        (DESC.format(s=DS[124]), POL.format(n=124), APT)),
    "125": mc(
        "Placas de saída de emergência **brilham no escuro** em amarelo-esverdeado depois de ficarem expostas à luz. O brilho vem do **sulfeto de zinco** (ZnS) com um pouco de prata ou cobre na superfície da placa.\n\nA pergunta: o que causa esse brilho?",
        "Quando a luz ambiente atinge a placa, os **elétrons** do material absorvem energia e passam para **níveis de energia mais altos** (ficam excitados). Na fosforescência, eles ficam \"presos\" um tempo nesses estados e vão voltando aos níveis de menor energia aos poucos. A cada volta, a energia é **emitida como luz** de uma cor determinada. É por isso que a placa continua brilhando depois que a luz se apaga.\n\nO brilho é consequência de **transições eletrônicas**. Resposta **C** (é o modelo atômico de Bohr na prática).",
        {"A": "Colisões entre átomos podem gerar calor, mas não explicam um brilho de cor definida que aparece depois da exposição à luz.",
         "B": "Átomos não têm \"cor\" própria que acenda no escuro; a cor da luz emitida depende da diferença de energia entre os níveis eletrônicos.",
         "D": "Reações nucleares envolvem o núcleo e liberariam radiação muito mais energética. A placa fosforescente comum não tem material radioativo.",
         "E": "Reflexão só devolve a luz que chega; no escuro não há luz para refletir, e a placa continua brilhando."},
        "Luz emitida com **cor característica** depois de um estímulo (luz, calor, eletricidade) = **elétrons voltando** para níveis de menor energia (salto quântico de Bohr).",
        [rec("fosforescencia", "correta"), rec("zns", "enunciado"), rec("luminescencia", "dica"), rec("desc125", "analise", "Descomplica")],
        [cl(QUI, "Transformações Químicas", "Natureza elétrica da matéria: Modelo Atômico de Thomson, Rutherford, Rutherford-Bohr", "Fosforescência explicada por transições eletrônicas (modelo de Bohr)"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Feixes e frentes de ondas", "Emissão de luz por materiais fosforescentes")],
        "**Objetivo:** explicar a emissão de luz de materiais fosforescentes pelo modelo de níveis de energia.\n\n**O que facilita:** é aplicação direta do modelo de Bohr, muito cobrado no ENEM (fogos de artifício, teste de chama, letreiros).\n\n**O que dificulta:** reflexão (E) atrai quem não percebe que a placa brilha no escuro; reação nuclear (D) atrai quem associa \"brilhar no escuro\" a radioatividade.\n\n**Dados do INEP:** H22 (compreender fenômenos decorrentes da interação entre a radiação e a matéria em suas manifestações em processos naturais ou tecnológicos, ou em suas implicações biológicas, sociais, econômicas ou ambientais); dificuldade mediana (nota 619).",
        "Ilumine um adesivo ou brinquedo que brilha no escuro com a lanterna do celular e apague a luz. Depois compare com fluorescência (marca-texto sob luz negra, que para de brilhar assim que a luz se apaga). Explique a diferença pelo tempo que o elétron fica excitado.",
        "Sinalizações fotoluminescentes de rota de fuga são exigidas pelas normas de segurança contra incêndio dos Corpos de Bombeiros; materiais mais modernos, como o aluminato de estrôncio, brilham por mais tempo que o sulfeto de zinco.",
        recp("fosforescencia", "zns", "luminescencia"),
        (DESC.format(s=DS[125]), APT)),
    "126": mc(
        "Algumas vacinas contra a covid-19 usam como antígeno principal a **proteína espícula (spike)** do coronavírus. É ela que se encaixa nos receptores das células humanas, como chave e fechadura, permitindo a entrada do vírus.\n\nA pergunta: nessas vacinas, o que essa proteína provoca no organismo?",
        "Na vacina, a proteína spike (ou a instrução para fabricá-la) é apresentada ao sistema imune **sem o vírus inteiro**. O organismo a reconhece como estranha (antígeno) e responde produzindo **anticorpos específicos** contra ela e células de **memória**. Se o vírus verdadeiro aparecer depois, os anticorpos se ligam à spike e impedem que ela se encaixe nas células. Resposta **A**.\n\nIsso é **imunização ativa**: o próprio corpo produz a defesa.",
        {"B": "Imunidade **passiva** é receber anticorpos prontos (soro, leite materno). A vacina gera imunidade **ativa**, porque o organismo fabrica seus anticorpos.",
         "C": "A memória imunológica vem da multiplicação e diferenciação de linfócitos, não de alteração do genoma da pessoa. A proteína spike não modifica o DNA.",
         "D": "A proteína da vacina não neutraliza vírus diretamente; quem faz isso são os anticorpos que o corpo produz em resposta a ela.",
         "E": "A vacina não muda os receptores das células humanas. A proteção vem dos anticorpos que bloqueiam a \"chave\" (spike), não da troca da \"fechadura\"."},
        "Vacina = **antígeno** apresentado ao corpo → **anticorpos específicos + memória** (imunidade ativa). Soro = anticorpos prontos (imunidade passiva).",
        [rec("vacina", "correta"), rec("sistema_imune", "dica"), rec("vacina_rna", "C"), rec("desc126", "analise", "Descomplica"), rec("pol126", "B", "Poliedro")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Antígenos e anticorpos", "Proteína spike como antígeno vacinal e produção de anticorpos específicos"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Vacinas contra a covid-19 e imunização ativa")],
        "**Objetivo:** explicar a ação de um antígeno vacinal.\n\n**O que facilita:** o conceito de vacina é muito trabalhado desde a pandemia.\n\n**O que dificulta:** a alternativa C mistura memória imunológica (verdadeira) com alteração genômica (falsa), aproveitando o medo de que vacinas de RNA mudem o DNA. B troca ativa por passiva.\n\n**Dados do INEP:** H11 (reconhecer benefícios, limitações e aspectos éticos da biotecnologia, considerando estruturas e processos biológicos envolvidos em produtos biotecnológicos); dificuldade alta (nota 678).",
        "Monte o modelo chave-fechadura com massinha: a spike é a chave, o receptor é a fechadura, e o anticorpo é um \"chiclete\" que gruda na chave e impede o encaixe. Use para desmontar a ideia de que a vacina altera as células da pessoa.",
        "As vacinas contra a covid-19 continuam no calendário do Programa Nacional de Imunizações para grupos prioritários, com doses atualizadas conforme as variantes do vírus.",
        recp("vacina", "sistema_imune", "vacina_rna"),
        (DESC.format(s=DS[126]), POL.format(n=126), APT)),
    "127": mc(
        "Duas barras metálicas com cargas opostas (A positiva, B negativa) ficam num recipiente com óleo. Farelo de milho jogado no óleo se alinha com o **campo elétrico** e desenha linhas retas e paralelas de A para B.\n\nA pergunta: se um **cilindro metálico oco** for colocado entre as barras, como ficam as linhas de campo?",
        "Um condutor dentro de um campo elétrico tem cargas livres que se **redistribuem na superfície** até que o campo **dentro** dele fique **nulo**. É a **blindagem eletrostática** (o princípio da gaiola de Faraday).\n\nConsequências para o desenho:\n- **dentro do cilindro: nenhuma linha** de campo;\n- fora, as linhas se **curvam** para chegar e sair da superfície do cilindro, sempre **perpendiculares** a ela;\n- o sentido continua de A (+) para B (−).\n\nO único esquema assim é o da alternativa **E**.",
        {"A": "Mostra as linhas atravessando o cilindro como se ele não existisse. Num condutor em equilíbrio, o campo interno é nulo.",
         "B": "Inverte o sentido das linhas (de B para A) e ainda as faz atravessar o cilindro. As linhas saem da carga positiva (A) e chegam à negativa (B).",
         "C": "Além de inverter o sentido, mostra linhas dentro do cilindro.",
         "D": "Mantém o sentido certo, mas desenha linhas cruzando por dentro do cilindro (e se cruzando entre si, o que linhas de campo nunca fazem)."},
        "Condutor em equilíbrio eletrostático: **campo nulo por dentro**, linhas **perpendiculares** à superfície por fora. Linhas de campo vão do **+** para o **−** e nunca se cruzam.",
        [rec("gaiola", "correta"), rec("blindagem", "analise"), rec("campo_eletrico", "dica"), rec("pol127", "correta", "Poliedro"), rec("aprova", "analise", "Aprova Total")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Blindagem", "Campo elétrico nulo no interior de um condutor oco (gaiola de Faraday)"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Linhas de campo", "Linhas de campo perpendiculares à superfície do condutor e sentido do + para o −")],
        "**Objetivo:** aplicar a blindagem eletrostática à forma das linhas de campo.\n\n**O que facilita:** as alternativas B e C saem pelo sentido invertido das linhas.\n\n**O que dificulta:** a imagem A (linhas passando intactas) parece \"natural\" para quem pensa que o metal oco não interfere; D atrai quem imagina o campo \"concentrado\" dentro do metal.\n\n**Fontes:** a página do Poliedro traz a resolução do caderno azul; não encontramos a página do Descomplica desta questão. A resolução foi refeita por dois caminhos (campo interno nulo e linhas perpendiculares à superfície), e os dois levam a E.\n\n**Dados do INEP:** H21 (utilizar leis físicas e (ou) químicas para interpretar processos naturais ou tecnológicos inseridos no contexto da termodinâmica e(ou) do eletromagnetismo); dificuldade mediana (nota 590).",
        "Embrulhe um celular em papel-alumínio (fechado por todos os lados) e ligue para ele: em muitos casos a ligação não completa. Explique que a blindagem para ondas de rádio funciona pelo mesmo princípio do cilindro da questão.",
        "Carros e aviões protegem os ocupantes de raios porque a carroceria metálica funciona como gaiola de Faraday; cabos blindados de rede e de áudio usam a mesma ideia contra interferências.",
        recp("gaiola", "blindagem", "campo_eletrico"),
        (POL.format(n=127), APT)),
    "128": mc(
        "Uma placa solar coberta por uma camada fina de **grafeno** também gera eletricidade **com chuva**. A água da chuva tem íons dissolvidos: cátions (A^m+) e ânions (B^n−). Na figura, os **cátions** ficam junto à superfície do grafeno, onde se acumulam **elétrons**; aparece uma região de **alto potencial** (lado da água) e outra de **baixo potencial** (lado do grafeno).\n\nA pergunta: como o grafeno produz eletricidade nos dias de chuva?",
        "Os cátions da água são atraídos pelos elétrons livres do grafeno, e os dois ficam lado a lado, como as placas de um capacitor: uma camada de carga positiva (cátions) e uma de carga negativa (elétrons). Essa separação de cargas cria uma **diferença de potencial**, indicada no esquema (alto e baixo potencial). Uma diferença de potencial é o que faz os elétrons se moverem num circuito, gerando corrente. Resposta **E**.",
        {"A": "Oxidar um cátion seria retirar elétrons dele. O esquema mostra o contrário: o grafeno tem elétrons em excesso que **atraem** os cátions; não há reação de oxidação descrita.",
         "B": "O grafeno não impede a água de passar; a geração depende justamente do **contato** da água com o grafeno.",
         "C": "Diminuir a energia de ativação é papel de catalisador. O texto não descreve o grafeno acelerando uma reação, e sim acumulando cargas.",
         "D": "Os íons não formam um material novo (compósito) com o grafeno; eles só se acumulam na superfície, atraídos eletricamente."},
        "Corrente elétrica precisa de **diferença de potencial**, e ddp aparece quando há **separação de cargas** (+ de um lado, − do outro). Procure no esquema onde estão as cargas positivas e negativas.",
        [rec("grafeno", "enunciado"), rec("canalsolar", "analise"), rec("ass128", "A", "Plataforma Assaad"), rec("desc128", "correta", "Descomplica"), rec("pol128", "C", "Poliedro")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Campo elétrico e potencial elétrico", "Diferença de potencial por separação de cargas entre íons da chuva e elétrons do grafeno"),
         cl(QUI, "Transformações Químicas e Energia", "Transformações químicas e energia elétrica", "Geração de eletricidade em interface grafeno/solução iônica")],
        "**Objetivo:** interpretar um esquema de separação de cargas e associá-lo à geração de diferença de potencial.\n\n**O que facilita:** a figura indica \"alto\" e \"baixo potencial elétrico\".\n\n**O que dificulta:** o vocabulário (pseudocapacitor, compósito) é estranho ao ensino médio, e a menção a cátions atrai a palavra \"oxida\" (A).\n\n**Observação:** no banco de questões, parte do texto do enunciado está só nas imagens (há uma frase cortada entre as figuras); a ficha foi feita pela imagem da prova.\n\n**Dados do INEP:** H23 (avaliar possibilidades de geração, uso ou transformação de energia em ambientes específicos, considerando implicações éticas, ambientais, sociais e/ou econômicas); dificuldade fácil (nota 544).",
        "Esfregue um balão no cabelo e aproxime de papel picado: a separação de cargas atrai os pedaços. Relacione com o esquema: cátions de um lado, elétrons do outro, e entre eles uma diferença de potencial capaz de mover cargas.",
        "A pesquisa citada (2016) propôs células solares que funcionam com sol e chuva; tecnologias com grafeno ainda estão em fase de pesquisa e não são vendidas em larga escala.",
        recp("grafeno"),
        (DESC.format(s=DS[128]), ASS.format(n=128), POL.format(n=128), "https://canalsolar.com.br/enem-energia-solar-questao-prova/")),
    "129": mc(
        "Uma cafeteira de **700 W** aquece **500 g** de água de **20 °C a 100 °C** em **3 minutos**. O estudante calcula o tempo que a cafeteira levaria **sem perdas** para avaliar a eficiência. Dado: 1 cal (4,2 J) eleva em 1 °C a temperatura de 1 g de água.\n\nA pergunta pedia a eficiência energética calculada pelo estudante.",
        "**Questão anulada.** O INEP anulou este item (129 do caderno azul; 124 do verde, 100 do cinza e 102 do amarelo, segundo a imprensa). Questão anulada não conta na nota de ninguém.\n\nO problema aparece quando se fazem as contas:\n- energia para aquecer a água: Q = 500 × 1 × 80 = 40.000 cal = **168.000 J**;\n- energia que a cafeteira fornece em 3 min: E = 700 × 180 = **126.000 J**.\n\nA água recebeu **mais** energia do que a cafeteira forneceu. Sem perdas, a cafeteira levaria 168.000 ÷ 700 = **240 s (4 min)**, mais do que os 3 min medidos. Isso daria eficiência de cerca de **133%**, ou exigiria uma potência de cerca de **933 W**, acima dos 700 W da cafeteira. Nenhum aparelho real tem eficiência acima de 100%: os dados violam a conservação da energia. Foi essa a inconsistência apontada por professores e sites de resolução, e nenhuma alternativa pode ser considerada correta.",
        {"A": "100% seria uma cafeteira sem perdas. Os dados do enunciado indicam mais que 100% (cerca de 133%), o que é impossível; por isso não há resposta correta.",
         "B": "75% é o que sai da razão invertida: 126.000 ÷ 168.000 = 0,75 (energia fornecida dividida pela energia usada para aquecer a água). Mas eficiência é energia útil ÷ energia fornecida, e essa conta, feita direito, dá 133%.",
         "C": "Não encontramos uma conta com os dados do enunciado que leve a 60%. Com os números dados, a razão correta é 133% e a invertida é 75%.",
         "D": "Não encontramos uma conta com os dados do enunciado que leve a 7,5%. O valor é dez vezes menor que a razão invertida (75%), mas não verificamos que erro produziria isso.",
         "E": "Não encontramos uma conta com os dados do enunciado que leve a 5,1%. Nenhum dos valores de eficiência possíveis com esses dados (133% ou, invertendo, 75%) é dessa ordem."},
        "Questão anulada também ensina: **eficiência = energia útil ÷ energia fornecida**, e nunca passa de 100%. Se a conta der mais que isso, desconfie dos dados.",
        [rec("estrat129", "correta", "Estratégia Vestibulares"), rec("dn129", "analise", "Diário do Nordeste"), rec("folhape129", "B", "Folha de Pernambuco"), rec("calor_esp", "dica"), rec("termodinamica", "analise"), rec("desc129", "enunciado", "Descomplica")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Capacidade calorífica e calor específico", "Calor sensível para aquecer água numa cafeteira (questão anulada)"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Eficiência energética de um aparelho elétrico (dados incompatíveis com a conservação da energia)")],
        "**Questão anulada.** O INEP anulou o item na divulgação do gabarito oficial. Segundo as reportagens consultadas (Estratégia Vestibulares, Diário do Nordeste, Folha de Pernambuco, Quero Bolsa), professores apontaram que os dados são fisicamente impossíveis: a energia necessária para aquecer a água (168.000 J) é maior que a energia fornecida pela cafeteira em 3 minutos (126.000 J), o que daria eficiência de cerca de 133%, ou potência real de cerca de 933 W, acima dos 700 W nominais. Não encontramos comunicado do INEP com a justificativa formal. Refizemos as contas em Python e elas confirmam esses números.\n\n**Uso didático:** é uma ótima questão para discutir conservação da energia e o hábito de conferir se um resultado faz sentido.\n\n**Dados do INEP:** H6 (relacionar informações para compreender manuais de instalação ou utilização de aparelhos, ou sistemas tecnológicos de uso comum); sem dados de dificuldade, por ter sido anulada.",
        "Use a questão como investigação: peça que os alunos calculem a energia da água e a energia da cafeteira e comparem. Quem perceber que \"sai mais energia do que entra\" explica para a turma por que isso é impossível. Depois, peça que corrijam o enunciado (por exemplo, trocando 3 min por 5 min) e recalculem a eficiência.",
        "A Etiqueta Nacional de Conservação de Energia (Inmetro) e o Selo Procel informam a eficiência de eletrodomésticos; nenhum valor de eficiência pode passar de 100%, e conferir se os números fazem sentido é uma habilidade útil para ler propagandas e reportagens.",
        recp("calor_esp", "maq_termica", "termodinamica", "estrat129", "dn129"),
        ("https://vestibulares.estrategia.com/portal/noticias/inep-anula-questao-de-fisica-enem-2024/", "https://vestibulares.estrategia.com/portal/noticias/enem-2024-questao-de-fisica-nao-tem-resposta-professores-pedem-anulacao/", "https://diariodonordeste.verdesmares.com.br/papo-carreira/enem-2024-questao-de-fisica-sobre-cafeteira-eletrica-pode-ser-anulada-entenda-1.3581520", "https://www.folhape.com.br/noticias/enem/371680/", "https://querobolsa.com.br/revista/questao-124-da-prova-verde-do-enem-2024-nao-tem-resposta", DESC.format(s=DS[129]))),
    "130": mc(
        "O diagrama P-V mostra o **ciclo de Otto** (motores a gasolina e a etanol), e um quadro descreve as etapas:\n- I (0→1): admissão da mistura ar-combustível;\n- II (1→2): compressão adiabática;\n- III (2→3): entrada de energia como calor da combustão;\n- IV (3→4): **expansão adiabática**;\n- V (4→1): liberação de calor;\n- VI (1→0): saída dos gases.\n\nA pergunta: em que etapa a energia térmica vira **energia útil** (trabalho)?",
        "Energia útil num motor é **trabalho mecânico**: o gás empurrando o pistão. Gás só realiza trabalho positivo quando **se expande** (o volume aumenta).\n\nNa etapa III, a combustão aumenta muito a pressão e a temperatura do gás, mas o volume não muda (a linha 2→3 é vertical): não há trabalho ainda. Na etapa **IV (3→4)**, esse gás quente e pressurizado **se expande**, empurra o pistão e transforma a energia térmica em trabalho. Resposta **C**.",
        {"A": "Na compressão (II) o volume diminui: o motor **gasta** trabalho para comprimir a mistura, não produz.",
         "B": "Na etapa III a energia química do combustível vira energia térmica (calor), mas, como o volume é constante, o gás ainda não realiza trabalho.",
         "D": "Na etapa V o motor **rejeita** calor (perda inevitável de toda máquina térmica); o volume não muda e não há trabalho.",
         "E": "Na etapa VI os gases queimados são expulsos; o pistão empurra o gás, o que não gera trabalho útil."},
        "Num diagrama P-V, **trabalho do gás** aparece quando o volume **aumenta** (expansão). Linha vertical (volume constante) = trabalho zero.",
        [rec("otto", "correta"), rec("maq_termica", "dica"), rec("ass130", "analise", "Plataforma Assaad"), rec("desc130", "B", "Descomplica"), rec("pol130", "correta", "Poliedro")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Máquinas térmicas", "Etapas do ciclo de Otto e realização de trabalho na expansão adiabática"),
         cl(FIS, "O calor e os fenômenos térmicos", "Leis da Termodinâmica", "Trabalho no diagrama P-V: só há trabalho com variação de volume")],
        "**Objetivo:** identificar, num ciclo termodinâmico real, a etapa em que o gás realiza trabalho.\n\n**O que facilita:** o quadro descreve cada etapa em palavras.\n\n**O que dificulta:** a etapa III fala em \"energia\" e \"combustão\", o que atrai quem confunde liberação de calor com produção de trabalho.\n\n**Dados do INEP:** H8 (identificar etapas em processos de obtenção, transformação, utilização ou reciclagem de recursos naturais, energéticos ou matérias-primas, considerando processos biológicos, químicos ou físicos neles envolvidos); dificuldade alta (nota 647).",
        "Use uma seringa sem agulha tampada: empurrar o êmbolo (compressão) exige esforço; soltar e deixar o ar empurrar (expansão) devolve trabalho. Depois mostre uma animação de motor de quatro tempos e relacione cada tempo às etapas do diagrama.",
        "Carros flex brasileiros usam motores de ciclo Otto; o rendimento desses motores costuma ficar bem abaixo de 50%, porque a etapa de rejeição de calor é inevitável, como diz a segunda lei da termodinâmica.",
        recp("otto", "maq_termica"),
        (DESC.format(s=DS[130]), ASS.format(n=130), POL.format(n=130))),
}

if __name__ == "__main__":
    salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2013, 2ª aplicação, 1º dia (caderno 3 branco): fichas das questões 41 a 50 (41-45 Ciências Humanas;
46-50 Ciências da Natureza).

Texto e figuras conferidos nas páginas 15-19 do PDF do INEP (Q46: gráfico de pontos, número de doentes por tempo
em horas, de 1 doente no início a 35 por volta de 34 h; Q49: desenho de duas garrafas, balão murcho com
bicarbonato e balão cheio de gás).
"""
from base import cl, mc, salvar
from r2013rea_D1_comum import BIO, FIL, FIS, HIS, PROVA, QUI, SOC, fontes, prof, recs, recsp, registrar

# Links vistos nos resultados do WebSearch (21/12/2026; Firecrawl sem créditos). Descomplica: "caderno cinza", com
# texto e numeração iguais aos do caderno 3 branco.
# Letra vista no resultado: Q41 E, Q42 B, Q43 E, Q44 E, Q46 C, Q47 D, Q48 B, Q49 A, Q50 B (todas iguais ao
# gabarito). Q45: o link apareceu num resultado de outra busca, sem a letra: sem_letra (resposta refeita aqui).
registrar("41", "o-baile-charme-uma-das-mais-conhecidas-manifestacoes-culturais-povo-carioca-fica-cadastrado-com/")
registrar("42", "vinda-da-familia-real-deslocou-definitivamente-o-eixo-da-vida-administrativa-da-colonia-para-o-rio/")
registrar("43", "o-termo-injusto-se-aplica-tanto-pessoas-que-infringem-lei-quanto-pessoas-ambiciosas-no-sent/")
registrar("44", "mas-sendo-minha-intencao-escrever-algo-de-util-para-quem-por-tal-se-interesse-pareceu-mais-conv/")
registrar("45", "o-servo-pertence-terra-e-rende-frutos-ao-dono-da-terra/", sem_letra=True)
registrar("46", "figura-representa-analise-grafica-de-um-estudo-acerca-da-dispersao-de-uma-doenca-transmitida-u/")
registrar("47", "fabricacao-de-cerveja-envolve-atuacao-de-enzimas-amilases-sobre-moleculas-de-amido-da-cevada/")
registrar("48", "o-trem-de-passageiros-da-estrada-de-ferro-vitoriaminas-efvm-que-circula-diariamente-entre-cidad/")
registrar("49", "transformacao-quimica-em-questao-e-representada-pela-equacao/")
registrar("50", "lobos-da-especie-canis-lycaon-leste-dos-estados-unidos-estao-intercruzando-com-coiotes-canis-l/")

PROD = "Características e transformações das estruturas produtivas"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
CSOC = "Sociologia: conceitos e temas (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
CFIL = "Filosofia: períodos e temas (complemento)"
QV = "Qualidade de vida das populações humanas"
DOENCAS = "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"

F = {
    "41": mc(
        "Notícia (Jornal do Brasil, 2013): o **Baile Charme**, uma das mais conhecidas manifestações culturais do povo carioca, foi cadastrado como bem cultural de natureza **imaterial** da cidade do Rio de Janeiro. O decreto o considera uma genuína invenção carioca e destaca a riqueza de sua origem na musicalidade africana, que abriga ritmos como o soul, o funk e o rhythm'n blues, de fonte norte-americana, e o choro, o samba e a bossa-nova, nascidos no Rio. O baile é cultuado principalmente na Zona Norte, em clubes, agremiações recreativas e espaços públicos como o Viaduto de Madureira.\n\nSegundo o texto, o cadastramento ocorreu porque essa manifestação cultural faz o quê?",
        "O texto destaca que o Baile Charme **mistura** heranças africanas, ritmos norte-americanos e criações cariocas, e acontece em clubes, agremiações e espaços públicos. Essa mistura de origens e de práticas é o que o torna um bem cultural: ele **representa uma diversidade de costumes populares**. Resposta **E**.",
        {"A": "O texto não usa o tamanho do público como motivo do cadastramento.",
         "B": "O texto cita a Zona Norte como lugar onde o baile acontece, não como motivo do registro.",
         "C": "O baile reúne vários gêneros musicais, mas o texto valoriza a mistura de origens e de costumes, não só a variedade de gêneros.",
         "D": "O texto não fala de camadas pobres nem de gosto por discos; fala da riqueza das origens."},
        "Quais origens o texto aponta para o Baile Charme? O que essa mistura diz sobre a cultura que ele representa?",
        recs("41"),
        [cl(SOC, DIV, "Cultura Material e imaterial", "Patrimônio imaterial e cultura popular urbana"),
         cl(SOC, CSOC, "Cultura, identidade e alteridade", "Diversidade cultural e trocas entre culturas")],
        prof("41",
             "relacionar o registro de um bem imaterial à diversidade de costumes populares que ele reúne.",
             "o texto enumera as várias origens do baile.",
             "a alternativa C é parcialmente verdadeira (há vários gêneros), e o aluno precisa notar que o texto valoriza algo mais amplo."),
        "Peça que os alunos pesquisem um bem imaterial registrado na própria cidade ou estado e expliquem por que ele foi reconhecido.",
        "O registro de festas, músicas e saberes populares como patrimônio imaterial segue sendo feito por cidades, estados e pelo Iphan.",
        recsp("41"),
        fontes("41")),
    "42": mc(
        "Texto de Boris Fausto (1995): a vinda da família real deslocou definitivamente o eixo da vida administrativa da Colônia para o Rio de Janeiro, mudando também a fisionomia da cidade. A presença da Corte alterou o acanhado cenário urbano da Colônia, mas a marca do **absolutismo** acompanharia a alteração.\n\nAs transformações no Rio de Janeiro causadas pela presença da Corte ficaram limitadas à superfície das estruturas sociais. Por quê?",
        "Com a Corte (a partir de 1808), o Rio ganhou comércio, imprensa, bancos, teatros e novos hábitos. Mas a base da sociedade continuou a mesma: o **trabalho escravo**. A modernização convivia com a escravidão, por isso as mudanças ficaram na superfície. Resposta **B**.",
        {"A": "A agricultura de exportação continuou sendo a atividade central; não houve um grande desenvolvimento industrial.",
         "C": "A abertura dos portos não impediu nem promoveu uma sociedade menos desigual; a desigualdade vinha da escravidão.",
         "D": "A Corte reforçou a monarquia; não houve um projeto separatista republicano liderado pelo Rio.",
         "E": "O texto não trata do letramento de mulatos e imigrantes."},
        "O que mudou na cidade com a chegada da Corte? E o que continuou igual na base da sociedade?",
        recs("42"),
        [cl(HIS, CHIS, "Brasil Colônia", "Período joanino no Rio de Janeiro"),
         cl(HIS, PROD, "Diferentes formas de organização da produção", "Modernização e permanência da escravidão")],
        prof("42",
             "reconhecer que a modernização do período joanino conviveu com a manutenção do trabalho escravo.",
             "a palavra \"superfície\" no comando indica que algo profundo não mudou.",
             "o texto não cita a escravidão; o aluno precisa trazê-la do conhecimento histórico."),
        "Mostre gravuras de Debret do Rio de Janeiro no início do século XIX e peça que os alunos identifiquem sinais de modernização e de escravidão.",
        "Os debates sobre a herança da escravidão na sociedade brasileira seguem presentes em políticas públicas e na pesquisa histórica.",
        recsp("42"),
        fontes("42")),
    "43": mc(
        "Texto de Aristóteles (*Ética a Nicômaco*): o termo **injusto** se aplica tanto às pessoas que infringem a lei quanto às ambiciosas (que querem **mais do que aquilo a que têm direito**) e iníquas; as cumpridoras da lei e as pessoas corretas serão justas. O justo é o que está conforme a lei, e o injusto é o ilegal e iníquo.\n\nSegundo Aristóteles, como se reconhece uma ação justa?",
        "Para Aristóteles, é injusto quem quer **mais do que lhe cabe**. O justo, então, é respeitar a medida do que cada um merece: **dar a cada um o que lhe é devido**. Resposta **E**.",
        {"A": "O texto liga a justiça à lei; ações desvinculadas da legalidade seriam injustas.",
         "B": "Buscar o benefício do maior número é a ideia do utilitarismo, uma teoria do século XIX.",
         "C": "Agir pelo interesse da própria classe seria querer mais do que o devido.",
         "D": "A ideia de progresso histórico é moderna; não aparece em Aristóteles."},
        "Segundo o texto, o que quer a pessoa ambiciosa? Então, o que faz a pessoa justa?",
        recs("43"),
        [cl(FIL, CFIL, "Ética e moral", "Justiça em Aristóteles"),
         cl(FIL, CFIL, "Filosofia antiga", "Ética a Nicômaco")],
        prof("43",
             "identificar a justiça aristotélica como dar a cada um o que lhe é devido.",
             "o texto define o injusto como quem quer mais do que tem direito.",
             "a alternativa B atrai quem associa justiça ao bem comum; o aluno precisa reconhecer o utilitarismo."),
        "Proponha situações do dia a dia da escola (divisão de tarefas, notas, lugares) e peça que os alunos decidam o que é dar a cada um o que é devido.",
        "Discussões sobre justiça na distribuição de recursos públicos e de oportunidades seguem presentes no debate político.",
        recsp("43"),
        fontes("43")),
    "44": mc(
        "Texto de Maquiavel (*O príncipe*): sendo minha intenção escrever algo útil, pareceu-me mais conveniente ir em busca da **verdade extraída dos fatos** e não da imaginação deles, pois muitos conceberam repúblicas e principados **jamais vistos** ou conhecidos como tendo realmente existido.\n\nO texto mostra a crítica de Maquiavel à filosofia política de Platão. O que há na filosofia de Platão que Maquiavel critica?",
        "Platão, na *República*, descreve uma **cidade ideal**, perfeita, inspirada no mundo das ideias. Maquiavel critica exatamente isso: quem imagina \"repúblicas jamais vistas\". Ele propõe estudar a política **como ela é**, a partir dos fatos. Resposta **E**.",
        {"A": "Fundamentar a política na bondade de Deus é próprio do pensamento medieval cristão, não de Platão.",
         "B": "Platão não descreve os acontecimentos de forma imparcial; ele propõe um modelo ideal.",
         "C": "Platão criticava os sofistas e a oratória usada para convencer; não a defendia.",
         "D": "Investigar as constituições de Atenas pelo método indutivo é mais próximo de Aristóteles."},
        "Que tipo de república Maquiavel diz que muitos imaginaram? Que obra de Platão descreve uma cidade perfeita?",
        recs("44"),
        [cl(FIL, CFIL, "Filosofia política", "Realismo político de Maquiavel"),
         cl(FIL, CFIL, "Filosofia antiga", "Cidade ideal na República de Platão")],
        prof("44",
             "identificar a crítica de Maquiavel ao idealismo político de Platão.",
             "a expressão \"repúblicas jamais vistas\" aponta para a cidade ideal.",
             "o aluno precisa diferenciar Platão de Aristóteles, dos sofistas e do pensamento medieval."),
        "Compare com a turma um trecho de *A República* e um de *O príncipe*: um descreve como a política deveria ser; o outro, como ela é.",
        "A tensão entre ideais e práticas reais da política segue presente na avaliação de governos e campanhas.",
        recsp("44"),
        fontes("44")),
    "45": mc(
        "Texto de Karl Marx: o **servo** pertence à terra e rende frutos ao dono da terra. O **operário urbano livre**, ao contrário, vende-se a si mesmo, e por partes: vende em leilão 8, 10, 12, 15 horas de sua vida, dia após dia, a quem pagar melhor, ao proprietário das matérias-primas, dos instrumentos de trabalho e dos meios de subsistência, isto é, ao **capitalista**.\n\nO texto indica que o capitalismo transformou os espaços urbanos e rurais por causa de mudanças ligadas a quê?",
        "O texto compara o servo, preso à terra no feudalismo, com o **operário urbano**, que vende suas horas de trabalho ao capitalista em troca de salário. Com o capitalismo, as **zonas urbanas se desenvolveram** e surgiram **novas relações de trabalho**: o trabalho assalariado. Resposta **C**.",
        {"A": "A servidão é a relação anterior ao capitalismo; o texto a usa como contraste.",
         "B": "O capitalismo levou pessoas do campo para as cidades, e não as fixou no meio rural.",
         "D": "O crescimento das cidades veio com o trabalho assalariado, não com a servidão.",
         "E": "A produção urbana capitalista se baseia no trabalho assalariado, não em relações servis."},
        "Onde vive e trabalha o servo? E o operário? Como cada um é ligado a quem o explora?",
        recs("45"),
        [cl(SOC, CSOC, "Trabalho e sociedade", "Trabalho servil e trabalho assalariado em Marx"),
         cl(HIS, PROD, "Diferentes formas de organização da produção", "Transição do feudalismo ao capitalismo")],
        prof("45",
             "relacionar o capitalismo ao crescimento urbano e ao trabalho assalariado, em contraste com a servidão.",
             "o texto opõe com clareza o servo ao operário urbano livre.",
             "as alternativas D e E misturam cidade com servidão; o aluno precisa notar que a servidão é o termo de contraste."),
        "Monte com a turma um quadro comparando servo e operário: onde trabalha, a quem está ligado, como é pago.",
        "Jornadas longas e formas de trabalho por plataformas digitais seguem em debate na discussão sobre direitos trabalhistas.",
        recsp("45"),
        fontes("45")),
    "46": mc(
        "Gráfico de um estudo sobre a dispersão de uma doença num grupo de pessoas que compartilhou o mesmo ambiente de trabalho. O eixo vertical mostra o **número de doentes** (de 0 a 35) e o horizontal, o **tempo em horas** (de 0 a 40). No início há **1 doente**; por volta de 5 h, 2 doentes; a partir de cerca de 10 h o número sobe rapidamente, passa de 20 perto de 18 h e chega a 35 perto de 34 h.\n\nDe acordo com o padrão do gráfico, como ocorreu a transmissão da doença?",
        "O gráfico começa com **um único doente** e, depois, o número de casos **cresce aos poucos e depois rapidamente**, ao longo de horas. Isso indica que a doença passou **de pessoa para pessoa**, a partir de alguém infectado. Num ambiente fechado de trabalho, a forma mais provável é a **transmissão pelo ar**. Resposta **C**.",
        {"A": "Água contaminada de uma mesma fonte faria muitas pessoas adoecerem quase ao mesmo tempo, sem começar por um único doente.",
         "B": "Alimentos estragados de uma mesma fonte também causariam muitos casos de uma vez, logo após a refeição.",
         "D": "Insetos vetores dependem de um ciclo no inseto; a transmissão não seria tão rápida, em poucas horas, num ambiente de trabalho.",
         "E": "Objetos contaminados poderiam espalhar a doença, mas o padrão de um caso inicial seguido de muitos casos em poucas horas combina mais com a transmissão pelo ar."},
        "Quantos doentes havia no início? Como o número de doentes muda com o tempo? O que isso diz sobre de onde veio a doença?",
        recs("46"),
        [cl(BIO, QV, DOENCAS, "Formas de transmissão de doenças infecciosas"),
         cl(BIO, "Ecologia e ciências ambientais", "Dinâmica de populações", "Leitura de gráfico de propagação de casos")],
        prof("46",
             "interpretar a curva de casos para identificar a transmissão de pessoa para pessoa, pelo ar.",
             "o gráfico mostra claramente um único caso inicial seguido de crescimento.",
             "o aluno precisa saber que uma fonte comum (água, comida) produziria muitos casos quase ao mesmo tempo."),
        "Simule com a turma a transmissão de pessoa para pessoa (cada \"doente\" contagia um colega por rodada) e faça o gráfico dos casos.",
        "A transmissão de doenças respiratórias em ambientes fechados reforça a importância da ventilação dos ambientes.",
        recsp("46"),
        fontes("46")),
    "47": mc(
        "Texto de A. D. Panek (Ciência Hoje, 2011): a fabricação de cerveja envolve a ação de **enzimas amilases** sobre o amido da cevada. A cerca de 65 °C, o amido vira maltose e glicose. O caldo (mosto) é **fervido para inativar as enzimas**. Depois do resfriamento e da filtração, adicionam-se o lúpulo e a **levedura** para que ocorra a **fermentação**. A cerveja amadurece de 4 a 40 dias e é engarrafada e **pasteurizada**.\n\nEntre as etapas descritas, em qual ocorre atividade biológica?",
        "Atividade biológica é aquela feita por **seres vivos**. As leveduras são fungos vivos que, na **fermentação**, consomem a **maltose e a glicose** e produzem álcool e gás carbônico. As outras etapas são processos físicos (filtrar, resfriar, aquecer). Resposta **D**.",
        {"A": "A filtração é um processo físico de separação; não envolve ser vivo.",
         "B": "O resfriamento é um processo físico, de troca de calor.",
         "C": "A pasteurização usa calor para eliminar microrganismos; ela interrompe a atividade biológica.",
         "E": "Aquecer para inativar as enzimas interrompe a ação delas; é uma etapa física."},
        "Em qual etapa entra um ser vivo? O que a levedura faz com os açúcares?",
        recs("47"),
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Fermentação alcoólica pelas leveduras"),
         cl(QUI, "Compostos de Carbono", "Fermentação", "Produção de bebidas fermentadas")],
        prof("47",
             "identificar a fermentação feita pelas leveduras como a etapa com atividade biológica.",
             "o texto cita a levedura e a fermentação.",
             "a ação das enzimas também é biológica na origem, e o aluno pode se confundir com a alternativa E, que descreve a inativação delas."),
        "Faça com a turma o experimento de fermento biológico com açúcar e água morna numa garrafa com balão e compare com uma garrafa sem fermento.",
        "Leveduras são usadas na produção de pães, bebidas e biocombustíveis como o etanol.",
        recsp("47"),
        fontes("47")),
    "48": mc(
        "O trem de passageiros da Estrada de Ferro Vitória-Minas, entre Cariacica (ES) e Belo Horizonte (MG), passou a usar frenagem eletrônica. Antes, era preciso começar a frear cerca de **400 m** antes da estação; agora, **250 m**.\n\nConsiderando uma velocidade de **72 km/h**, qual é o módulo da diferença entre as acelerações de frenagem depois e antes da nova tecnologia?",
        "Primeiro, converta a velocidade: 72 km/h ÷ 3,6 = **20 m/s**. O trem para (velocidade final 0). Pela equação de Torricelli, 0 = v² − 2·a·d, então **a = v² / (2d)**.\n\n- Antes: a = 400 / (2 × 400) = **0,5 m/s²**.\n- Depois: a = 400 / (2 × 250) = **0,8 m/s²**.\n\nDiferença: 0,8 − 0,5 = **0,30 m/s²**. Resposta **B**.",
        {"A": "Não corresponde à diferença calculada; pode vir de erro na conversão de unidades.",
         "C": "Não corresponde a nenhuma das duas acelerações nem à diferença entre elas.",
         "D": "Valor maior que as duas acelerações; vem de erro na equação (por exemplo, esquecer o fator 2).",
         "E": "Pode vir de usar 72 sem converter para m/s, o que dá acelerações muito maiores."},
        "Qual é a velocidade em m/s? Que equação liga velocidade, aceleração e distância sem usar o tempo?",
        recs("48"),
        [cl(FIS, MOV, "Casos especiais de movimentos e suas regularidades observáveis", "Movimento uniformemente variado: equação de Torricelli"),
         cl(FIS, MOV, "Grandezas fundamentais da mecânica: tempo, espaço, velocidade e aceleração", "Conversão de km/h para m/s")],
        prof("48",
             "calcular acelerações de frenagem com a equação de Torricelli e comparar os resultados.",
             "os dados são poucos e diretos.",
             "o aluno precisa converter km/h para m/s e escolher a equação que não usa o tempo."),
        "Peça que os alunos calculem a distância de frenagem de um carro a 36, 72 e 108 km/h com a mesma aceleração e discutam o efeito da velocidade.",
        "A distância de frenagem cresce muito com a velocidade, o que justifica limites de velocidade em vias urbanas.",
        recsp("48"),
        fontes("48")),
    "49": mc(
        "Figura: à esquerda, uma garrafa com **vinagre** e, preso ao gargalo, um balão de festa murcho com **bicarbonato de sódio** dentro. À direita, a mesma garrafa com o balão **cheio de gás**, depois que o bicarbonato caiu no vinagre.\n\nQual equação representa a transformação química?",
        "O vinagre contém **ácido acético** (CH₃COOH), e o bicarbonato de sódio (NaHCO₃) é uma substância básica. Eles reagem formando acetato de sódio (Na⁺ e CH₃COO⁻), **água** e **gás carbônico (CO₂)**. É o CO₂ que enche o balão:\n\nCH₃COOH + NaHCO₃ → Na⁺ + CH₃COO⁻ + **CO₂** + H₂O\n\nResposta **A**.",
        {"B": "A reação não produz gás oxigênio (O₂); o gás liberado é o carbônico.",
         "C": "Sem nenhum gás entre os produtos, o balão não encheria; além disso, o carbono do bicarbonato desaparece da equação.",
         "D": "NaCO₂⁺ não é um íon formado nessa reação, e não há gás para encher o balão.",
         "E": "A reação não produz gás hidrogênio (H₂); ele se forma, por exemplo, na reação de ácidos com metais."},
        "O balão encheu: então um dos produtos é um gás. Qual gás pode se formar a partir de um carbonato?",
        recs("49"),
        [cl(QUI, "Transformações Químicas", "Evidências de transformações químicas", "Liberação de gás na reação do vinagre com bicarbonato"),
         cl(QUI, "Água", "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Reação de ácido com bicarbonato")],
        prof("49",
             "representar com uma equação a reação entre ácido acético e bicarbonato, com liberação de CO₂.",
             "a figura mostra que um gás é produzido, o que elimina C e D.",
             "o aluno precisa saber qual gás se forma; B e E trazem outros gases."),
        "Faça o experimento do balão com vinagre e bicarbonato e teste o gás com uma vela acesa (o CO₂ apaga a chama).",
        "O bicarbonato de sódio é usado em fermentos químicos de bolo, que liberam CO₂ e fazem a massa crescer.",
        recsp("49"),
        fontes("49")),
    "50": mc(
        "Texto (Scientific American Brasil, 2011): lobos da espécie *Canis lycaon*, do leste dos Estados Unidos, estão cruzando com coiotes (*Canis latrans*). Indivíduos da borda oeste da área de *C. lycaon* também estão acasalando com lobos cinzentos (*Canis lupus*). **Todos esses cruzamentos têm gerado descendentes férteis.**\n\nEsses animais foram classificados como espécies distintas no século XVIII. Pelo conceito biológico de espécie, proposto por Ernst Mayr em 1942, essa classificação não se confirma. Por quê?",
        "Pelo conceito biológico de espécie, indivíduos da **mesma espécie** se cruzam na natureza e geram **descendentes férteis**. Como as três populações cruzam entre si e têm filhotes férteis, há **troca de genes** entre elas: o **fluxo gênico entre as três populações é mantido**. Por esse conceito, elas não seriam espécies separadas. Resposta **B**.",
        {"A": "A semelhança de forma é o critério morfológico, não o conceito biológico de Mayr.",
         "C": "Nichos parecidos não definem espécie; espécies diferentes podem ter nichos semelhantes.",
         "D": "Todas as espécies têm ancestrais em comum em algum ponto; isso não define a mesma espécie.",
         "E": "Pertencer ao mesmo gênero significa, justamente, poder ser de espécies diferentes."},
        "O que o conceito biológico de espécie exige: aparência parecida ou cruzamento com filhotes férteis? O que o texto diz sobre os filhotes?",
        recs("50"),
        [cl(BIO, "Origem e evolução da vida", "Teoria sintética da evolução", "Conceito biológico de espécie e fluxo gênico"),
         cl(BIO, "Identidade dos seres vivos", "Sistemática e as grandes linhas da evolução dos seres vivos", "Critérios de classificação de espécies")],
        prof("50",
             "aplicar o conceito biológico de espécie: populações com fluxo gênico e descendentes férteis.",
             "o texto diz que os cruzamentos geram descendentes férteis.",
             "as alternativas A, C, D e E trazem fatos verdadeiros, mas que não definem espécie pelo conceito de Mayr."),
        "Compare com a turma o caso dos lobos e coiotes com o da mula (cruzamento de égua com jumento, que gera descendente estéril).",
        "Estudos de DNA seguem revendo a classificação de espécies de animais que antes eram separadas só pela aparência.",
        recsp("50"),
        fontes("50")),
}

salvar(PROVA, F)

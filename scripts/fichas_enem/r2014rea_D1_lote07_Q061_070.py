#!/usr/bin/env python3
"""ENEM 2014, 2ª aplicação, 1º dia (caderno 3): fichas das questões 61 a 70 (Natureza)."""
from base import cl, mc, salvar
from r2014rea_D1_comum import BIO, FIS, PROVA, QUI, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
registrar("61", "ao-se-caracterizarem-os-aspectos-ambientais-setor-sucroalcooleiro-e-preciso-analisar/", AS + "27393")
registrar("62", "os-corais-funcionam-como-termometros-capazes-de-indicar-mudando-de-coloracao-pequenas-alteracoes/", AS + "27397")
registrar("63", "em-um-caso-de-anemia-quantidade-de-sulfato-de-ferroii-feso4-massa-molar-igual-152-gmol/", AS + "27399")
registrar("64", "estranha-neve-espuma-espuma-apenas-que-o-vento-espalha-bolha-em-baile-no-ar-vinda-tiete/", AS + "27403")
registrar("65", "ao-assistir-uma-apresentacao-musical-um-musico-que-estava-na-plateia-percebeu-que-conseguia-ouvir/", AS + "27408")
registrar("66", "o-alcool-comercial-solucao-de-etanol-e-vendido-na-concentracao-de-96-em-volume/", AS + "27411")
registrar("67", "na-antiguidade-algumas-pessoas-acreditavam-que-no-lancamento-obliquo-de-um-objeto-resultante/", AS + "27417",
          AG + "fisica/cinematica-3/10-enem-2014-ppl-na-antiguidade-algumas-pessoas-acreditavam-que-no-lancamento-obliquo-de-um-objeto-a-r.php")
registrar("68", "antes-de-tecnicas-modernas-de-determinacao-de-paternidade-por-exame-de-dna-o-sistema/", AS + "27421")
registrar("69", "o-movimento-pelo-saneamento-brasil-desencadeado-durante-primeira-republica/", AS + "27427")
registrar("70", "agua-dura-e-aquela-que-contem-concentracoes-relativamente-altas-de-ions-ca2-e-mg2-dissolvidos/", AS + "27431")

SEMORIGEM = "Não identificamos a conta que leva a esse valor com os dados do enunciado."
ONDAS = "Oscilações, ondas, óptica e radiação"
MOV = "O movimento, o equilíbrio e a descoberta de leis físicas"
AGUA = "Água"
QAMB = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
ECO = "Ecologia e ciências ambientais"
HER = "Hereditariedade e diversidade da vida"
QV = "Qualidade de vida das populações humanas"
PROB = "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar"
DOENCAS = "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia"

F = {
    "61": mc(
        "Texto: ao estudar os aspectos ambientais do setor **sucroalcooleiro** (açúcar e álcool), é preciso analisar dois setores: o **agrícola** (as atividades na área plantada com cana) e o **industrial** (a fabricação de açúcar e álcool na usina).\n\nA pergunta: qual impacto ambiental é causado pelo setor **industrial**?",
        "A pergunta separa o que acontece **no campo** do que acontece **na usina**. Compactação do solo, assoreamento, desmatamento e queima da cana são impactos do plantio e da colheita. Na usina, a fabricação gera **resíduos poluidores**, como a vinhaça (ou vinhoto), as águas de lavagem da cana e os gases das caldeiras. Resposta **E**.",
        {"A": "A compactação do solo vem das máquinas agrícolas na lavoura: é impacto do setor agrícola.",
         "B": "O assoreamento dos rios vem da erosão do solo descoberto na área plantada: setor agrícola.",
         "C": "O desmatamento acontece para abrir área de plantio: setor agrícola.",
         "D": "A queima da cana é feita no campo, antes da colheita manual: setor agrícola."},
        "Para cada alternativa, pergunte: isso acontece na lavoura ou dentro da usina?",
        recs("61"),
        [cl(BIO, ECO, PROB, "Impactos ambientais da indústria sucroalcooleira"),
         cl(QUI, QAMB, "Aspectos científico-tecnológicos, socioeconômicos e ambientais associados à obtenção ou produção de substâncias químicas", "Resíduos da produção de açúcar e etanol")],
        prof("61",
             "distinguir os impactos do setor industrial dos impactos do setor agrícola na produção de açúcar e álcool.",
             "o próprio texto define os dois setores, e só uma alternativa fala de algo que ocorre na fábrica.",
             "D atrai quem associa a queima da cana à usina, mas ela é feita no canavial."),
        "Peça que a turma divida o quadro em \"lavoura\" e \"usina\" e distribua as cinco alternativas entre as duas colunas.",
        "A vinhaça, principal resíduo da produção de etanol, é hoje aplicada na própria lavoura como adubo (fertirrigação), o que exige controle para não contaminar solo e água.",
        recsp("61"),
        fontes("61")),
    "62": mc(
        "Texto da revista *Superinteressante*: os corais mudam de cor com pequenas alterações na temperatura da água e estão **ficando brancos**. O clareamento ocorre pela perda das **zooxantelas**, algas minúsculas que vivem dentro dos tecidos dos corais numa relação de **mutualismo**.\n\nA pergunta: com o desequilíbrio dessa relação, os pólipos dos corais passam a ter dificuldade em quê?",
        "As zooxantelas fazem **fotossíntese** e repassam aos pólipos parte dos açúcares e outros compostos orgânicos que produzem. Em troca, recebem abrigo e o gás carbônico e os resíduos do coral. Sem as algas, o coral perde sua principal fonte de alimento e tem dificuldade em **adquirir nutrientes derivados da fotossíntese**. Resposta **E**.",
        {"A": "Quem produz o alimento por fotossíntese são as algas; o pólipo é um animal e não faz fotossíntese.",
         "B": "Os compostos nitrogenados não são o que as zooxantelas fornecem de principal; o coral também os obtém capturando plâncton.",
         "C": "O texto não liga a perda das algas à reprodução sexuada.",
         "D": "O pólipo absorve oxigênio da água por conta própria; essa não é a função das algas na relação."},
        "O que as algas sabem fazer que o pólipo, um animal, não sabe? O que elas produzem com isso?",
        recs("62"),
        [cl(BIO, ECO, "Interações entre os seres vivos", "Mutualismo entre corais e zooxantelas"),
         cl(BIO, ECO, PROB, "Branqueamento de corais e aquecimento dos oceanos")],
        prof("62",
             "relacionar o mutualismo entre corais e zooxantelas ao fornecimento de produtos da fotossíntese.",
             "o texto diz que as algas vivem dentro dos tecidos do coral numa relação de benefício mútuo.",
             "A atrai quem esquece que o pólipo é animal e não produz o próprio alimento."),
        "Mostre fotos de um recife saudável e de um recife branqueado e peça que a turma explique a diferença usando a palavra \"mutualismo\".",
        "Ondas de calor marinhas causaram eventos de branqueamento em massa em recifes do mundo inteiro, inclusive no litoral do Nordeste brasileiro.",
        recsp("62"),
        fontes("62")),
    "63": mc(
        "Num caso de anemia, a dose recomendada de **sulfato de ferro(II)** (FeSO₄, massa molar **152 g/mol**) foi de **300 mg/dia**; acima disso, o intestino não absorve o excesso. Quadro com a concentração de FeSO₄ (mol/L) em cinco frascos: 1 → 0,02; 2 → 0,20; 3 → 0,30; 4 → 1,97; 5 → 5,01.\n\nA pergunta: tomando **uma colher (10 mL) por dia**, qual frasco tem a concentração mais próxima da recomendada?",
        "1) Quantidade de FeSO₄ em 300 mg: 0,300 g ÷ 152 g/mol ≈ **0,00197 mol**.\n2) Essa quantidade precisa estar em 10 mL = **0,010 L**.\n3) Concentração: 0,00197 ÷ 0,010 ≈ **0,197 mol/L ≈ 0,20 mol/L**, que é o frasco **2**. Resposta **B**.",
        {"A": "0,02 mol/L sai de dividir a quantidade por 0,1 L (100 mL) em vez de 0,010 L.",
         "C": "0,30 mol/L repete o número 300 (de 300 mg) sem fazer a conversão para mol/L.",
         "D": "1,97 mol/L sai de dividir a quantidade por 0,001 L (1 mL) em vez de 0,010 L.",
         "E": SEMORIGEM},
        "Converta 300 mg em mol usando a massa molar. Depois, divida pelo volume da colher, em litros.",
        recs("63"),
        [cl(QUI, AGUA, "Concentração das soluções", "Concentração em mol/L de suplemento de ferro"),
         cl(QUI, QAMB, "Química na agricultura e na saúde", "Sulfato ferroso no tratamento da anemia")],
        prof("63",
             "calcular a concentração em mol/L que fornece a dose diária recomendada em 10 mL.",
             "a conta tem só dois passos (massa → mol → mol/L).",
             "a conversão de mL para L e de mg para g é onde surgem as alternativas erradas, e C atrai quem compara 0,30 com 300 mg sem converter."),
        "Peça que a turma refaça a conta para outra colher (5 mL) e veja como a concentração necessária muda.",
        "O sulfato ferroso é distribuído pelo SUS para gestantes e crianças, e a anemia por falta de ferro segue entre as carências nutricionais mais comuns no Brasil.",
        recsp("63"),
        fontes("63")),
    "64": mc(
        "Poema de Carlos Drummond de Andrade: \"Estranha neve: / espuma, espuma apenas / que o vento espalha, bolha em baile no ar, / vinda do Tietê alvoroçado ao abrir de comportas, / espuma de **dodecilbenzeno** irredutível, / emergindo das águas profanadas do rio-bandeirante, / hoje rio-despejo / de mil imundícies do progresso.\"\n\nA pergunta: a que o autor faz referência?",
        "A \"neve\" do poema é **espuma** de **dodecilbenzeno**, composto usado na fabricação de **detergentes sintéticos** (o sulfonato de dodecilbenzeno). Despejados no rio com o esgoto, esses detergentes formam espuma quando a água é agitada, como na abertura das comportas. O poema fala da **presença de detergentes sintéticos como poluentes das águas**. Resposta **D**.",
        {"A": "O poema não fala de inundações nem de doenças.",
         "B": "O poema trata da espuma na superfície do rio, não do lençol freático.",
         "C": "O poema não menciona enchentes nem impermeabilização do solo.",
         "E": "A morte de fauna e flora não aparece no texto; o foco é a espuma de detergente."},
        "Qual palavra técnica aparece no poema? Em que produto de limpeza essa substância é usada?",
        recs("64"),
        [cl(QUI, QAMB, "Poluição e tratamento de água", "Detergentes sintéticos e espuma no rio Tietê"),
         cl(BIO, ECO, PROB, "Poluição dos rios urbanos por esgoto")],
        prof("64",
             "reconhecer no poema a referência à poluição da água por detergentes sintéticos.",
             "o nome do composto (dodecilbenzeno) e a imagem da espuma apontam para o detergente.",
             "B e E falam de poluição em geral e atraem quem não identifica o composto citado."),
        "Leia o poema em voz alta com a turma e peça que sublinhem cada palavra ligada a poluição; depois, discuta por que o detergente faz espuma.",
        "A espuma no Tietê, em Pirapora do Bom Jesus (SP), ainda aparece com frequência e é causada principalmente por esgoto sem tratamento.",
        recsp("64"),
        fontes("64")),
    "65": mc(
        "Num show, um músico na plateia ouvia quase perfeitamente o som da banda, mas perdia um pouco a nitidez das **notas mais agudas**. Havia muitas pessoas altas à sua frente, bloqueando a visão do palco e dos alto-falantes. Velocidade do som: **340 m/s**; frequências das notas: cerca de **20 Hz a 4 000 Hz**.\n\nA pergunta: que fenômeno ondulatório é o principal responsável por essa diferença?",
        "O som consegue **contornar obstáculos**: isso é a **difração**. Ela é forte quando o comprimento de onda é parecido ou maior que o obstáculo. Com λ = v/f:\n- som grave (20 Hz): λ = 340 ÷ 20 = **17 m**, muito maior que uma pessoa, contorna fácil;\n- som agudo (4 000 Hz): λ = 340 ÷ 4 000 ≈ **0,085 m** (8,5 cm), menor que uma pessoa, contorna mal.\nPor isso os agudos chegam mais fracos. Resposta **A**.",
        {"B": "A reflexão faz o som voltar (como o eco); não explica o som que dá a volta nas pessoas e chega ao músico.",
         "C": "A refração é a mudança de direção ao passar de um meio para outro; aqui o som está sempre no ar.",
         "D": "A atenuação (perda de intensidade com a distância) não depende de haver pessoas na frente.",
         "E": "A interferência é a soma de ondas que se encontram; não é o que explica o efeito dos obstáculos."},
        "Calcule o comprimento de onda das notas mais graves e das mais agudas e compare com o tamanho de uma pessoa.",
        recs("65"),
        [cl(FIS, ONDAS, "Fenômenos ondulatórios", "Difração do som ao redor de obstáculos"),
         cl(FIS, ONDAS, "Propagação: relação entre velocidade, frequência e comprimento de onda", "Comprimento de onda de sons graves e agudos")],
        prof("65",
             "explicar pela difração por que os sons agudos contornam menos os obstáculos que os graves.",
             "a ideia de \"pessoas bloqueando\" e de ainda assim ouvir sugere o som contornando obstáculos.",
             "é preciso ligar a frequência ao comprimento de onda e comparar com o tamanho do obstáculo, e B atrai quem pensa em eco."),
        "Toque uma música no celular atrás de uma caixa ou de uma porta entreaberta e peça que a turma compare o que se ouve dos graves e dos agudos.",
        "Fones e caixas de som com subwoofer usam o mesmo fato: os graves se espalham pelo ambiente, e os agudos são mais direcionais.",
        recsp("65"),
        fontes("65")),
    "66": mc(
        "O álcool comercial tem **96%** de etanol em volume; para desinfetar, usa-se álcool a **70%**. Um hospital recebeu **1 000 L** de álcool a 96% e quer trocá-lo por álcool a 70%, com a **mesma quantidade total de etanol**.\n\nA pergunta: qual deve ser, aproximadamente, o volume de álcool a 70% na troca?",
        "1) Etanol em 1 000 L a 96%: 0,96 × 1 000 = **960 L de etanol**.\n2) No álcool a 70%, cada litro tem 0,70 L de etanol. Volume com 960 L de etanol: 960 ÷ 0,70 ≈ **1 371 L**. Resposta **B**.",
        {"A": "1 042 L sai de 1 000 ÷ 0,96, uma conta que não usa a concentração final de 70%.",
         "C": "1 428 L sai de 1 000 ÷ 0,70, que ignora que o álcool inicial tem 96% e não 100% de etanol.",
         "D": SEMORIGEM,
         "E": "1 700 L sai de somar 70% aos 1 000 L (1 000 + 700), conta que não tem relação com a quantidade de etanol."},
        "Quantos litros de etanol puro há nos 1 000 L a 96%? Em quantos litros de álcool a 70% cabe essa mesma quantidade?",
        recs("66"),
        [cl(QUI, AGUA, "Concentração das soluções", "Diluição: concentração em volume do álcool"),
         cl(QUI, QAMB, "Química na agricultura e na saúde", "Álcool 70% como desinfetante")],
        prof("66",
             "calcular o volume de solução diluída que contém a mesma quantidade de soluto.",
             "a conta é curta e usa C₁·V₁ = C₂·V₂.",
             "C atrai quem trata o álcool comercial como se fosse etanol puro."),
        "Peça que a turma calcule quanto de água seria preciso acrescentar aos 1 000 L para chegar a 70% (cerca de 371 L, desconsiderando a contração de volume).",
        "O álcool 70% ficou conhecido de todos na pandemia de covid-19; ele desinfeta melhor que o de 96% porque a água ajuda a desnaturar as proteínas dos microrganismos.",
        recsp("66"),
        fontes("66")),
    "67": mc(
        "Na Antiguidade, algumas pessoas acreditavam que, no **lançamento oblíquo**, a força resultante sobre o objeto tinha sempre o mesmo sentido da velocidade. Essa ideia não está de acordo com a física atual.\n\nA pergunta: desprezando a resistência do ar, qual é a direção e o sentido da força resultante no **ponto mais alto** da trajetória?",
        "Depois que o objeto sai da mão, a única força que age sobre ele (sem resistência do ar) é o **peso**. O peso é sempre **vertical e para baixo**, em qualquer ponto da trajetória, inclusive no ponto mais alto. No topo, a velocidade é horizontal, mas a força continua vertical para baixo. Resposta **B**.",
        {"A": "No ponto mais alto, a velocidade vertical é zero, mas a força (o peso) continua agindo; a resultante não é nula.",
         "C": "O objeto continua andando para a frente por inércia, sem precisar de força horizontal; não há força nesse sentido.",
         "D": "A força da mão age só durante o lançamento; depois que o objeto sai, ela deixa de existir.",
         "E": "A resultante não aponta para onde o objeto vai cair; ela é só o peso, vertical."},
        "Depois que a bola sai da mão, quem ainda está \"puxando\" ou \"empurrando\" a bola?",
        recs("67"),
        [cl(FIS, MOV, "Relação histórica entre força e movimento", "Concepção aristotélica e lançamento oblíquo"),
         cl(FIS, MOV, "Força de atrito, força peso, força normal de contato e tração", "Peso como única força no lançamento sem resistência do ar")],
        prof("67",
             "identificar o peso como a única força no lançamento oblíquo sem resistência do ar.",
             "a alternativa certa já traz a justificativa (\"somente o peso está presente\").",
             "C e D refletem a ideia intuitiva de que é preciso força no sentido do movimento, que o próprio texto diz estar errada."),
        "Desenhe a trajetória no quadro e peça que alunos desenhem a seta da força em três pontos (subida, topo, descida). A discussão mostra quem ainda pensa em \"força do lançamento\".",
        "A ideia de que o movimento exige uma força no mesmo sentido é uma concepção espontânea comum, estudada no ensino de física.",
        recsp("67"),
        fontes("67")),
    "68": mc(
        "Antes do exame de DNA, o sistema sanguíneo **ABO** era usado para excluir possíveis pais. Uma mulher tem sangue **AB**, e o filho, sangue **B**.\n\nA pergunta: qual genótipo do homem **exclui** a possibilidade de ele ser o pai?",
        "A mãe AB (IᴬIᴮ) passa Iᴬ ou Iᴮ. O filho é tipo B: tem genótipo IᴮIᴮ ou Iᴮi. Como o filho não pode ter Iᴬ (seria A ou AB), ele recebeu **Iᴮ da mãe**. Do pai, recebeu **Iᴮ ou i**. Um homem **IᴬIᴬ** só pode passar Iᴬ, então ele não pode ser o pai. Resposta **A**.",
        {"B": "Um homem Iᴬi pode passar o alelo i; com o Iᴮ da mãe, o filho seria Iᴮi (tipo B). Não exclui.",
         "C": "Um homem IᴮIᴮ passa Iᴮ; o filho seria IᴮIᴮ (tipo B). Não exclui.",
         "D": "Um homem Iᴮi passa Iᴮ ou i; nos dois casos o filho pode ser tipo B. Não exclui.",
         "E": "Um homem ii passa i; o filho seria Iᴮi (tipo B). Não exclui."},
        "Que alelo o filho recebeu da mãe? E qual alelo ele precisa ter recebido do pai? Qual homem não tem esse alelo?",
        recs("68"),
        [cl(BIO, HER, "Grupos sanguíneos, transplantes e doenças autoimunes", "Sistema ABO e exclusão de paternidade"),
         cl(BIO, HER, "Princípios básicos que regem a transmissão de características hereditárias", "Alelos múltiplos e codominância")],
        prof("68",
             "usar a herança do sistema ABO para identificar o genótipo paterno que exclui a paternidade.",
             "só um genótipo não tem Iᴮ nem i.",
             "o aluno precisa lembrar que o filho B pode receber i do pai, não só Iᴮ."),
        "Peça que a turma monte o quadro de Punnett da mãe AB com cada um dos cinco genótipos e marque em quais pode nascer um filho B.",
        "Hoje o exame de DNA substituiu o sistema ABO nos casos de paternidade, mas a tipagem sanguínea segue essencial nas transfusões.",
        recsp("68"),
        fontes("68")),
    "69": mc(
        "Texto da Fiocruz: o movimento pelo **saneamento** do Brasil, na Primeira República, mostrou as condições precárias de saúde das populações rurais e esteve ligado à história da **doença de Chagas**.\n\nA pergunta: qual intervenção ambiental é fundamental para prevenir essa doença?",
        "A doença de Chagas é causada pelo protozoário *Trypanosoma cruzi* e transmitida pelo **barbeiro**, inseto que se esconde de dia nas **frestas de paredes** de casas de pau a pique e sai à noite para se alimentar de sangue. Trocar essas paredes por alvenaria rebocada e **melhorar a moradia** reduz o barbeiro dentro e ao redor da casa. Resposta **C**.",
        {"A": "Retirar matéria orgânica em decomposição combate moscas e ratos, não o barbeiro.",
         "B": "Atender melhor os doentes trata quem já está infectado, mas não é uma intervenção ambiental de prevenção.",
         "D": "Estradas facilitam o acesso ao sistema de saúde, mas não evitam a transmissão.",
         "E": "Eliminar recipientes com água parada combate o *Aedes aegypti* (dengue), não o barbeiro."},
        "Onde o barbeiro se esconde durante o dia? Que tipo de casa oferece esse abrigo?",
        recs("69"),
        [cl(BIO, QV, DOENCAS, "Doença de Chagas: transmissão pelo barbeiro e prevenção"),
         cl(BIO, ECO, "Noções de saneamento básico", "Moradia e controle de vetores")],
        prof("69",
             "relacionar a prevenção da doença de Chagas à melhoria das moradias e ao controle do barbeiro.",
             "o barbeiro e as casas de pau a pique são associados à doença de Chagas em todos os livros.",
             "E atrai quem confunde as medidas contra o Aedes com as medidas contra o barbeiro."),
        "Monte com a turma um quadro com doença, agente causador, vetor e medida de prevenção para Chagas, dengue e malária.",
        "Hoje, no Brasil, muitos casos novos de doença de Chagas vêm da transmissão oral, por alimentos contaminados como o açaí mal processado.",
        recsp("69"),
        fontes("69")),
    "70": mc(
        "**Água dura** tem muitos íons **Ca²⁺ e Mg²⁺** dissolvidos. Para reduzir esses íons ao mínimo, um técnico testou: I – decantação; II – filtração; III – aquecimento; IV – adição do solvente orgânico CCl₄; V – adição de **CaO e Na₂CO₃**.\n\nA pergunta: qual método é viável para tratar a água dura?",
        "Os íons Ca²⁺ e Mg²⁺ estão **dissolvidos**: não decantam, não ficam no filtro e não evaporam. A saída é uma **reação química** que os transforme em compostos **insolúveis**. O carbonato (de Na₂CO₃) reage com Ca²⁺ e forma CaCO₃, que precipita; o CaO deixa a água básica, o que faz o Mg²⁺ precipitar como Mg(OH)₂. Depois, os sólidos podem ser separados. Resposta **E**.",
        {"A": "Íons dissolvidos não se depositam no fundo; a decantação só separa sólidos em suspensão.",
         "B": "Os íons dissolvidos passam pelo filtro junto com a água.",
         "C": "Ao aquecer, quem evapora é a água; os íons ficam e se concentram.",
         "D": "O CCl₄ é apolar e não dissolve íons; além disso, é tóxico."},
        "Os íons estão dissolvidos ou em suspensão? Que tipo de processo transforma algo dissolvido em sólido?",
        recs("70"),
        [cl(QUI, AGUA, "Solubilidade", "Precipitação de Ca²⁺ e Mg²⁺ na água dura"),
         cl(QUI, QAMB, "Poluição e tratamento de água", "Abrandamento da água dura")],
        prof("70",
             "reconhecer que íons dissolvidos só são removidos por reação que forme compostos insolúveis.",
             "as alternativas A a D são métodos físicos de separação, e o enunciado fala em íons dissolvidos.",
             "B e A atraem quem confunde íons dissolvidos com partículas em suspensão."),
        "Misture, em dois copos, água com sal de cozinha e água com areia; tente filtrar os dois e mostre que só a areia fica no filtro.",
        "A água dura deixa crostas brancas (calcário) em chuveiros, chaleiras e caldeiras, e indústrias usam abrandadores para evitar esse depósito.",
        recsp("70"),
        fontes("70")),
}

salvar(PROVA, F)

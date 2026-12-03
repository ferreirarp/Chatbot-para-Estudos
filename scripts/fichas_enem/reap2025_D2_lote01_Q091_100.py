#!/usr/bin/env python3
"""ENEM 2025, reaplicação, 2º dia (caderno 7): fichas das questões 91 a 100."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
# O Hplus Medicina numera pelo caderno de referência (dia 2, caderno 5); a ordem muda no caderno 7.
HP = "https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-{n}/"
MAPA = {91: 98, 92: 99, 93: 100, 94: 101, 95: 102, 96: 103, 97: 104, 98: 91, 99: 92, 100: 93}
for nosso, ref in MAPA.items():
    novo(f"hp{nosso}", f"Resolução comentada (Hplus Medicina; questão {ref} no caderno de referência)", HP.format(n=ref), "comentario")

novo("latrodectus", "Latrodectus (viúvas-negras)", "https://pt.wikipedia.org/wiki/Latrodectus", "wikipedia")
novo("canib_sexual", "Canibalismo sexual", "https://pt.wikipedia.org/wiki/Canibalismo_sexual", "wikipedia")
novo("relacao_eco", "Relação ecológica", "https://pt.wikipedia.org/wiki/Rela%C3%A7%C3%A3o_ecol%C3%B3gica", "wikipedia")
novo("datacao", "Datação radiométrica", "https://pt.wikipedia.org/wiki/Data%C3%A7%C3%A3o_radiom%C3%A9trica", "wikipedia")
novo("geocronologia", "Geocronologia", "https://pt.wikipedia.org/wiki/Geocronologia", "wikipedia")
novo("coleta_seletiva", "Coleta seletiva", "https://pt.wikipedia.org/wiki/Coleta_seletiva", "wikipedia")
novo("reciclagem", "Reciclagem", "https://pt.wikipedia.org/wiki/Reciclagem", "wikipedia")
novo("latao", "Latão", "https://pt.wikipedia.org/wiki/Lat%C3%A3o", "wikipedia")
novo("liga_metalica", "Liga metálica", "https://pt.wikipedia.org/wiki/Liga_met%C3%A1lica", "wikipedia")
novo("javali", "Javali", "https://pt.wikipedia.org/wiki/Javali", "wikipedia")
novo("invasoras_br", "Lista de espécies invasoras no Brasil", "https://pt.wikipedia.org/wiki/Lista_de_esp%C3%A9cies_invasoras_no_Brasil", "wikipedia")
novo("especie_introduzida", "Espécie introduzida", "https://pt.wikipedia.org/wiki/Esp%C3%A9cie_introduzida", "wikipedia")
novo("ppo_gm", "Culturas agrícolas geneticamente modificadas (inclui a polifenol oxidase)", "https://pt.wikipedia.org/wiki/Culturas_agr%C3%ADcolas_geneticamente_modificadas", "wikipedia")
novo("le_chatelier", "Princípio de Le Châtelier", "https://pt.wikipedia.org/wiki/Princ%C3%ADpio_de_Le_Ch%C3%A2telier", "wikipedia")
novo("equilibrio", "Equilíbrio químico", "https://pt.wikipedia.org/wiki/Equil%C3%ADbrio_qu%C3%ADmico", "wikipedia")
novo("cat_fosseis", "Categoria: Fósseis (icnofósseis, microfósseis e outros)", "https://pt.wikipedia.org/wiki/Categoria:F%C3%B3sseis", "wikipedia")
novo("inf_emergente", "Infecção emergente", "https://pt.wikipedia.org/wiki/Infec%C3%A7%C3%A3o_emergente", "wikipedia")

F = {
    "91": mc(
        "A tirinha começa com a informação: **logo após o acasalamento, a fêmea da viúva-negra come o macho**. No segundo quadrinho, aranhas estão num campo de futebol e uma pergunta: \"Cadê o time dos casados?\".\n\nA pergunta: que interação ecológica, **dentro dessa espécie**, explica a falta do \"time dos casados\"?",
        "Os \"casados\" sumiram porque foram **devorados pelas fêmeas** depois da cópula. Quando um indivíduo come outro **da mesma espécie**, a relação se chama **canibalismo**. Na viúva-negra, ele está ligado à reprodução (canibalismo sexual) e dá à fêmea uma refeição rica em proteína para produzir os ovos. Resposta **B**.",
        {"A": "Predatismo é quando um animal caça e come outro **de espécie diferente**. Aqui, fêmea e macho são da mesma espécie.",
         "C": "No parasitismo, o parasita vive à custa do hospedeiro, em geral **sem matá-lo** logo. A fêmea mata e come o macho de uma vez.",
         "D": "Competição é a disputa por um recurso que falta (alimento, espaço, parceiros). O macho não está disputando nada com a fêmea: ele **vira** o alimento.",
         "E": "No comensalismo, uma espécie aproveita restos de alimento de outra **sem prejudicá-la**. O macho é claramente prejudicado."},
        "Para classificar uma relação, faça duas perguntas: **mesma espécie ou espécies diferentes?** e **alguém sai prejudicado?** Mesma espécie + um come o outro = canibalismo.",
        [rec("latrodectus", "correta"), rec("canib_sexual", "dica"), rec("relacao_eco", "A"), rec("hp91", "analise", "Hplus Medicina")],
        [cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Canibalismo sexual: relação intraespecífica desarmônica")],
        "**Objetivo:** identificar uma relação ecológica intraespecífica a partir do humor da tirinha.\n\n**O que facilita:** o primeiro quadrinho já diz que a fêmea come o marido.\n\n**O que dificulta:** quem não presta atenção em \"nessa espécie\" pode marcar predatismo, que é a relação \"come-e-é-comido\" mais conhecida.\n\n**Dados do INEP:** habilidade H14 (identificar padrões em fenômenos e processos vitais dos organismos); fácil.",
        "Monte com a turma uma tabela de duas entradas: intraespecífica × interespecífica; harmônica × desarmônica. Peça que encaixem canibalismo, predatismo, parasitismo, competição, comensalismo, colônia e sociedade. O louva-a-deus é outro exemplo de canibalismo sexual que eles costumam conhecer.",
        "Pesquisas sobre aranhas mostram que o canibalismo sexual não acontece sempre: em várias espécies de viúva-negra o macho sobrevive a muitos acasalamentos. A ideia de que \"a fêmea sempre mata o macho\" é uma simplificação popular.",
        recp("latrodectus", "canib_sexual", "relacao_eco"),
        (HP.format(n=98), "https://pt.wikipedia.org/wiki/Latrodectus")),
    "92": mc(
        "A idade de objetos antigos pode ser medida pelo **decaimento radioativo**. A questão usa o potássio-40 (⁴⁰K) e uma tabela que relaciona a proporção **⁴⁰K : produtos do decaimento** com a idade:\n- 1 : 0 → 0 ano\n- 1 : 1 → 1,3 × 10⁹ anos\n- 1 : 3 → 2,6 × 10⁹ anos\n- 1 : 7 → 3,9 × 10⁹ anos\n- 1 : 19 → 1,7 × 10¹⁰ anos\n- 1 : 40 → 2,1 × 10¹⁰ anos\n\nUma amostra de granito tem **2,5 g de ⁴⁰K** e **17,5 g de produtos**. Qual é a idade?",
        "Basta simplificar a proporção: 2,5 : 17,5. Dividindo os dois lados por 2,5, fica **1 : 7**. Na tabela, 1 : 7 corresponde a **3,9 × 10⁹ anos**. Resposta **C**.\n\nPor trás da tabela está a **meia-vida** (cerca de 1,3 bilhão de anos): a cada meia-vida, metade do ⁴⁰K que restava decai. Depois de 3 meias-vidas sobra 1/8 do potássio original e 7/8 viraram produto, ou seja, 1 : 7. E 3 × 1,3 × 10⁹ = 3,9 × 10⁹ anos.",
        {"A": "1,3 × 10⁹ anos corresponde a 1 : 1 (uma meia-vida): metade do potássio ainda estaria lá. Na amostra, há 7 vezes mais produto que potássio.",
         "B": "2,6 × 10⁹ anos corresponde a 1 : 3 (duas meias-vidas). Quem chega aqui costuma errar a simplificação da proporção.",
         "D": "1,7 × 10¹⁰ anos corresponde a 1 : 19. A amostra não tem tanto produto assim.",
         "E": "2,1 × 10¹⁰ anos corresponde a 1 : 40. Além de não bater com 1 : 7, seria uma idade maior que a do próprio Universo (cerca de 1,4 × 10¹⁰ anos)."},
        "Em datação, transforme as massas numa **proporção simples** (divida pelo menor número). E lembre: 1 : 1 → 1 meia-vida; 1 : 3 → 2; 1 : 7 → 3; 1 : 15 → 4.",
        [rec("datacao", "correta"), rec("geocronologia", "dica"), rec("hp92", "analise", "Hplus Medicina")],
        [cl(QUI, "Transformações Químicas e Energia", "Desintegração radioativa e radioisótopos", "Datação por potássio-40: proporção 1 : 7 e três meias-vidas"),
         cl(QUI, "Transformações Químicas e Energia", "Conceitos fundamentais da radioatividade", "Meia-vida independe da quantidade inicial")],
        "**Objetivo:** usar dados de uma tabela para estimar a idade de uma amostra pela proporção entre isótopo radioativo e produto do decaimento.\n\n**O que facilita:** a tabela já traz a idade pronta; basta simplificar 2,5 : 17,5.\n\n**O que dificulta:** confundir \"massa de produto\" com \"massa total\" (2,5 : 20 = 1 : 8) e não achar a linha certa.\n\n**Para o professor:** as duas últimas linhas da tabela (1 : 19 e 1 : 40) não seguem exatamente a lógica das meias-vidas de 1,3 × 10⁹ anos; servem só como alternativas. Isso não interfere na resolução.\n\n**Dados do INEP:** H2 (associar a solução de problemas de comunicação, transporte, saúde ou outro com o desenvolvimento científico e tecnológico); dificuldade mediana.",
        "Simule o decaimento com moedas ou dados: cada \"rodada\" (uma meia-vida), retire os que caírem de um lado. Registre na lousa quantos \"átomos-mãe\" e quantos \"produtos\" há após cada rodada e construa com a turma a sequência 1:1, 1:3, 1:7, 1:15.",
        "O método do potássio-argônio é usado para datar rochas vulcânicas e camadas onde aparecem fósseis de hominídeos. É uma das ferramentas que permitem estimar a idade da Terra em cerca de 4,5 bilhões de anos.",
        recp("datacao", "geocronologia"),
        (HP.format(n=99), "https://pt.wikipedia.org/wiki/Data%C3%A7%C3%A3o_radiom%C3%A9trica")),
    "93": mc(
        "Um cartaz lista vantagens de uma campanha: diminuir a poluição do solo, da água e do ar; melhorar a limpeza da cidade; **prolongar a vida útil dos aterros sanitários**; **gerar empregos**; formar consciência ecológica.\n\nA pergunta: de que campanha se trata?",
        "Procure a alternativa que explica **todos** os itens ao mesmo tempo. Separar o lixo para **reciclagem**:\n- tira material dos aterros, que demoram mais a encher;\n- reduz a poluição causada por lixo jogado em qualquer lugar;\n- deixa a cidade mais limpa;\n- gera trabalho para catadores, cooperativas e indústrias de reciclagem.\n\nResposta **A**.",
        {"B": "Transporte coletivo reduz a poluição do ar e o trânsito, mas não tem nada a ver com aterros sanitários nem com a limpeza pública.",
         "C": "Economizar energia ajuda o ambiente, mas não prolonga a vida de aterros nem melhora a limpeza das ruas.",
         "D": "Trocar sacolas plásticas reduz um tipo de lixo, mas é uma ação pequena demais para explicar todos os itens, como a geração de empregos.",
         "E": "Eletrodomésticos econômicos poupam energia; trocar aparelhos antigos ainda gera mais lixo eletrônico, o contrário do que o cartaz propõe."},
        "Em questões de \"qual é o tema?\", teste cada alternativa contra **todos** os itens do texto. A palavra-chave aqui é **aterro sanitário**: ela só combina com lixo.",
        [rec("coleta_seletiva", "correta"), rec("reciclagem", "dica"), rec("hp93", "analise", "Hplus Medicina")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química e ambiente", "Coleta seletiva e reciclagem de resíduos sólidos"),
         cl(BIO, "Ecologia e ciências ambientais", "Noções de saneamento básico", "Destinação do lixo urbano e vida útil dos aterros")],
        "**Objetivo:** reconhecer, pelos benefícios listados, uma ação de gestão de resíduos sólidos.\n\n**O que facilita:** \"aterros sanitários\" e \"limpeza pública\" só se encaixam numa campanha sobre lixo.\n\n**O que dificulta:** quase nada; todas as alternativas são \"boas ações ambientais\", e quem não confere item por item pode escolher pela simpatia.\n\n**Dados do INEP:** H30 (avaliar propostas de alcance individual ou coletivo para preservar e implementar a saúde, a segurança e o ambiente); facílima.",
        "Proponha um levantamento rápido: durante dois dias, a turma separa e pesa o lixo da sala (papel, plástico, orgânico, rejeito). Depois, calcule quanto deixaria de ir para o aterro se tudo o que é reciclável fosse separado.",
        "A Política Nacional de Resíduos Sólidos (Lei 12.305, de 2010) prevê a coleta seletiva e a inclusão de catadores. Mesmo assim, boa parte das cidades brasileiras ainda manda a maior parte do lixo para aterros ou lixões.",
        recp("coleta_seletiva", "reciclagem"),
        (HP.format(n=100), "https://pt.wikipedia.org/wiki/Coleta_seletiva")),
    "94": mc(
        "Ferros-velhos anunciam: \"Compram-se sucatas: alumínio, cobre, chumbo e **metal**\". Estudantes investigaram o que seria esse \"metal\". As peças tinham **aparência homogênea** (igual em toda a extensão) e eram formadas **só por zinco e cobre**.\n\nA pergunta: o que \"metal\" significa na linguagem do ferro-velho?",
        "Dois metais misturados de forma **homogênea**, no estado sólido, formam uma **liga metálica**. A liga de cobre e zinco tem nome: **latão**, aquele material amarelado de torneiras, chaves e instrumentos de sopro. Resposta **B**.",
        {"A": "Emulsão é a mistura de dois **líquidos** que não se dissolvem, como água e óleo com gema de ovo (maionese). As peças são sólidas.",
         "C": "Suspensão é um sólido espalhado num líquido, que acaba **assentando** (como areia na água). Não descreve uma peça metálica uniforme.",
         "D": "Amálgama é a liga que contém **mercúrio**, como a antiga obturação dentária. A análise mostrou só cobre e zinco.",
         "E": "Composto salino (iônico) une metal com **ametal** (por exemplo, sódio com cloro). Dois metais juntos não formam sal; formam liga."},
        "Mistura **homogênea** de metais = **liga metálica**. Decore as mais cobradas: latão (cobre + zinco), bronze (cobre + estanho), aço (ferro + carbono), amálgama (com mercúrio).",
        [rec("latao", "correta"), rec("liga_metalica", "D"), rec("hp94", "analise", "Hplus Medicina")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Metais e Ligas metálicas", "Latão: liga de cobre e zinco"),
         cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Mistura homogênea sólida × emulsão e suspensão")],
        "**Objetivo:** classificar um material a partir de sua composição e aspecto (mistura homogênea de metais).\n\n**O que facilita:** o texto diz \"aparência homogênea\" e \"zinco e cobre\".\n\n**O que dificulta:** amálgama (D) é uma liga, e atrai quem só lembra que \"amálgama mistura metais\".\n\n**Dados do INEP:** H3 (confrontar interpretações científicas com as baseadas no senso comum, ao longo do tempo ou em diferentes culturas); facílima. A habilidade combina com a proposta: a palavra popular \"metal\" ganha um sentido científico.",
        "Leve objetos de latão, bronze e aço (chave, sino, prego) e peça que os alunos pesquisem a composição de cada um. Discuta por que se fazem ligas: mais dureza, resistência à corrosão, cor, facilidade de moldar.",
        "A reciclagem de metais em ferros-velhos movimenta uma cadeia econômica importante no Brasil. O latão e o cobre têm preço alto na sucata, o que também explica furtos de fios e peças em cidades.",
        recp("latao", "liga_metalica"),
        (HP.format(n=101), "https://pt.wikipedia.org/wiki/Lat%C3%A3o")),
    "95": mc(
        "Os **javalis** são uma espécie invasora no Brasil: destroem lavouras de milho e soja, comem espécies nativas ameaçadas e carregam vírus que atingem porcos, bois e cabras. O texto informa que o javali é o **único animal cujo abate na natureza é permitido** no país.\n\nA pergunta: que medida as comunidades podem adotar para controlar essa população **sem interferir na dinâmica do ambiente**?",
        "A medida precisa atingir **só o javali**, sem prejudicar outras espécies nem o ecossistema. A **caça autorizada e controlada** (abate dos indivíduos invasores) retira javalis da área e não atinge os demais seres vivos. É justamente a exceção legal citada no texto. Resposta **A**.",
        {"B": "Veneno em adubo e sementes mataria também aves, roedores, insetos e outros animais nativos, além de contaminar o solo e a água.",
         "C": "Criar porcos de forma intensiva não reduz os javalis. Pode até piorar: javalis transmitem doenças a porcos e cruzam com eles (o \"javaporco\").",
         "D": "Trocar o milho por outra cultura não resolve: o javali também come soja e espécies nativas. Ele só mudaria de alimento.",
         "E": "Plantar eucaliptos no lugar de espécies nativas **altera** o ambiente e reduz a biodiversidade, o contrário do que a questão pede."},
        "Quando a pergunta diz \"sem interferir no ambiente\", elimine tudo o que atinge **outras espécies** (veneno) ou **muda o habitat** (trocar plantas). Sobra a ação dirigida ao invasor.",
        [rec("javali", "correta"), rec("especie_introduzida", "dica"), rec("invasoras_br", "E"), rec("hp95", "analise", "Hplus Medicina")],
        [cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Controle de espécie exótica invasora (javali) por abate dirigido"),
         cl(BIO, "Ecologia e ciências ambientais", "Dinâmica de populações", "Redução de população invasora sem predadores naturais")],
        "**Objetivo:** avaliar medidas de controle de uma espécie invasora com o menor impacto ambiental.\n\n**O que facilita:** o texto já informa que o abate do javali é permitido.\n\n**O que dificulta:** quem lê \"caça\" como algo sempre negativo para o ambiente pode hesitar.\n\n**Dados do INEP:** H4 (avaliar propostas de intervenção no ambiente, considerando a qualidade da vida humana ou medidas de conservação, recuperação ou utilização sustentável da biodiversidade); facílima.\n\n**Observação:** o texto do enunciado é de 2021; o controle do javali no Brasil é regulamentado pelo Ibama e passou por mudanças desde então. Não interfere na resolução.",
        "Debate em grupos: \"caçar um animal pode ser uma medida de conservação?\" Use o javali e outros invasores (o caramujo-africano, o peixe-leão no litoral do Nordeste) para mostrar que o problema é a espécie fora do seu lugar, sem predadores.",
        "O javali chegou ao Brasil a partir de criações e de animais vindos do Uruguai e da Argentina, e hoje se espalha por vários estados. Produtores rurais relatam grandes prejuízos, e o controle da espécie segue em discussão.",
        recp("javali", "invasoras_br", "especie_introduzida"),
        (HP.format(n=102), "https://pt.wikipedia.org/wiki/Javali")),
    "96": mc(
        "Banana e maçã cortadas **escurecem**. O texto explica: **enzimas** oxidam compostos fenólicos da fruta, e isso acontece em **pH próximo do neutro**.\n\nA pergunta: o que se costuma adicionar à salada de frutas para diminuir o escurecimento?",
        "As enzimas só trabalham bem numa faixa de pH. Se o meio ficar **ácido**, elas perdem atividade e o escurecimento quase para. O **suco de limão** tem ácido cítrico, que **baixa o pH**; ele ainda tem vitamina C, que também atrapalha a oxidação. Resposta **B**.",
        {"A": "Água potável tem pH perto do neutro: não muda a condição que favorece a enzima.",
         "C": "O mel adoça, mas é pouco ácido: não chega a mudar o pH da salada o bastante para frear a enzima.",
         "D": "Sal de cozinha não acidifica o meio e deixaria a salada salgada; não é o que se usa para isso.",
         "E": "Açúcar não altera o pH. A enzima continua ativa e a fruta escurece."},
        "Enzima é proteína: ela tem **pH ótimo** e **temperatura ótima**. Mude o pH (limão) ou a temperatura (geladeira) e ela trabalha mais devagar.",
        [rec("ppo_gm", "correta"), rec("hp96", "analise", "Hplus Medicina")],
        [cl(QUI, "Compostos de Carbono", "Proteínas e enzimas", "Inativação de enzimas (polifenol oxidase) pela redução do pH"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química nos alimentos", "Escurecimento enzimático de frutas e uso do limão")],
        "**Objetivo:** relacionar a atividade de uma enzima ao pH do meio e aplicar isso no cotidiano.\n\n**O que facilita:** o texto dá a pista \"pH próximo da neutralidade\"; o limão é a única opção claramente ácida.\n\n**O que dificulta:** quem não lê a pista do pH pode pensar em \"conservantes\" como sal ou açúcar.\n\n**Dados do INEP:** H18 (relacionar propriedades físicas, químicas ou biológicas de produtos, sistemas ou procedimentos tecnológicos às finalidades a que se destinam); fácil.",
        "Experimento simples: corte uma maçã em quatro fatias. Deixe uma ao ar, uma com limão, uma com água e uma com açúcar. Fotografe a cada 15 minutos e compare. Depois, teste uma fatia na geladeira para discutir temperatura.",
        "A indústria de alimentos usa ácido ascórbico (vitamina C) e ácido cítrico como antioxidantes em sucos e frutas processadas. Há ainda maçãs geneticamente modificadas para produzir menos polifenol oxidase e escurecer menos.",
        recp("ppo_gm"),
        (HP.format(n=103), "https://pt.wikipedia.org/wiki/Culturas_agr%C3%ADcolas_geneticamente_modificadas")),
    "97": mc(
        "O tetracloreto de carbono (CCl₄) pode ser produzido por uma reação **em equilíbrio**, em fase gasosa:\n\nCHCl₃ (g) + Cl₂ (g) ⇌ CCl₄ (g) + HCl (g)   ΔH < 0 (exotérmica)\n\nA pergunta: o que fazer para **formar mais CCl₄**?",
        "Use o **princípio de Le Châtelier**: o equilíbrio se desloca para \"compensar\" a mudança feita.\n- **Aumentar um reagente** (mais CHCl₃): o sistema consome o excesso e se desloca para a **direita**, formando mais CCl₄. ✔\n- **Temperatura**: a reação direta é exotérmica; aquecer favorece o sentido que absorve calor, o **inverso**.\n- **Pressão/volume**: há **2 mols de gás** de cada lado; mudar o volume não desloca o equilíbrio.\n\nResposta **D**.",
        {"A": "A reação direta libera calor (ΔH < 0). Aquecer favorece a reação inversa e **diminui** o CCl₄.",
         "B": "Reduzir o volume aumenta a pressão, mas os dois lados têm 2 mols de gás. O equilíbrio não se desloca.",
         "C": "HCl é produto. Aumentar sua concentração desloca o equilíbrio para a **esquerda**.",
         "E": "Cl₂ é reagente. Diminuir sua pressão parcial desloca o equilíbrio para a esquerda."},
        "No equilíbrio, pense que o sistema \"reage contra\" a mudança: **mais reagente → anda para os produtos**; **calor numa reação exotérmica → anda para trás**. E conte os mols de gás antes de mexer na pressão.",
        [rec("le_chatelier", "correta"), rec("equilibrio", "B"), rec("hp97", "analise", "Hplus Medicina")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Fatores que alteram o sistema em equilíbrio", "Le Châtelier: concentração, temperatura (ΔH < 0) e pressão com mesmo número de mols de gás")],
        "**Objetivo:** aplicar o princípio de Le Châtelier a três perturbações (concentração, temperatura e pressão).\n\n**O que facilita:** as alternativas sobre HCl e Cl₂ saem rápido para quem sabe o básico.\n\n**O que dificulta:** a alternativa B. É regra decorada que \"aumentar a pressão favorece a produção\", mas aqui o número de mols de gás é igual dos dois lados. E A pega quem não usa o ΔH < 0.\n\n**Dados do INEP:** H26 (avaliar implicações sociais, ambientais e/ou econômicas na produção ou no consumo de recursos energéticos ou minerais); difícil. A habilidade indicada fala de recursos; a resolução, na prática, exige equilíbrio químico.",
        "Faça a \"tabela das perturbações\" com quatro colunas (perturbação, para onde vai, por quê, efeito no produto) e aplique a três reações diferentes: uma com mais mols de gás nos reagentes, uma com menos e esta, com o mesmo número.",
        "O tetracloreto de carbono teve o uso muito restringido pelo Protocolo de Montreal, por destruir a camada de ozônio e ser tóxico. Hoje é usado de forma controlada em laboratórios e processos industriais.",
        recp("le_chatelier", "equilibrio"),
        (HP.format(n=104), "https://pt.wikipedia.org/wiki/Princ%C3%ADpio_de_Le_Ch%C3%A2telier")),
    "98": mc(
        "A tirinha mostra um dinossauro deixando **pegadas** na lama. Depois ele reclama, olhando por uma lupa para seres minúsculos: \"São vocês que fazem os paleontólogos gostarem mais da lama que eu piso do que de mim?\". E eles respondem: \"Somos os indicadores da existência do **petróleo**\".\n\nA pergunta: a tirinha sugere estudar a evolução com base em que tipo de evidência?",
        "Tudo na tirinha são **restos e marcas de seres antigos preservados nas rochas**: as **pegadas** (icnofósseis) e os **microrganismos** (microfósseis, como pólen e organismos marinhos de carapaça) que os geólogos usam para localizar camadas com petróleo. Esses restos são os **fósseis**, as evidências mais diretas de que os seres vivos mudaram ao longo do tempo. Resposta **C**.",
        {"A": "Órgãos homólogos são estruturas de mesma origem em espécies atuais diferentes (braço humano e asa do morcego). A tirinha não compara órgãos.",
         "B": "Estruturas vestigiais são órgãos reduzidos e sem função aparente, como o apêndice humano. Não aparecem na tirinha.",
         "D": "Evidências moleculares comparam DNA e proteínas. Pegadas e microrganismos preservados em rocha não são dados moleculares.",
         "E": "Semelhanças anatômicas exigem comparar o corpo de espécies diferentes; a tirinha mostra marcas e restos preservados, não comparações."},
        "Fóssil não é só osso: **pegadas, ovos, fezes, impressões e microrganismos** preservados também contam. Viu \"paleontólogo\" e rochas? Pense em **registro fóssil**.",
        [rec("cat_fosseis", "correta"), rec("darwinismo", "A"), rec("hp98", "analise", "Hplus Medicina")],
        [cl(BIO, "Origem e evolução da vida", "Teorias de evolução", "Evidências da evolução: registro fóssil (pegadas e microfósseis)"),
         cl(QUI, "Energias Químicas no Cotidiano", "Petróleo, gás natural e carvão", "Microfósseis como indicadores de rochas com petróleo")],
        "**Objetivo:** reconhecer o registro fóssil como evidência da evolução a partir de uma tirinha.\n\n**O que facilita:** a palavra \"paleontólogos\" e as pegadas na lama.\n\n**O que dificulta:** a tirinha não diz a palavra \"fóssil\"; quem não sabe que pegadas e microrganismos também são fósseis fica entre alternativas parecidas (A e E).\n\n**Dados do INEP:** H16 (compreender o papel da evolução na produção de padrões, processos biológicos ou na organização taxonômica dos seres vivos); difícil.",
        "Faça \"fósseis\" de massa de modelar ou gesso: cada grupo imprime uma folha, uma concha ou uma pegada de brinquedo. Os outros grupos tentam descobrir que \"ser vivo\" deixou a marca. Depois, mostre imagens reais de icnofósseis brasileiros, como as pegadas de dinossauros de Sousa (PB).",
        "No Vale dos Dinossauros, em Sousa (PB), há pegadas de dinossauros preservadas em rocha, um dos maiores conjuntos do país. Na indústria do petróleo, microfósseis ajudam a datar e correlacionar camadas de rocha em poços.",
        recp("cat_fosseis", "darwinismo"),
        (HP.format(n=91),)),
    "99": mc(
        "Bromélias, orquídeas e cactos têm uma adaptação: **fecham os estômatos durante o dia**. O texto cita a produção de **ácidos orgânicos** e a descarboxilação ligadas à fixação do carbono.\n\nA pergunta: essa adaptação é uma resposta a que condição ambiental?",
        "Estômatos abertos deixam entrar CO₂, mas também deixam **sair água** (transpiração). De dia, com calor e sol, a perda seria grande. Plantas com **metabolismo CAM** fazem o contrário do comum:\n- **à noite**, abrem os estômatos, captam CO₂ e o guardam como ácido orgânico;\n- **de dia**, de estômatos fechados, liberam esse CO₂ dentro da folha e fazem a fotossíntese.\n\nAssim, perdem muito menos água. É uma adaptação à **escassez de água**. Resposta **C**.",
        {"A": "O ácido produzido é armazenado e usado pela própria planta; a adaptação não é uma resposta a mudanças de pH do ambiente.",
         "B": "O oxigênio do ar não falta para essas plantas. Fechar os estômatos é para segurar água, não para lidar com O₂.",
         "D": "A temperatura varia entre dia e noite, mas o problema que o fechamento dos estômatos resolve é a **perda de água**, que o calor só agrava.",
         "E": "A luz continua sendo usada de dia na fotossíntese. A planta não muda o horário por causa da luz, e sim para economizar água."},
        "Fechar estômato = **economizar água**. Sempre que uma planta \"esconde\" seus estômatos (fecha de dia, folhas em espinho, cutícula grossa), pense em ambiente seco.",
        [rec("cam", "correta"), rec("hp99", "analise", "Hplus Medicina")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Metabolismo CAM: estômatos fechados de dia contra a perda de água"),
         cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Fixação noturna do CO₂ em ácidos orgânicos")],
        "**Objetivo:** relacionar uma adaptação fisiológica das plantas à condição ambiental que a selecionou.\n\n**O que facilita:** cactos no enunciado lembram ambientes secos.\n\n**O que dificulta:** o texto descreve o processo de forma resumida (a captação do CO₂ acontece à noite e a descarboxilação, de dia), e isso pode confundir; D e E atraem quem pensa só no ciclo dia/noite.\n\n**Dados do INEP:** H28 (associar características adaptativas dos organismos com seu modo de vida ou com seus limites de distribuição em diferentes ambientes); difícil.",
        "Desenhe na lousa uma folha em dois momentos (dia e noite) e peça que os alunos coloquem setas de CO₂ e de água entrando e saindo numa planta comum e numa planta CAM. Abacaxi, babosa e cactos são exemplos fáceis de trazer.",
        "Com secas mais frequentes, plantas CAM, como o agave e a palma forrageira, são estudadas para produzir alimento e forragem em regiões semiáridas. No Nordeste, a palma já é usada para alimentar o gado na estiagem.",
        recp("cam"),
        (HP.format(n=92), "https://pt.wikipedia.org/wiki/Metabolismo_%C3%A1cido_das_crassul%C3%A1ceas")),
    "100": mc(
        "O texto explica que a destruição de florestas pode fazer **reaparecer vírus** que estavam \"escondidos\" nelas. Esses vírus causam **viroses emergentes**, que podem trazer **enorme prejuízo** à saúde humana.\n\nA pergunta: por que essas viroses são tão graves para o novo hospedeiro?",
        "Na floresta, o vírus convivia há muito tempo com seus hospedeiros naturais (animais silvestres). Nesse tempo longo, os dois **evoluíram juntos**: o hospedeiro desenvolveu defesas, e vírus que matam rápido demais tendem a não se espalhar. Quando o vírus passa para o ser humano, essa relação é **nova**: não houve tempo de adaptação, e a doença costuma ser muito mais grave. Resposta **C**.",
        {"A": "A gravidade atinge pessoas saudáveis também. O problema não é uma imunidade baixa de antemão, e sim a falta de convivência anterior com aquele vírus.",
         "B": "Muitos vírus mutam rápido, mas isso não explica por que **os emergentes**, especificamente, fazem tanto estrago num hospedeiro novo.",
         "D": "Vírus não \"acumulam substâncias tóxicas\". Os danos vêm da multiplicação do vírus nas células e da resposta do organismo.",
         "E": "Alta especificidade dificultaria o vírus passar para outra espécie. Um vírus emergente justamente consegue infectar um hospedeiro diferente do original."},
        "Parasita e hospedeiro que **convivem há muito tempo** tendem a uma relação mais \"equilibrada\". Relação **nova** costuma ser a mais **agressiva**.",
        [rec("inf_emergente", "correta"), rec("relacao_eco", "dica"), rec("hp100", "analise", "Hplus Medicina")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Viroses emergentes ligadas ao desmatamento"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Parasitismo: coevolução e tempo de relação parasita-hospedeiro")],
        "**Objetivo:** relacionar a gravidade de uma doença emergente ao pouco tempo de coevolução entre vírus e hospedeiro.\n\n**O que facilita:** o texto fala em vírus que \"reaparecem\" ao sair da floresta.\n\n**O que dificulta:** o conceito de coevolução não está no texto; B (mutação) e A (imunidade baixa) parecem explicações \"de senso comum\" e atraem muitos alunos. É a questão mais difícil deste início de prova.\n\n**Dados do INEP:** H10 (analisar perturbações ambientais, identificando fontes, transporte e/ou destino dos poluentes ou prevendo efeitos em sistemas naturais, produtivos ou sociais); dificílima.",
        "Use a mixomatose dos coelhos na Austrália (um exemplo clássico): no início, o vírus matava quase todos; com o tempo, coelhos mais resistentes e vírus menos letais passaram a predominar. Peça que os alunos relacionem com doenças emergentes recentes.",
        "A covid-19, a febre amarela silvestre e outras zoonoses reforçaram o alerta: desmatamento, tráfico de animais e ocupação de áreas florestais aumentam o contato entre pessoas e vírus de animais silvestres. O conceito de \"Saúde Única\" une saúde humana, animal e ambiental.",
        recp("inf_emergente", "relacao_eco"),
        (HP.format(n=93), "https://pt.wikipedia.org/wiki/Infec%C3%A7%C3%A3o_emergente")),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2025, reaplicação (2ª aplicação/PPL), 1º dia (caderno 1, azul): fichas das questões 21 a 30."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D1_CD1"
LP, EF = "Língua Portuguesa", "Educação Física"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
LIT = "Estudo do texto literário"
FUN = "Funções da linguagem e comunicação (complemento)"
HP = "https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-{n}/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-ppl/dia-1-questao-{n}"

for n in range(21, 31):
    novo(f"hp{n}", f"Resolução comentada da questão {n} (2ª aplicação)", HP.format(n=n), "comentario")
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2025 PPL)", MEM.format(n=n), "comentario")
novo("luta", "Luta (inclui técnicas de agarre, projeção e imobilização)", "https://pt.wikipedia.org/wiki/Luta", "wikipedia")
novo("luta_marajoara", "Luta marajoara (luta tradicional brasileira)", "https://pt.wikipedia.org/wiki/Luta_marajoara", "wikipedia")
novo("cordel", "Literatura de cordel", "https://pt.wikipedia.org/wiki/Literatura_de_cordel", "wikipedia")
novo("funcoes", "Funções da linguagem", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%B5es_da_linguagem", "wikipedia")
novo("ponciá", "Ponciá Vicêncio (romance de Conceição Evaristo, sobre memória)", "https://pt.wikipedia.org/wiki/Ponci%C3%A1_Vic%C3%AAncio", "wikipedia")
novo("incendios24", "Incêndios florestais no Brasil em 2024", "https://pt.wikipedia.org/wiki/Inc%C3%AAndios_florestais_no_Brasil_em_2024", "wikipedia")
novo("incendios_sp24", "Incêndios no estado de São Paulo em 2024", "https://pt.wikipedia.org/wiki/Inc%C3%AAndios_no_estado_de_S%C3%A3o_Paulo_em_2024", "wikipedia")
novo("linguas_br", "Línguas do Brasil (inclui o talian e as línguas cooficiais)", "https://pt.wikipedia.org/wiki/L%C3%ADnguas_do_Brasil", "wikipedia")
novo("veneta", "Língua vêneta (o talian é uma variante dela)", "https://pt.wikipedia.org/wiki/L%C3%ADngua_v%C3%AAneta", "wikipedia")
novo("imig_it_rs", "Imigração italiana no Rio Grande do Sul", "https://pt.wikipedia.org/wiki/Imigra%C3%A7%C3%A3o_italiana_no_Rio_Grande_do_Sul", "wikipedia")
novo("maio_amarelo", "Maio Amarelo", "https://pt.wikipedia.org/wiki/Maio_Amarelo", "wikipedia")
novo("dahmer", "André Dahmer", "https://pt.wikipedia.org/wiki/Andr%C3%A9_Dahmer", "wikipedia")
novo("ped_autonomia", "Pedagogia da Autonomia (Paulo Freire)", "https://pt.wikipedia.org/wiki/Pedagogia_da_Autonomia", "wikipedia")
novo("figuras", "Figuras de linguagem (inclui a anáfora e a antítese)", "https://pt.wikipedia.org/wiki/Figuras_de_linguagem", "wikipedia")


def ft(n):
    return (HP.format(n=n), MEM.format(n=n))


F = {
    "21": mc(
        "Trecho de artigo sobre as **lutas** na Educação Física escolar. Primeiro, define as lutas: disputas em que se tenta dominar o oponente com técnicas de desequilíbrio, contusão, imobilização ou expulsão de um espaço, com regras para punir violência e deslealdade. Depois amplia: as lutas ajudam no desenvolvimento das pessoas e **não são só técnicas**, mas também um **conjunto de valores culturais construídos e reconstruídos ao longo do tempo**, a ser pensado como instrumento de **aprendizagem e socialização**.\n\nA pergunta: em que se baseia a reflexão crítica do texto sobre as lutas?",
        "A virada do texto está no \"Assim, é importante lembrar\": as lutas não se resumem a golpes e regras; elas carregam **valores culturais** que mudam com o tempo e servem para **socializar**. Ou seja, o texto valoriza o **contexto social e cultural** em que a luta é praticada e aprendida. Resposta **C**.",
        {"A": "Os métodos (técnicas) aparecem na definição, mas o texto diz justamente que as lutas **não são somente** técnicas.",
         "B": "O texto não se afasta da competição: diz que as lutas podem ser entendidas \"como esporte\" e também como reflexão e relaxamento.",
         "D": "As regras punem violência, mas o texto não propõe a luta como forma de incentivar uma postura pacífica.",
         "E": "A regulamentação é citada como característica, não como benefício que fundamenta a reflexão."},
        "Em textos que começam com uma **definição técnica** e depois dizem \"não são somente...\", a ideia principal costuma estar na ampliação que vem depois.",
        [rec("luta", "A"), rec("luta_marajoara", "correta"), rec("mem21", "analise", "Memorize Vestibular"), rec("hp21", "B", "Hplus Medicina")],
        [cl(EF, "Estudo das práticas corporais", "as lutas", "Lutas como valores culturais e instrumento de socialização"),
         cl(EF, "Estudo das práticas corporais", "o corpo no mundo dos símbolos e como produção da cultura", "Práticas corporais construídas historicamente")],
        "**Objetivo:** reconhecer a dimensão cultural e social das lutas, além da técnica.\n\n**O que facilita:** a frase final do texto resume a tese.\n\n**O que dificulta:** a alternativa C usa \"contexto social\", expressão que não aparece no texto; o estudante precisa associá-la a \"valores culturais\" e \"socialização\". B e D parecem \"politicamente corretas\" e atraem.\n\n**Dados do INEP:** habilidade H11 (reconhecer a linguagem corporal como meio de interação social); difícil (cerca de 640 pontos).",
        "Peça que grupos pesquisem lutas de diferentes culturas (capoeira, huka-huka, luta marajoara, judô) e apresentem: onde surgiu, que valores carrega, como mudou com o tempo. Uma vivência com jogos de oposição (empurrar para fora de um círculo) ajuda a discutir regras e respeito.",
        "A capoeira é patrimônio cultural imaterial da humanidade pela UNESCO desde 2014, exemplo de luta que reúne técnica, música e história. Lutas também aparecem com frequência em projetos sociais em comunidades.",
        recp("luta", "luta_marajoara"),
        ft(21)),
    "22": mc(
        "Trecho de Adélia Prado. Um velho da roça pergunta o preço da batata: dez. Ele diz que lá embaixo está oito, e o vendedor responde com grosseria: \"Por que não comprou lá embaixo, então?\". O velho se encolhe, fica \"mais murcho\" e sai \"como um cachorro\". Glória, que assistia, larga as compras **com nojo** do seu \"miserável poder de comprar coisas\" a 10 o quilo e de ser tratada como **\"primeira-ministra\"** pelo vendedor.\n\nA pergunta: o que essa tensão entre os personagens revela?",
        "Os dois clientes compram a mesma batata pelo mesmo preço, mas são tratados de forma **oposta**: o velho pobre da roça é humilhado; Glória, que tem mais dinheiro, é bajulada. Ela percebe a injustiça e sente nojo da própria posição. A cena revela uma **contradição social causada pela diferença de classe**. Resposta **A**.",
        {"B": "A pobreza do velho aparece, mas o foco da cena é o **contraste** entre o tratamento dado a ele e a Glória, não as condições de vida do trabalhador em geral.",
         "C": "O velho não é indiferente: ele \"engoliu em seco\", ficou \"mais murcho\" e saiu humilhado.",
         "D": "Ninguém enfrenta o conflito: o velho recua, e Glória só larga as compras.",
         "E": "A diferença de tratamento não é por gênero; é pela aparência de poder de compra."},
        "Em cenas de conflito, compare **como cada personagem é tratado**. Tratamentos diferentes em situações iguais revelam o que a cena critica.",
        [rec("mem22", "analise", "Memorize Vestibular"), rec("hp22", "B", "Hplus Medicina")],
        [cl(LP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Desigualdade de classe no tratamento a clientes (Adélia Prado)"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Comparações que animalizam e diminuem o personagem")],
        "**Objetivo:** interpretar uma cena narrativa como representação de desigualdade social.\n\n**O que facilita:** a reação de Glória explicita a crítica.\n\n**O que dificulta:** B também fala de pobreza e parece correta; é preciso perceber que a cena se constrói pelo contraste entre dois clientes.\n\n**Dados do INEP:** habilidade H16 (relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário); dificuldade mediana (cerca de 565 pontos).\n\n**Observação:** a ficha não usa leitura de apoio sobre a autora porque a busca não encontrou um verbete adequado; as resoluções indicadas tratam da questão.",
        "Peça que os alunos reescrevam a cena do ponto de vista do velho. Depois, discuta as comparações usadas pela narradora (\"cabecinha de um boneco\", \"saiu como um cachorro\") e o efeito delas.",
        "Adélia Prado recebeu o Prêmio Camões em 2024, o mais importante da literatura em língua portuguesa. Discriminação no atendimento por aparência ou classe social é tema de denúncias frequentes em lojas e serviços.",
        [],
        ft(22)),
    "23": mc(
        "Cordel de José Maria de Fortaleza chamado \"A gramática em cordel\". Em estrofes rimadas, ele explica **ditongo, tritongo e hiato**, lista as **classes de palavras** e define a **preposição** (palavra invariável que liga duas outras).\n\nA pergunta: por que, além da função poética, há também a função **metalinguística**?",
        "A função metalinguística aparece quando a **linguagem fala da própria linguagem**. Aqui, o poema usa a língua portuguesa para **explicar a língua portuguesa** (sílabas, classes de palavras, preposição). A língua é o tema do texto. Resposta **E**.",
        {"A": "Prestar informação é traço da função **referencial**. O cordel informa, mas o que o torna metalinguístico é **sobre o que** ele informa.",
         "B": "Usar a norma-padrão não torna um texto metalinguístico; muitos textos seguem a norma e falam de outros assuntos.",
         "C": "Efeito estilístico (rima, ritmo) é marca da função **poética**, que a questão já reconheceu.",
         "D": "A primeira pessoa (\"Acho\", \"Sabemos\") é marca da função **emotiva**, e aparece pouco."},
        "Metalinguagem = **código explicando o código**: dicionário, aula de gramática, poema sobre poesia, filme sobre cinema.",
        [rec("funcoes", "correta"), rec("cordel", "enunciado"), rec("mem23", "analise", "Memorize Vestibular"), rec("hp23", "A", "Hplus Medicina")],
        [cl(LP, FUN, "Funções da linguagem", "Função metalinguística num cordel que explica gramática"),
         cl(LP, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Cordel com finalidade didática")],
        "**Objetivo:** reconhecer a função metalinguística e diferenciá-la das demais.\n\n**O que facilita:** o próprio título (\"A gramática em cordel\").\n\n**O que dificulta:** A pode atrair quem associa \"explicar\" a \"informar\".\n\n**Dados do INEP:** habilidade H19 (analisar a função da linguagem predominante nos textos em situações específicas de interlocução); fácil (cerca de 546 pontos).",
        "Desafie os alunos a escrever uma estrofe de cordel (sextilha, com rimas nos versos pares) explicando um conteúdo de qualquer disciplina. Depois, cada um diz que funções da linguagem aparecem no texto que criou.",
        "A literatura de cordel foi reconhecida pelo Iphan como patrimônio cultural imaterial brasileiro em 2018. Cordelistas contemporâneos usam a forma para divulgar ciência, saúde e direitos.",
        recp("funcoes", "cordel"),
        ft(23)),
    "24": mc(
        "Crônica de Carlos Heitor Cony com o título **\"S. Exa., o leitor\"** (S. Exa. = Sua Excelência). O autor diz que não tem nada contra leitores, mas que não se deve bajulá-los, porque \"nem sempre os fregueses do nosso produto têm razão\". Conta que muitos leitores **furiosos** ameaçam cancelar a assinatura quando discordam de algo. Dá um exemplo: o jornal em que trabalhava criticou o governo antes de 1964 e continuou criticando o regime militar depois; muitos leitores se revoltaram, mas a linha editorial não tinha mudado. \"Alguns leitores custaram a perceber isso.\"\n\nA pergunta: por que o autor usa o pronome de tratamento no título?",
        "\"Sua Excelência\" é o tratamento dado a altas autoridades. Aplicado ao leitor comum, ele soa **exagerado de propósito**: o autor está zombando do leitor que se comporta como se mandasse no jornal, ameaçando cancelar a assinatura a cada opinião de que não gosta. É **ironia** sobre o comportamento desses interlocutores. Resposta **C**.",
        {"A": "Seria a leitura literal do pronome. O texto mostra o contrário: o autor critica a ideia de que o leitor sempre tem razão.",
         "B": "O pronome não suaviza a opinião; ele a reforça pelo exagero.",
         "D": "A crônica é cheia de informalidade (\"vamos e venhamos\", \"era troço pra burro\"). O tratamento formal no título não cria um contexto formal.",
         "E": "\"Excelência\" costuma ser usado para políticos, mas aqui o alvo é o **leitor**, como diz o próprio título."},
        "Quando uma palavra de **respeito exagerado** aparece num texto que critica alguém, suspeite de **ironia**.",
        [rec("mem24", "analise", "Memorize Vestibular"), rec("hp24", "A", "Hplus Medicina")],
        [cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais", "Pronome de tratamento (\"S. Exa.\") com efeito irônico"),
         cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Relação entre cronista e leitores de jornal")],
        "**Objetivo:** reconhecer o efeito irônico de um pronome de tratamento formal num texto de registro misto.\n\n**O que facilita:** a crônica critica abertamente os leitores \"furibundos\".\n\n**O que dificulta:** o comando fala de \"alternância de registros\", o que leva a D. E a menção ao golpe de 1964 puxa para E (políticos).\n\n**Dados do INEP:** habilidade H23; difícil (cerca de 630 pontos).",
        "Peça que os alunos listem os pronomes de tratamento (Vossa Excelência, Vossa Senhoria, Vossa Majestade) e criem frases irônicas com eles, como em memes e comentários de rede social. Discuta a diferença entre respeito e ironia.",
        "Leitores que cancelam assinaturas ou deixam de seguir veículos por discordar de uma opinião são comuns também nas redes sociais. A crônica ajuda a discutir a diferença entre linha editorial e preferência partidária.",
        [],
        ft(24)),
    "25": mc(
        "Poema de Conceição Evaristo, \"A roda dos não ausentes\". O eu lírico fala de um corpo \"alquebrado\" e de **pedaços** de si que guardam na memória o encaixe de **outros pedaços**. Sons \"estilhaçados\" formam partes de uma música inteira. No fim, ela traça **\"a nossa roda\"**, em que **os de ontem, os de hoje e os de amanhã** se reconhecem nos pedaços uns dos outros. A última palavra: \"Inteiros\".\n\nA pergunta: a que remete a expressividade do poema?",
        "O poema começa no \"eu\" (meu corpo, meus pedaços) e termina no **\"nós\"** (\"a nossa roda\"). Os pedaços de cada pessoa se juntam aos dos que vieram antes e dos que virão. A identidade se completa na **memória partilhada** de um grupo ao longo do tempo: a **memória coletiva**. Os \"não ausentes\" do título são os que, mesmo tendo partido, continuam presentes nessa roda. Resposta **C**.",
        {"A": "Há fragmentação, mas não resignação: o poema termina com \"Inteiros\", isto é, com reconstrução.",
         "B": "O poema não esquece o passado; ao contrário, o guarda e o reúne (\"cada pedaço que guardo de mim\").",
         "D": "Não há referência explícita a um projeto político.",
         "E": "O movimento do poema é do particular para o **coletivo**, e não o contrário."},
        "Repare nos **pronomes**: quando um poema passa do \"eu\" para o \"nós\", ele costuma apontar para algo coletivo.",
        [rec("ponciá", "correta"), rec("mem25", "analise", "Memorize Vestibular"), rec("hp25", "A", "Hplus Medicina")],
        [cl(LP, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Memória coletiva e ancestralidade na poesia de Conceição Evaristo"),
         cl(LP, LIT, "produção literária e processo social", "Literatura afro-brasileira contemporânea")],
        "**Objetivo:** interpretar imagens poéticas (pedaços, roda) como expressão de memória coletiva.\n\n**O que facilita:** os versos finais (\"os de ontem, os de hoje, / e os de amanhã\").\n\n**O que dificulta:** muito. O poema é abstrato, com sintaxe pouco usual (\"O nada e o não, / ausência alguma, / borda em mim o empecilho\") e imagens de fragmentação que puxam para A. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H16; dificílima (cerca de 722 pontos).",
        "Apresente o conceito de **escrevivência**, criado por Conceição Evaristo (escrita que nasce da experiência coletiva, sobretudo de mulheres negras). Peça que os alunos tragam um objeto ou uma história de família e montem uma \"roda\" de memórias da turma.",
        "Conceição Evaristo foi homenageada no carro abre-alas do Império Serrano no carnaval do Rio de 2026 e tem obras em listas de vestibulares. É uma das escritoras mais estudadas da literatura brasileira contemporânea.",
        recp("ponciá"),
        ft(25)),
    "26": mc(
        "Texto jornalístico de 2024 sobre a fumaça dos incêndios que cobriu o Brasil, retomando a canção \"É tudo pra ontem\", de Emicida, que \"acolheu\" as pessoas na pandemia. A autora escreve de São Paulo, com calor e umidade muito baixa; o vizinho diz que esse é \"o novo normal\". Ela cita Emicida (\"morte é quando a tragédia vira um costume\") e escreve: **\"É uma tragédia sem fronteiras, como a covid\"**, mas agora sem vírus para culpar nem vacina: os culpados somos nós.\n\nA pergunta: em que trecho está a **comparação** usada para alertar sobre a gravidade do problema?",
        "Comparação é aproximar duas coisas, em geral com uma palavra como **\"como\"**. No trecho \"É uma tragédia sem fronteiras, **como** a covid\", a autora aproxima a crise da fumaça de uma tragédia que todos viveram e lembram como gravíssima. Isso faz o leitor medir o tamanho do problema. Resposta **D**.",
        {"A": "\"Já houve dias piores\" é a fala do vizinho, que até **relativiza** o problema. Não há comparação com outro fato.",
         "B": "\"O novo normal\" mostra a naturalização do problema, mas não compara com nada.",
         "C": "É uma definição poética de morte, citada da canção. Não compara a fumaça com outra tragédia.",
         "E": "É uma pergunta retórica que responsabiliza o leitor, não uma comparação."},
        "Para achar uma **comparação**, procure conectivos como \"como\", \"tal qual\", \"assim como\", \"igual a\".",
        [rec("incendios24", "correta"), rec("incendios_sp24", "enunciado"), rec("mem26", "analise", "Memorize Vestibular"), rec("hp26", "C", "Hplus Medicina")],
        [cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Comparação (\"como a covid\") como estratégia argumentativa"),
         cl(LP, FUN, "Intertextualidade", "Citação de canção de Emicida em texto jornalístico")],
        "**Objetivo:** identificar a estratégia argumentativa de comparação.\n\n**O que facilita:** o conectivo \"como\" marca a comparação.\n\n**O que dificulta:** C é uma frase forte e citada no texto, e E é uma pergunta de efeito; ambas são estratégias argumentativas, mas não de comparação.\n\n**Dados do INEP:** habilidade H24 (reconhecer no texto estratégias argumentativas empregadas para o convencimento do público); dificuldade mediana (cerca de 586 pontos).",
        "Traga notícias de 2024 sobre os incêndios e peça que os alunos identifiquem as estratégias usadas para convencer o leitor (dados, citação, comparação, pergunta retórica). Depois, que escrevam um parágrafo usando uma comparação.",
        "Em 2024, os incêndios atingiram milhões de hectares na Amazônia, no Cerrado e no Pantanal, e a fumaça chegou a cidades do Sudeste e do Centro-Oeste. Segundo o Ibama, a maior parte das queimadas tem origem humana.",
        recp("incendios24", "incendios_sp24"),
        ft(26)),
    "27": mc(
        "Texto do IPEA sobre o **talian**, língua formada **no Brasil** a partir do encontro de imigrantes que falavam dialetos do Vêneto (Itália). Ela tem muitos falantes no Sul: é **língua oficial** junto com o português em Serafina Corrêa (RS); cerca de 500 mil pessoas a usam; há rádios com programas em talian; é **patrimônio imaterial** do Rio Grande do Sul; e já é considerada **língua nacional brasileira**.\n\nA pergunta: por que o talian é apontado como parte do patrimônio linguístico brasileiro?",
        "Todos os dados do texto convergem para uma ideia: o talian **nasceu e vive aqui**, falado por comunidades descendentes de imigrantes, sobretudo no Rio Grande do Sul e em Santa Catarina. Por isso ele **representa essas comunidades** e faz parte da diversidade linguística do país. Resposta **C**.",
        {"A": "Os programas de rádio são uma **prova** de que a língua está viva, não a razão de ela ser patrimônio. E o texto fala de rádios no Sul e no Centro-Oeste, não \"pelo país\".",
         "B": "O talian resulta do encontro de **dialetos vênetos** entre si, no Brasil, e não do encontro entre italiano e português.",
         "D": "O texto não diz que o talian serve para traduzir termos do italiano.",
         "E": "O grupo de trabalho é a fonte de um dado (500 mil falantes), não a justificativa para o talian ser patrimônio."},
        "Quando o texto lista vários fatos, pergunte o que eles têm **em comum**. A alternativa certa costuma ser a ideia que reúne todos.",
        [rec("linguas_br", "correta"), rec("veneta", "B"), rec("imig_it_rs", "enunciado"), rec("mem27", "analise", "Memorize Vestibular"), rec("hp27", "A", "Hplus Medicina")],
        [cl(LP, "Estudo dos aspectos linguísticos em diferentes textos", "organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- semânticas)", "Talian como patrimônio linguístico de comunidades do Sul"),
         cl(LP, "Estudo dos aspectos linguísticos da língua portuguesa", "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais", "Línguas de imigração e diversidade linguística no Brasil")],
        "**Objetivo:** reconhecer línguas de imigração como parte do patrimônio linguístico brasileiro.\n\n**O que facilita:** o texto deixa claro que a língua é falada por comunidades do Sul.\n\n**O que dificulta:** B parece correta para quem associa \"imigração italiana\" a \"italiano + português\".\n\n**Dados do INEP:** habilidade H20; fácil (cerca de 524 pontos).",
        "Pergunte à turma que línguas, além do português, são faladas na região ou na família (línguas indígenas, de imigração, Libras). Monte um mapa linguístico da sala e discuta por que o Brasil não é um país de uma língua só.",
        "O talian foi reconhecido pelo Iphan como Referência Cultural Brasileira em 2014, e Serafina Corrêa recebeu o título de capital nacional do talian em 2015. Vários municípios brasileiros têm línguas cooficiais, indígenas ou de imigração.",
        recp("linguas_br", "veneta", "imig_it_rs"),
        ft(27)),
    "28": mc(
        "Notícia sobre o lançamento de um **selo dos Correios** pelos 10 anos do **Maio Amarelo**, movimento pela segurança no trânsito. O dirigente do Observatório Nacional de Segurança Viária diz que a campanha fará um chamamento, **\"No trânsito, escolha a vida!\"**, para chamar a atenção da sociedade para boas escolhas. O selo traz o laço amarelo e essa frase.\n\nA pergunta: a função da linguagem do chamamento reforça qual objetivo?",
        "\"Escolha\" está no **imperativo**: é um apelo direto ao leitor. Essa é a **função conativa (apelativa)**, centrada no destinatário, que tenta convencê-lo a mudar de atitude. O objetivo é **sensibilizar** as pessoas para aderirem à campanha e fazerem escolhas seguras no trânsito. Resposta **B**.",
        {"A": "Apresentar o tema seria a função **referencial** (informar). O chamamento não informa: ele pede uma atitude.",
         "C": "O contexto de lançamento (cerimônia, selo, carimbo) está na notícia, não no chamamento.",
         "D": "O chamamento não comenta a própria linguagem; isso seria metalinguagem.",
         "E": "Garantir o contato entre os participantes seria a função **fática**, que não é o caso."},
        "**Verbo no imperativo** (\"escolha\", \"use\", \"faça\") é a marca mais comum da função **conativa**, típica de campanhas e anúncios.",
        [rec("funcoes", "correta"), rec("maio_amarelo", "enunciado"), rec("mem28", "analise", "Memorize Vestibular"), rec("hp28", "A", "Hplus Medicina")],
        [cl(LP, FUN, "Funções da linguagem", "Função conativa (imperativo) em slogan de campanha de trânsito"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Campanha de conscientização: sensibilizar o público")],
        "**Objetivo:** reconhecer a função conativa e relacioná-la ao propósito de uma campanha.\n\n**O que facilita:** o imperativo \"escolha\".\n\n**O que dificulta:** A, porque o chamamento também resume o tema da campanha; é preciso perceber a diferença entre informar e convencer.\n\n**Dados do INEP:** habilidade H19; fácil (cerca de 548 pontos).",
        "Peça que os alunos criem slogans para uma campanha da escola (lixo, uso do celular, respeito) usando o imperativo. Depois, que reescrevam os slogans na função referencial e comparem o efeito.",
        "O Maio Amarelo foi criado em 2014 pelo Observatório Nacional de Segurança Viária. \"No trânsito, escolha a vida\" foi o tema de 2023. O Brasil ainda registra dezenas de milhares de mortes no trânsito por ano.",
        recp("funcoes", "maio_amarelo"),
        ft(28)),
    "29": mc(
        "Tirinha de André Dahmer. No 1º quadro, João (de traje laranja e capacete) segura na frente do rosto uma **foto de um ator famoso** e diz: \"João é higiênico, sensível, feminista e pai presente\". No 2º, a mulher responde: \"Parece mentira! Era tudo o que eu procurava!\". No 3º, aparece outro personagem, de aparência desleixada: \"Ela disse sim, mas você terá que **tomar um banho**, João\".\n\nA pergunta: ao retratar aplicativos de relacionamento, a tirinha articula texto e imagem para quê?",
        "A tirinha imita um perfil de aplicativo: uma foto que não é do usuário e uma lista de qualidades perfeitas. O último quadro revela a verdade: o João \"higiênico\" precisa tomar banho. A piada mostra que **o que se publica on-line pode ser falso**, e faz o leitor pensar na **veracidade das informações** nesses perfis. A fala \"Parece mentira!\" é um aviso irônico. Resposta **E**.",
        {"A": "A tirinha não descreve padrões de relacionamento amoroso; ela trata da distância entre perfil e realidade.",
         "B": "Não há comparação entre atitudes de vários usuários para mostrar que são todas iguais.",
         "C": "Nada indica uso excessivo de aplicativos.",
         "D": "A superficialidade poderia ser discutida, mas o humor está na **mentira** do perfil, não em comportamentos superficiais em geral."},
        "Em tirinhas, o **último quadro** costuma desmontar o que os primeiros sugerem. Pergunte: o que foi revelado no final?",
        [rec("dahmer", "enunciado"), rec("mem29", "analise", "Memorize Vestibular"), rec("hp29", "D", "Hplus Medicina")],
        [cl(LP, "Estudo dos gêneros digitais", "a caracterização dos interlocutores na comunicação tecnológica", "Perfis falsos em aplicativos de relacionamento"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Tirinha: foto colada e revelação no último quadro")],
        "**Objetivo:** interpretar a crítica de uma tirinha sobre a comunicação digital.\n\n**O que facilita:** a foto colada sobre o rosto e a fala \"Parece mentira!\".\n\n**O que dificulta:** quase nada; D é a alternativa que mais atrai, por ser uma crítica genérica plausível.\n\n**Dados do INEP:** habilidade H21 (reconhecer em textos de diferentes gêneros recursos verbais e não verbais utilizados com a finalidade de criar e mudar comportamentos e hábitos); facílima (cerca de 445 pontos), a mais fácil da prova de Linguagens.",
        "Use a tirinha para falar de golpes em aplicativos e redes (perfis falsos, fotos roubadas). Peça que os alunos listem sinais de que um perfil pode ser falso e como verificar uma foto (busca reversa de imagem).",
        "Golpes com perfis falsos em aplicativos de relacionamento, os chamados \"golpes do amor\", são alvo de alertas frequentes de polícias e bancos. A inteligência artificial tornou mais fácil criar fotos e textos falsos convincentes.",
        recp("dahmer"),
        ft(29)),
    "30": mc(
        "Trecho de *Pedagogia da autonomia*, de Paulo Freire. Ele afirma que a prática do professor não pode ser neutra e exige uma tomada de posição. Em seguida, repete várias vezes a mesma construção: **\"Sou professor a favor de... contra...\"** (a favor da decência contra o despudor, da liberdade contra o autoritarismo, da democracia contra a ditadura etc.).\n\nA pergunta: o que marca a progressão temática do texto, reforçando o ponto de vista do autor?",
        "O texto avança pela **repetição da mesma estrutura de frase**: \"Sou professor a favor de X contra Y\". A cada repetição, um novo valor é acrescentado, e o leitor sente o peso acumulado da tomada de posição. Esse recurso se chama **anáfora** (repetição no início de frases). Resposta **D**.",
        {"A": "Não há hipóteses (\"se...\", \"talvez\"); o autor faz afirmações categóricas.",
         "B": "A primeira pessoa está presente, mas não é ela que faz o texto avançar; o que organiza a progressão é o molde repetido.",
         "C": "Há poucos elementos coesivos (conectivos). O texto avança justamente pela repetição, não por conectivos.",
         "E": "As palavras de sentido oposto (antíteses) aparecem **dentro** da estrutura repetida. Elas reforçam cada frase, mas o que marca a progressão é a repetição do molde."},
        "Quando várias frases seguidas **começam do mesmo jeito**, a repetição é o recurso principal: ela dá ritmo e ênfase.",
        [rec("ped_autonomia", "enunciado"), rec("figuras", "correta"), rec("mem30", "analise", "Memorize Vestibular"), rec("hp30", "E", "Hplus Medicina")],
        [cl(LP, ARG, "organização e progressão textual", "Progressão por repetição de estrutura sintática (anáfora)"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Sintaxe e pontuação", "Paralelismo sintático")],
        "**Objetivo:** identificar o recurso que organiza a progressão de um texto argumentativo.\n\n**O que facilita:** a repetição de \"Sou professor\" salta aos olhos.\n\n**O que dificulta:** E e B descrevem traços verdadeiros do texto (antíteses, primeira pessoa). O estudante precisa escolher o que **marca a progressão**, e não só o que está presente.\n\n**Dados do INEP:** habilidade H18; dificuldade mediana (cerca de 608 pontos).",
        "Peça que os alunos escrevam um parágrafo no mesmo molde: \"Sou estudante a favor de... contra...\". Depois, leia em voz alta alguns e discuta o efeito de ritmo e ênfase da repetição. Vale comparar com discursos famosos que usam anáfora.",
        "Paulo Freire é o Patrono da Educação Brasileira por lei de 2012 e um dos autores mais citados em trabalhos acadêmicos de educação no mundo. *Pedagogia da autonomia*, de 1996, é um de seus últimos livros.",
        recp("ped_autonomia", "figuras"),
        ft(30)),
}

salvar(PROVA, F)

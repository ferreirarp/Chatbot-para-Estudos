#!/usr/bin/env python3
"""ENEM 2025, reaplicação (2ª aplicação/PPL), 1º dia (caderno 1, azul): fichas das questões 61 a 70."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_reaplicacao_D1_CD1"
SOC, HIS, FIL, GEO = "Sociologia", "História", "Filosofia", "Geografia"
FORM = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
HP = "https://hplusmed.com.br/resolve/enem/2025/segunda-aplicacao/questao-{n}/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2025-ppl/dia-1-questao-{n}"
BP = "https://www.bemparana.com.br/noticias/brasil/questoes-do-enem-2025-foram-retiradas-do-calculo-da-nota-pela-dificuldade/"

for n in range(61, 71):
    novo(f"hp{n}", f"Resolução comentada da questão {n} (2ª aplicação)", HP.format(n=n), "comentario")
    novo(f"mem{n}", f"Resolução passo a passo da questão {n} (ENEM 2025 PPL)", MEM.format(n=n), "comentario")
novo("bemparana", "Questões do ENEM 2025 foram retiradas do cálculo da nota (Bem Paraná)", BP, "artigo")
novo("roosevelt", "Presidência de Theodore Roosevelt (política do Big Stick)", "https://pt.wikipedia.org/wiki/Presid%C3%AAncia_de_Theodore_Roosevelt", "wikipedia")
novo("corolario", "Corolário Roosevelt", "https://pt.wikipedia.org/wiki/Corol%C3%A1rio_Roosevelt", "wikipedia")
novo("maceio", "Afundamento do solo de Maceió", "https://pt.wikipedia.org/wiki/Afundamento_do_solo_de_Macei%C3%B3", "wikipedia")
novo("sal_gema", "Sal-gema", "https://pt.wikipedia.org/wiki/Sal-gema", "wikipedia")
novo("violencia_mulher", "Violência contra a mulher no Brasil", "https://pt.wikipedia.org/wiki/Viol%C3%AAncia_contra_a_mulher_no_Brasil", "wikipedia")
novo("maria_penha", "Maria da Penha (e a lei que leva seu nome)", "https://pt.wikipedia.org/wiki/Maria_da_Penha_Maia_Fernandes", "wikipedia")
novo("petrosix", "Processo Petrosix (extração de óleo de xisto)", "https://pt.wikipedia.org/wiki/Processo_Petrosix", "wikipedia")
novo("six", "Unidade de Industrialização do Xisto (São Mateus do Sul, PR)", "https://pt.wikipedia.org/wiki/Unidade_de_Industrializa%C3%A7%C3%A3o_do_Xisto", "wikipedia")
novo("fapesp_quilombos", "A economia dos quilombos (Revista Pesquisa FAPESP)", "https://revistapesquisa.fapesp.br/a-economia-dos-quilombos/", "artigo")
novo("escravidao_br", "Escravidão no Brasil", "https://pt.wikipedia.org/wiki/Escravid%C3%A3o_no_Brasil", "wikipedia")
novo("plano_metas", "Plano de Metas (governo JK)", "https://pt.wikipedia.org/wiki/Plano_de_Metas", "wikipedia")
novo("milagre", "Milagre econômico brasileiro", "https://pt.wikipedia.org/wiki/Milagre_econ%C3%B4mico_brasileiro", "wikipedia")
novo("nicomaco", "Ética a Nicômaco", "https://pt.wikipedia.org/wiki/%C3%89tica_a_Nic%C3%B4maco", "wikipedia")
novo("etica_virtudes", "Ética das virtudes", "https://pt.wikipedia.org/wiki/%C3%89tica_das_virtudes", "wikipedia")
novo("moda_imperial", "Moda no Brasil Imperial", "https://pt.wikipedia.org/wiki/Moda_no_Brasil_Imperial", "wikipedia")
novo("ouvidor", "Rua do Ouvidor (Rio de Janeiro)", "https://pt.wikipedia.org/wiki/Rua_do_Ouvidor_(Rio_de_Janeiro)", "wikipedia")
novo("hist_textil", "História do vestuário e dos têxteis", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_do_vestu%C3%A1rio_e_dos_t%C3%AAxteis", "wikipedia")
novo("ambientalismo", "Ambientalismo (inclui o princípio responsabilidade de Hans Jonas)", "https://pt.wikipedia.org/wiki/Ambientalistas", "wikipedia")
novo("uberizacao", "Uberização", "https://pt.wikipedia.org/wiki/Uberiza%C3%A7%C3%A3o", "wikipedia")
novo("cap_plataforma", "Capitalismo de plataforma", "https://pt.wikipedia.org/wiki/Capitalismo_de_plataforma", "wikipedia")


def ft(n):
    return (HP.format(n=n), MEM.format(n=n))


F = {
    "61": mc(
        "Dois momentos da política externa dos Estados Unidos:\n- **Texto I**: o apresentador do BBB 21 cita a frase de um presidente americano do início do século XX: **\"fale manso, mas carregue um grande porrete\"** (o *Big Stick*): todos respeitam quem mostra que tem força.\n- **Texto II**: depois de 1945, os EUA mudaram de política na Europa: passaram a usar seu poder para **impedir avanços da URSS** (\"obstruir, mas não destruir\").\n\nA pergunta: que estratégia geopolítica é comum aos dois momentos?",
        "Nos dois casos, os EUA usam o **poder militar como ameaça**: no *Big Stick*, o \"porrete\" é a força armada (a Marinha) que garante respeito na América Latina; no pós-guerra, é a força que \"obstrui\" a expansão soviética, a chamada **contenção**, na Guerra Fria. A estratégia comum é a **capacidade de atuação bélica**, usada para dissuadir. Resposta **B**.",
        {"A": "Fontes de energia não aparecem em nenhum dos textos.",
         "C": "O *Big Stick* envolveu poder naval, mas o texto II trata da Europa continental. A estratégia comum é a força militar em geral, não só o controle dos mares.",
         "D": "Parques industriais não são mencionados.",
         "E": "Nenhum dos textos fala de identidade étnica."},
        "\"Porrete\", \"força\", \"obstruir\": quando a política externa se apoia em mostrar força para ser respeitada, pense em **poder militar** e **dissuasão**.",
        [rec("roosevelt", "correta"), rec("corolario", "dica"), rec("mem61", "analise", "Memorize Vestibular"), rec("hp61", "C", "Hplus Medicina")],
        [cl(HIS, FORM, "Geopolítica e conflitos entre os séculos XIX e XX", "Big Stick e política de contenção: poder militar como estratégia"),
         cl(GEO, FORM, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Dissuasão e hegemonia norte-americana")],
        "**Objetivo:** identificar a estratégia comum (poder bélico) em dois momentos da política externa dos EUA.\n\n**O que facilita:** a imagem do \"grande porrete\".\n\n**O que dificulta:** o texto II fala de \"obstruir\" de forma abstrata; é preciso saber que se trata da contenção militar da URSS. C atrai quem lembra do poder naval de Roosevelt.\n\n**Dados do INEP:** habilidade H9 (comparar o significado histórico-geográfico das organizações políticas e socioeconômicas em escala local, regional ou mundial); dificuldade mediana (cerca de 594 pontos).",
        "Use a citação do BBB para mostrar como conceitos históricos aparecem na cultura pop. Depois, peça que os alunos pesquisem intervenções dos EUA na América Central no início do século XX (Panamá, Cuba) e a criação da OTAN em 1949.",
        "Os Estados Unidos mantêm o maior orçamento militar do mundo e centenas de bases no exterior. A ideia de dissuasão segue no centro de debates sobre a OTAN e a guerra na Ucrânia.",
        recp("roosevelt", "corolario"),
        ft(61)),
    "62": mc(
        "Texto da revista *piauí* sobre o desastre de **Maceió**: as **35 minas de sal-gema** da Braskem, escavadas a cerca de 1 km de profundidade desde os anos 1970, provocaram o **afundamento progressivo do solo** a partir de 2018. Em 2019 o processo acelerou (5 cm por hora), a prefeitura decretou emergência e, em dezembro, a mina 18, sob o bairro Mutange, começou a desmoronar.\n\nA pergunta: o problema foi causado por quê?",
        "Ao retirar o sal do subsolo, a mineração deixou **grandes cavidades**. Sem sustentação, o terreno acima começou a **ceder e afundar**: rachaduras, afundamento lento e desmoronamento. Esse deslocamento de terreno pela gravidade é um **movimento de massa** (aqui, subsidência), que foi **ampliado** pela ação humana. Resposta **D**.",
        {"A": "O manto é uma camada profunda da Terra (dezenas a milhares de quilômetros); as minas tinham cerca de 1 km. Não há \"retração do manto\" envolvida.",
         "B": "Margem continental é a borda submersa dos continentes; não se relaciona com o afundamento de bairros.",
         "C": "O problema não foi a queda do nível de aquíferos, e sim as cavidades deixadas pela extração do sal.",
         "E": "Agentes exógenos (chuva, vento, rios) agem na superfície. A causa foi a mineração no subsolo."},
        "Movimentos de massa = deslocamento de solo e rocha pela gravidade (deslizamentos, desmoronamentos, **afundamentos**). Atividades humanas podem desencadeá-los ou ampliá-los.",
        [rec("maceio", "correta"), rec("sal_gema", "enunciado"), rec("bemparana", "analise", "Bem Paraná"), rec("hp62", "A", "Hplus Medicina")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Afundamento do solo em Maceió por mineração de sal-gema"),
         cl(GEO, NAT, "Estrutura interna da terra", "Subsidência como movimento de massa induzido pela ação humana")],
        "**Objetivo:** relacionar uma atividade de mineração a um processo de movimento de massa (subsidência).\n\n**O que facilita:** o texto descreve claramente o afundamento do solo.\n\n**O que dificulta:** as alternativas usam termos de geologia (manto, margem continental, agentes exógenos) que confundem.\n\n**Questão retirada da nota:** segundo reportagem do Bem Paraná, o INEP retirou esta questão do cálculo da nota da reaplicação por **baixa discriminação** (ela não diferenciou bem os candidatos que dominam o conteúdo dos que não dominam). Por isso não há nível de dificuldade divulgado. O banco registra habilidade H29 e gabarito D, que esta ficha segue. A questão continua boa para estudo.",
        "Mostre imagens de satélite do antes e depois dos bairros atingidos em Maceió. Discuta: quem foi afetado (mais de 50 mil pessoas tiveram de sair de casa), quem responde pelo dano e como o licenciamento ambiental deveria funcionar.",
        "O afundamento de Maceió é considerado um dos maiores desastres urbanos causados por mineração no mundo. Bairros inteiros, como Pinheiro e Mutange, foram esvaziados, e o caso segue em discussão na Justiça.",
        recp("maceio", "sal_gema"),
        (HP.format(n=62), BP)),
    "63": mc(
        "Texto sobre violência contra a mulher. Chamar de \"crime passional\" a agressão de homens contra as companheiras ajudou a aceitar essa violência por décadas. Até os anos 1970, ela era vista como aceitável, por pertencer à **esfera privada**: \"em briga de marido e mulher, não se mete a colher\". Os **movimentos feministas** responderam: \"Ah, mas se mete sim\".\n\nA pergunta: que posicionamento esses movimentos contestaram?",
        "O ditado expressa a ideia de que o que acontece **dentro da família** é assunto só do casal, mesmo a violência. Essa visão faz parte do **modelo patriarcal**, em que o homem manda na casa, e trata como **natural** a privacidade familiar que esconde agressões. As feministas contestaram essa **naturalização** e defenderam que a violência doméstica é assunto público. Resposta **B**.",
        {"A": "O texto não fala de tarefas domésticas.",
         "C": "As feministas defendiam justamente **expor** a violência privada; não contestavam a divulgação de assuntos particulares.",
         "D": "O texto critica o uso da \"paixão\" para justificar crimes, mas não é a valorização do amor no casamento que está em jogo.",
         "E": "Igualdade política nas instituições não é o tema do texto."},
        "Lema feminista útil para o ENEM: **\"o pessoal é político\"**. Questões privadas, como a violência doméstica, são também questões públicas.",
        [rec("violencia_mulher", "correta"), rec("maria_penha", "dica"), rec("mem63", "analise", "Memorize Vestibular"), rec("hp63", "C", "Hplus Medicina")],
        [cl(SOC, SOCC, "Gênero e sexualidade", "Contestação feminista da violência doméstica como assunto privado"),
         cl(SOC, SOCC, "Movimentos sociais", "Movimento feminista e o lema \"o pessoal é político\"")],
        "**Objetivo:** identificar a ideia contestada pelos movimentos feministas (naturalização da violência na esfera privada).\n\n**O que facilita:** o ditado popular e a resposta \"mas se mete sim\".\n\n**O que dificulta:** C parece próxima, porque fala de público × privado; é preciso perceber que ela inverte o lado das feministas.\n\n**Dados do INEP:** habilidade H13; dificuldade mediana (cerca de 611 pontos).",
        "Peça que os alunos pesquisem a história da Lei Maria da Penha (2006) e do caso que a originou. Discuta o argumento da \"legítima defesa da honra\", usado por décadas em tribunais e declarado inconstitucional pelo STF em 2023.",
        "O Brasil registra números altos de feminicídios todos os anos, segundo o Fórum Brasileiro de Segurança Pública. O Ligue 180 é o canal nacional de denúncia de violência contra a mulher.",
        recp("violencia_mulher", "maria_penha"),
        ft(63)),
    "64": mc(
        "Texto de 1978 sobre o **xisto betuminoso**: rocha sedimentar com matéria orgânica que, **aquecida**, se decompõe em gás e óleo, deixando um **resíduo** na rocha. O óleo pode gerar gasolina, gás e enxofre. Embora o Brasil tenha uma das **maiores reservas** do mundo, a produção a partir do xisto é muito pequena.\n\nA pergunta: que fatores limitavam o uso desse recurso?",
        "Para tirar o óleo, é preciso **minerar a rocha e aquecê-la**, o que gasta muita energia e encarece o processo; e sobra muito **resíduo** sólido, além de emissões. Por isso, comparado ao petróleo comum, o xisto tem **custos elevados** e uma **extração poluidora**. Resposta **C**.",
        {"A": "O texto não fala de jazidas profundas; ao contrário, o xisto costuma ser lavrado perto da superfície. E o óleo gera derivados úteis, então a qualidade não é o problema.",
         "B": "A demanda por combustíveis era alta nos anos 1970 (crise do petróleo); não era reduzida.",
         "D": "O texto diz que o Brasil tem uma das **maiores reservas**; a quantidade não é escassa.",
         "E": "Transporte e armazenamento não são citados como problema."},
        "Elimine pelo texto: \"uma das maiores reservas\" derruba \"escassez\". Depois pense no processo descrito (aquecer rocha, sobrar resíduo): custo e impacto ambiental.",
        [rec("petrosix", "correta"), rec("six", "enunciado"), rec("mem64", "analise", "Memorize Vestibular"), rec("hp64", "B", "Hplus Medicina")],
        [cl(GEO, GEOC, "Fontes de energia e matriz energética", "Xisto betuminoso: custo elevado e impacto ambiental da extração"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Recursos minerais não convencionais")],
        "**Objetivo:** identificar os fatores que limitam a exploração de uma fonte de energia não convencional.\n\n**O que facilita:** o texto descreve o processo (aquecimento e resíduo).\n\n**O que dificulta:** a resposta exige conhecimento além do texto, que não cita custos nem poluição diretamente. D atrai quem lê rápido e não percebe a menção às grandes reservas.\n\n**Dados do INEP:** habilidade H26 (identificar em fontes diversas o processo de ocupação dos meios físicos e as relações da vida humana com a paisagem); dificuldade mediana (cerca de 624 pontos).",
        "Compare fontes de energia em uma tabela: petróleo convencional, xisto, pré-sal, etanol, solar e eólica (custo, impacto ambiental, disponibilidade no Brasil). Contextualize: o texto é de 1978, logo após as crises do petróleo.",
        "A Petrobras desenvolveu o processo Petrosix e operou por décadas uma usina de xisto em São Mateus do Sul (PR), depois vendida. Nos EUA, o \"gás de xisto\" (shale) cresceu com o fraturamento hidráulico, técnica criticada por impactos ambientais.",
        recp("petrosix", "six"),
        ft(64)),
    "65": mc(
        "Trecho do historiador Ciro Flamarion Cardoso sobre a **\"brecha\"** no sistema escravista. Ele avisa: não é uma brecha que ameaçasse ou enfraquecesse a escravidão, como uma rachadura numa muralha. É um **\"espaço\" dentro do sistema** que abria possibilidades novas de **atividades autônomas** para os escravizados.\n\nA pergunta: no Brasil colonial, essa \"brecha\" permitia ao escravizado o quê?",
        "A chamada **brecha camponesa** eram as **roças próprias** que alguns senhores permitiam aos escravizados cultivar em dias de folga. Eles podiam consumir o que plantavam e **vender o excedente** nos mercados locais. Com isso, alguns juntavam dinheiro, às vezes até para comprar a própria liberdade. Era um espaço para **obter ganhos econômicos**. Resposta **B**.",
        {"A": "Escravizados não tinham direitos civis no período colonial; a brecha não mudava isso.",
         "C": "O acesso à educação era praticamente negado aos escravizados.",
         "D": "A liberdade religiosa não era garantida, e o conceito de brecha trata de atividades econômicas.",
         "E": "Associações profissionais não fazem parte desse contexto."},
        "\"Brecha camponesa\" = **roça própria** do escravizado. Camponês planta e vende: pense em **atividade econômica autônoma**.",
        [rec("fapesp_quilombos", "correta"), rec("escravidao_br", "dica"), rec("mem65", "analise", "Memorize Vestibular"), rec("hp65", "A", "Hplus Medicina")],
        [cl(HIS, HISC, "Brasil Colônia", "Brecha camponesa: roças e ganhos econômicos de escravizados"),
         cl(HIS, PROD, "Diferentes formas de organização da produção", "Economia autônoma dentro do sistema escravista")],
        "**Objetivo:** compreender o conceito historiográfico de \"brecha camponesa\".\n\n**O que facilita:** o texto diz que se trata de \"atividades autônomas\".\n\n**O que dificulta:** o termo \"camponês\" não aparece no trecho; quem não conhece o conceito precisa inferir que as atividades autônomas eram econômicas. O texto também insiste no que a brecha **não** era, o que confunde.\n\n**Dados do INEP:** habilidade H11 (identificar registros de práticas de grupos sociais no tempo e no espaço); difícil (cerca de 661 pontos).",
        "Apresente o debate historiográfico: a brecha camponesa mostra uma escravidão mais \"branda\" ou uma estratégia de controle dos senhores (que reduziam custos e diminuíam fugas)? Use o trecho em que o autor nega que a brecha ameaçasse o sistema.",
        "Pesquisas recentes sobre quilombos e roças de escravizados mostram a importância da produção de alimentos por essas comunidades. Comunidades quilombolas atuais lutam pela titulação de suas terras.",
        recp("fapesp_quilombos", "escravidao_br"),
        ft(65)),
    "66": mc(
        "Trecho do geógrafo Jurandyr Ross comparando a urbanização brasileira com a dos países desenvolvidos. Lá, cidades e indústria cresceram junto com a transformação do campo, de modo **gradual**. Aqui, a entrada de **tecnologia e capital estrangeiro** deu novo ritmo à economia: o campo se **mecanizou** rapidamente, liberando trabalhadores, e as cidades cresceram de repente (população urbana de 45% em 1960 para 85% em 2010).\n\nA pergunta: essas transformações espaciais foram consequência do quê?",
        "A partir dos anos 1950, o governo brasileiro adotou uma **política desenvolvimentista**: atrair capital estrangeiro, instalar indústrias (como a automobilística), modernizar a agricultura e construir infraestrutura (Plano de Metas de JK; depois o \"milagre econômico\" na ditadura). Isso acelerou o êxodo rural e a urbanização. Resposta **E**.",
        {"A": "Foi o contrário: o Estado **interveio muito** na economia, planejando e investindo.",
         "B": "Os direitos trabalhistas não explicam a mecanização do campo nem a entrada de capital estrangeiro.",
         "C": "Cargas tributárias não são mencionadas como causa.",
         "D": "As privatizações vieram principalmente nos anos 1990, bem depois do início da urbanização acelerada."},
        "\"Capital estrangeiro\" + \"industrialização\" + \"modernização do campo\" nos anos 1950-1970 = **desenvolvimentismo**.",
        [rec("plano_metas", "correta"), rec("milagre", "dica"), rec("mem66", "analise", "Memorize Vestibular"), rec("hp66", "A", "Hplus Medicina")],
        [cl(GEO, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Urbanização acelerada e política desenvolvimentista"),
         cl(GEO, FORM, "Vida urbana", "Êxodo rural e mecanização do campo")],
        "**Objetivo:** relacionar a urbanização brasileira acelerada às políticas desenvolvimentistas.\n\n**O que facilita:** as pistas \"tecnologia e capital estrangeiro\".\n\n**O que dificulta:** a resposta exige conhecimento histórico além do texto; D e A atraem quem associa capital estrangeiro a liberalismo dos anos 1990.\n\n**Dados do INEP:** habilidade H15 (avaliar criticamente conflitos culturais, sociais, políticos, econômicos ou ambientais ao longo da história); fácil (cerca de 581 pontos).",
        "Mostre um gráfico da população urbana e rural do Brasil de 1940 a 2020 e marque no eixo do tempo o Plano de Metas, o \"milagre\" e a modernização agrícola. Peça que os alunos expliquem a curva.",
        "O Censo 2022 do IBGE mostrou que a grande maioria dos brasileiros vive em áreas urbanas. A urbanização rápida e pouco planejada ajuda a explicar problemas atuais, como moradia precária e ocupação de áreas de risco.",
        recp("plano_metas", "milagre"),
        ft(66)),
    "67": mc(
        "Trecho da *Ética a Nicômaco*, de Aristóteles. Uma pessoa de **discernimento** é capaz de **deliberar bem** sobre o que é bom para si, não num aspecto particular (como a saúde), mas sobre o que leva a **viver bem de modo geral**. O discernimento é uma qualidade que leva à verdade nas **ações** ligadas aos bens humanos.\n\nA pergunta: a pessoa capaz de bem decidir tem que tipo de qualidade?",
        "O \"discernimento\" de Aristóteles (em grego, *phronesis*, também traduzido como **prudência** ou sabedoria prática) é uma virtude da **razão** aplicada à **ação**: saber escolher o que fazer para viver bem. É uma qualidade **racional, voltada para orientar as escolhas**. Resposta **B**.",
        {"A": "É uma qualidade **prática**, ligada às ações, e não teórica, voltada à pesquisa científica.",
         "C": "Não se trata de executar projetos (isso seria técnica), mas de deliberar sobre como viver bem.",
         "D": "O texto não fala de delimitar opiniões filosóficas.",
         "E": "Criação de arte não tem relação com o trecho."},
        "Em Aristóteles, guarde três termos: **deliberar** (pensar antes de agir), **phronesis** (prudência) e **eudaimonia** (viver bem, felicidade).",
        [rec("nicomaco", "correta"), rec("etica_virtudes", "dica"), rec("mem67", "analise", "Memorize Vestibular"), rec("hp67", "A", "Hplus Medicina")],
        [cl(FIL, FILC, "Filosofia antiga", "Aristóteles: phronesis (prudência) e deliberação"),
         cl(FIL, FILC, "Ética e moral", "Razão prática e escolha do bem viver")],
        "**Objetivo:** reconhecer a prudência aristotélica como virtude racional e prática.\n\n**O que facilita:** as palavras \"deliberar\" e \"ações\" no texto.\n\n**O que dificulta:** quase nada; A pode atrair quem associa razão a teoria.\n\n**Dados do INEP:** habilidade H23; facílima (cerca de 510 pontos).",
        "Proponha dilemas do cotidiano (estudar ou sair; contar ou não uma verdade dolorosa) e peça que os alunos deliberem em grupo, explicando as razões. Mostre que, para Aristóteles, não há regra pronta: é preciso prudência e prática.",
        "A ética das virtudes de Aristóteles voltou a ser muito discutida na filosofia contemporânea, inclusive em áreas como ética médica e formação de professores.",
        recp("nicomaco", "etica_virtudes"),
        ft(67)),
    "68": mc(
        "Texto sobre as mulheres de elite na corte de D. Pedro II. No começo do século XIX, sair para **comprar** era malvisto e vigiado pela sociedade patriarcal. No fim do século, **comprar passou a ser uma das atividades mais importantes** dessas mulheres, sobretudo no Rio de Janeiro. O título do artigo citado fala em **moda, consumo e gênero**.\n\nA pergunta: que processo histórico impactou o papel social dessas mulheres?",
        "O consumo que mudou a vida dessas mulheres era sobretudo de **moda**: tecidos, roupas, acessórios. Ao longo do século XIX, a **indústria têxtil** (principalmente a europeia, a da Revolução Industrial) cresceu muito e passou a produzir tecidos e roupas em grande quantidade e variedade. Esses produtos chegavam às lojas da corte (como as da Rua do Ouvidor, cheias de modas francesas), e a compra de moda virou parte importante do papel social da mulher de elite. Resposta **A**.",
        {"B": "O texto trata de mulheres **de elite**, que consumiam, e não de operárias.",
         "C": "As mulheres de elite tinham trabalho doméstico feito por pessoas escravizadas e criadas; o texto não fala de redução dessas tarefas.",
         "D": "É o distrator mais forte. A modernização urbana (ruas, lojas, iluminação) ajudou o comércio, mas o texto liga a mudança ao **consumo de moda**, e o gabarito oficial aponta a expansão da indústria têxtil como o processo principal.",
         "E": "O protecionismo **reduz** importações; o consumo da elite dependia de produtos importados."},
        "Leia o **título da fonte**: \"Moda, consumo e gênero\" indica que o consumo em questão é de **roupas e tecidos**, produtos da indústria têxtil.",
        [rec("moda_imperial", "correta"), rec("ouvidor", "D"), rec("hist_textil", "dica"), rec("mem68", "analise", "Memorize Vestibular"), rec("hp68", "D", "Hplus Medicina")],
        [cl(HIS, HISC, "Brasil Império", "Moda, consumo e papel social das mulheres de elite na corte"),
         cl(HIS, PROD, "Revolução Industrial", "Expansão da indústria têxtil e novos padrões de consumo"),
         cl(SOC, SOCC, "Gênero e sexualidade", "Papel social feminino no século XIX")],
        "**Objetivo:** relacionar uma mudança no papel social feminino a um processo econômico do século XIX.\n\n**O que facilita:** o título do artigo (\"Moda, consumo e gênero\").\n\n**O que dificulta:** muito. O texto não menciona a indústria têxtil; o estudante precisa ligar \"compras\" a \"moda\" e moda à indústria. D (modernização das cidades) é muito plausível, e muitos estudantes devem tê-la marcado.\n\n**Dados do INEP:** habilidade H15; faixa \"Impossível\" (cerca de 780 pontos), uma das mais difíceis da prova.\n\n**Observação:** não encontramos, nas buscas feitas, discussão publicada que contestasse o gabarito; a ficha segue o gabarito oficial (A).",
        "Mostre anúncios de lojas de moda em jornais do Rio no século XIX (disponíveis na Hemeroteca Digital da Biblioteca Nacional). Peça que os alunos identifiquem de onde vinham os produtos e para quem eram anunciados.",
        "O consumo de moda continua ligado a questões de gênero e de trabalho: a indústria da moda rápida (*fast fashion*) é criticada por condições precárias de trabalho, em grande parte de mulheres, nas confecções.",
        recp("moda_imperial", "ouvidor", "hist_textil"),
        ft(68)),
    "69": mc(
        "Trecho do filósofo Hans Jonas. Ele diz que, originalmente, a **ética** se fundava na **ontologia** (o estudo do ser). Na modernidade, as duas se separaram (o \"objetivo\" e o \"subjetivo\"). Para reuni-las, é preciso rever a ideia de **natureza**: só uma ética fundada **\"na amplitude do ser\"**, e não apenas na peculiaridade do ser humano, tem importância no universo. Sem apoio na divindade, a ética deve se basear num princípio encontrado **\"na natureza das coisas\"**, para não cair no relativismo.\n\nA pergunta: a fundamentação ontológica da ética proposta pelo autor se apoia em quê?",
        "Jonas quer uma ética que não dependa só do ser humano nem de Deus, mas da **natureza como um todo**: do \"ser\" em sua amplitude. A base da ética está na **compreensão da totalidade** do que existe (o universo, a natureza, a vida). Resposta **D**.",
        {"A": "O texto diz o contrário: trata-se de uma ética que **não mais se baseia na divindade**.",
         "B": "Interesses individuais seriam justamente o subjetivismo que o autor quer evitar.",
         "C": "O utilitarismo baseia a ética nas consequências para o bem-estar humano; Jonas quer ir além do humano.",
         "E": "O autor não propõe superar a razão; propõe rever a ideia de natureza para fundamentar a ética racionalmente."},
        "Palavras-chave do texto: \"amplitude do ser\", \"natureza das coisas\", \"não apenas... ser humano\". Elas apontam para o **todo**, não para a parte.",
        [rec("ambientalismo", "correta"), rec("mem69", "analise", "Memorize Vestibular"), rec("hp69", "E", "Hplus Medicina")],
        [cl(FIL, FILC, "Ética e moral", "Hans Jonas: ética fundada na totalidade do ser e na natureza"),
         cl(FIL, FILC, "Filosofia contemporânea", "Crítica ao subjetivismo e ao relativismo éticos")],
        "**Objetivo:** interpretar a proposta de fundamentação ontológica da ética em Hans Jonas.\n\n**O que facilita:** a expressão \"amplitude do ser\" e a negação explícita da base religiosa.\n\n**O que dificulta:** vocabulário filosófico pesado (ontologia, subjetivismo, relativismo) e um texto abstrato.\n\n**Dados do INEP:** habilidade H23; dificuldade mediana (cerca de 634 pontos).",
        "Apresente o \"princípio responsabilidade\" de Jonas (agir de modo que as consequências da ação sejam compatíveis com a permanência da vida humana na Terra) e discuta casos: crise climática, energia nuclear, edição genética.",
        "As ideias de Hans Jonas influenciaram o princípio da precaução, presente em acordos ambientais internacionais e em debates sobre novas tecnologias, como a inteligência artificial.",
        recp("ambientalismo"),
        ft(69)),
    "70": mc(
        "Trecho de artigo sobre a **uberização do trabalho**. As plataformas digitais funcionam como um local de trabalho: o trabalhador se **conecta ao aplicativo** (como quem bate o ponto) e passa a obedecer a uma **autoridade externa** que organiza a demanda, define **quais tarefas, onde, quando e por quanto**, e controla a execução.\n\nA pergunta: as mudanças no gerenciamento do trabalho foram impulsionadas pelo quê?",
        "Quem distribui as corridas, define o preço e avalia o trabalhador no aplicativo não é um chefe humano: são os **algoritmos** da plataforma. Essa \"autoridade externa\" automatizada é o que muda a gestão do trabalho. Resposta **E**.",
        {"A": "O texto não fala de sindicatos ou associações de empresários.",
         "B": "O governo não aparece como responsável pela mudança.",
         "C": "O texto descreve controle **de cima para baixo**, não um compartilhamento de decisões.",
         "D": "A uberização é associada à **instabilidade**: sem vínculo, sem salário fixo."},
        "Em textos sobre aplicativos de trabalho, quando aparece uma \"autoridade\" que decide tudo automaticamente, pense em **algoritmo**.",
        [rec("uberizacao", "correta"), rec("cap_plataforma", "dica"), rec("mem70", "analise", "Memorize Vestibular"), rec("hp70", "C", "Hplus Medicina")],
        [cl(SOC, SOCC, "Trabalho e sociedade", "Uberização: gestão algorítmica do trabalho em plataformas"),
         cl(SOC, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Economia de plataforma")],
        "**Objetivo:** identificar o papel dos algoritmos na gestão do trabalho por plataformas.\n\n**O que facilita:** o tema é familiar para quem conhece aplicativos de transporte e entrega.\n\n**O que dificulta:** o texto não cita a palavra \"algoritmo\"; é preciso inferir quem é a \"autoridade externa\".\n\n**Dados do INEP:** habilidade H17 (analisar fatores que explicam o impacto das novas tecnologias no processo de territorialização da produção); dificuldade mediana (cerca de 607 pontos).",
        "Peça que os alunos entrevistem (ou ouçam relatos de) um entregador ou motorista de aplicativo: como recebe as tarefas, quem define o valor, como é avaliado, o que acontece se recusar corridas. Discuta o conceito de \"chefe algorítmico\".",
        "A regulamentação do trabalho por aplicativos está em debate no Brasil, com projetos de lei e decisões judiciais sobre vínculo empregatício e direitos mínimos de motoristas e entregadores.",
        recp("uberizacao", "cap_plataforma"),
        ft(70)),
}

salvar(PROVA, F)

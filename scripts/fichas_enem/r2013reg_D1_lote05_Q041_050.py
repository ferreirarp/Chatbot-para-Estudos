#!/usr/bin/env python3
"""ENEM 2013, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 41 a 50
(41-45 de Ciências Humanas; 46-50 de Ciências da Natureza)."""
from base import cl, mc, salvar
from r2013reg_D1_comum import BIO, FIL, FIS, GEO, HIS, PROVA, QUI, SOC, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/"
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 21/12/2026). Q41, Q42 e Q44-Q50: a letra do
# Descomplica apareceu no resultado e é a do gabarito oficial (o PDF do INEP também marca a alternativa). Q43: a
# página do Descomplica apareceu, mas sem a letra; fica sem_letra.
registrar("41", "os-produtos-e-seu-consumo-constituem-a-meta-declarada-do-empreendimento-tecnologico/", AS + "?p=28884",
          AG + "filosofia/moderna-2/15-enem-2013-os-produtos-e-seu-consumo-constituem-a-meta-declarada-do-empreendimento-tecnologico.php")
registrar("42", "no-esquema-o-problema-atmosferico-relacionado-ao-ciclo-da-agua-acentuou-se-apos-as-revolucoes/",
          AS + "?p=28892")
registrar("43", "empresa-vai-fornecer-230-turbinas-para-o-segundo-complexo-de-energia-a-base-de-ventos-no-sudeste/",
          AS + "?p=28904", sem_letra=True)
registrar("44", "a-escravidao-nao-ha-de-ser-suprimida-no-brasil-por-uma-guerra-servil-muito-menos-por-insurreicoes-o/",
          AS + "?p=28916",
          AG + "historia/segundo-reinado/22-enem-2013-a-escravidao-nao-ha-de-ser-suprimida-no-brasil-por-uma-guerra-servil-muito-menos-por.php")
registrar("45", "tenho-44-anos-e-presenciei-uma-transformacao-impressionante-na-condicao-de-homens-e-mulheres-gays-no/",
          AS + "?p=28921")
registrar("46", "musculos-artificiais-sao-dispositivos-feitos-com-plasticos-inteligentes-que-respondem-a-uma-corrente/",
          AS + "?p=28939",
          AG + "quimica/eletroquimica/08-enem-2013-musculos-artificiais-sao-dispositivos-feitos-com-plasticos-inteligentes-que-respondem-a-uma.php")
registrar("47", "o-brasileiro-consome-em-media-500-miligramas-de-calcio-por-dia-quando-a-quantidade-recomendada/",
          AS + "?p=28970")
registrar("48", "em-um-experimento-foram-utilizadas-duas-garrafas-pet-uma-pintada-de-branco-e-a-outra-de-preto/",
          AS + "?p=28972",
          AG + "fisica/temperatura-e-calor-1/23-enem-2013-em-um-experimento-foram-utilizadas-duas-garrafas-pet-uma-pintada-de-branco-e-a-outra-de-preto.php")
registrar("49", "glicose-marcada-com-nuclideos-de-carbono-11-e-utilizada-na-medicina/", AS + "?p=28974",
          AG + "quimica/radiotividade/05-enem-2013-glicose-marcada-com-nuclideos-de-carbono-11-e-utilizada-na-medicina-para-se-obter-imagens.php")
registrar("50", "milhares-de-pessoas-estavam-morrendo-de-variola-humana-no-final-do-seculo-xviii/", AS + "?p=28976",
          AG + "biologia/programas-de-saude-1/27-enem-2013-milhares-de-pessoas-estavam-morrendo-de-variola-humana-no-final-do-seculo-xviii-em-1796-o-medico.php")

AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
CFIL = "Filosofia: períodos e temas (complemento)"
CSOC = "Sociologia: conceitos e temas (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
CGEO = "Geografia: conceitos e população (complemento)"
QAMB = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
QENE = "Transformações Químicas e Energia"
QREP = "Representação das transformações químicas"
QCAR = "Compostos de Carbono"
TERM = "O calor e os fenômenos térmicos"
SAUDE = "Qualidade de vida das populações humanas"
ORIG = "Origem e evolução da vida"

F = {
    "41": mc(
        "Texto de Alberto Cupani: os produtos e seu consumo são a meta declarada da tecnologia. Essa meta surgiu no início da Modernidade, com a expectativa de que o homem poderia dominar a natureza. Anunciada por pensadores como Descartes e Bacon e impulsionada pelo Iluminismo, ela não nasceu de um \"prazer de poder\", mas da aspiração de *libertar* o homem e *enriquecer* sua vida.\n\nA pergunta: Descartes, Bacon e o projeto iluminista concebem a ciência como um saber que busca libertar o homem das intempéries da natureza. Nesse contexto, a investigação científica consiste em...",
        "Para os modernos, a razão é o instrumento que permite conhecer a natureza e, assim, dominá-la em benefício das pessoas. A ciência é vista como a forma mais rigorosa de usar a razão e, por isso, como modelo a ser seguido por outros saberes que querem avançar. O texto liga essa ciência à ideia de progresso: libertar e enriquecer a vida humana. A investigação científica consiste em **ser a expressão da razão e servir de modelo para outras áreas do saber que almejam o progresso**. Resposta **C**.",
        {"A": "O projeto moderno não promete uma verdade definitiva que encerre todas as discussões; a ciência avança por investigação contínua.",
         "B": "O texto fala em libertar o homem, não em a ciência tomar o lugar da filosofia como última palavra sobre tudo.",
         "D": "Conhecer as leis da natureza é parte do projeto, mas eliminar os discursos éticos e religiosos não está no texto.",
         "E": "O texto não fala em limitar debates acadêmicos; fala em libertar e enriquecer a vida humana."},
        "Para Descartes e Bacon, o que permite ao homem conhecer e dominar a natureza? E o que isso tem a ver com progresso?",
        recs("41"),
        [cl(FIL, CFIL, "Filosofia moderna", "Descartes, Bacon e o projeto da ciência moderna"),
         cl(FIL, CFIL, "Filosofia da ciência", "Ciência, razão e progresso")],
        prof("41",
             "identificar a ciência moderna como expressão da razão e modelo de saber voltado ao progresso.",
             "o texto e o comando insistem na ideia de libertar o homem, o que combina com progresso.",
             "as alternativas erradas exageram o papel da ciência (verdade definitiva, última palavra, eliminar a ética), e o aluno precisa perceber o exagero.",
             "A H20 pede selecionar argumentos favoráveis ou contrários às modificações impostas pelas novas tecnologias; aqui o passo decisivo é reconhecer o argumento moderno a favor da ciência e da técnica: a razão aplicada à natureza como caminho para o progresso humano."),
        "Peça que os alunos listem invenções que tornaram a vida humana mais livre da natureza (vacinas, energia elétrica, irrigação) e outras que trouxeram novos problemas. Discuta se a promessa de Descartes e Bacon se cumpriu.",
        "Debates sobre os benefícios e os riscos de novas tecnologias, como a inteligência artificial, retomam a pergunta sobre ciência e progresso.",
        recsp("41"),
        fontes("41")),
    "42": mc(
        "Esquema ilustrado: chaminés de fábricas e carros emitem dióxido de enxofre e óxidos de nitrogênio (\"óxido de azoto\"); na atmosfera, eles formam ácido sulfúrico e ácido nítrico com o vapor de água e as nuvens. O esquema mostra chuva ácida, neve ácida, neblina ácida, queda de partículas (\"precipitação seca\"), danos na vegetação, desaparecimento da vida aquática, lixiviação ácida e toxicidade pelo alumínio no solo.\n\nA pergunta: no esquema, o problema atmosférico ligado ao ciclo da água acentuou-se após as revoluções industriais. Uma consequência direta desse problema está na...",
        "O problema é a chuva ácida: gases da queima de combustíveis reagem com a água da atmosfera e formam ácidos que caem com a chuva, a neve e a neblina. O esquema mostra o efeito sobre as plantas (\"danos na vegetação\") e sobre o solo, que perde nutrientes e libera alumínio tóxico. Com folhas queimadas e solo empobrecido, a vegetação morre. Uma consequência direta é a **redução da flora**. Resposta **A**.",
        {"B": "A elevação das marés está ligada ao aquecimento global (derretimento de gelo e dilatação da água), não à chuva ácida.",
         "C": "A erosão das encostas é causada pelo escoamento da água e pelo desmatamento; o esquema não mostra isso.",
         "D": "A laterização é o endurecimento do solo em climas quentes e úmidos, um processo natural, não causado pela chuva ácida.",
         "E": "A chuva ácida pode desgastar rochas e monumentos aos poucos, mas o esquema destaca os danos à vegetação e à vida aquática."},
        "Que problema o esquema mostra? Procure no desenho o que acontece com as árvores.",
        recs("42"),
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Chuva ácida"),
         cl(QUI, QAMB, "Poluição atmosférica", "Óxidos de enxofre e nitrogênio e a formação da chuva ácida")],
        prof("42",
             "reconhecer a chuva ácida no esquema e relacioná-la à destruição da vegetação.",
             "o esquema traz os nomes \"chuva ácida\" e \"danos na vegetação\".",
             "o esquema tem muitas informações; o aluno precisa identificar o problema central antes de olhar as alternativas.",
             "A H29 pede reconhecer a função dos recursos naturais na produção do espaço geográfico, relacionando-os com as mudanças provocadas pelas ações humanas; aqui o passo decisivo é ligar a poluição industrial à alteração da água da chuva e à perda de vegetação."),
        "Faça com os alunos um teste com indicador de repolho roxo em água da torneira e em água com um pouco de vinagre, para mostrar o que é uma solução ácida. Depois, relacione com os gases das chaminés e dos escapamentos.",
        "A chuva ácida continua sendo um problema em regiões muito industrializadas e com grande queima de carvão.",
        recsp("42"),
        fontes("42")),
    "43": mc(
        "Notícia da *Folha de S.Paulo* (2012): uma empresa vai fornecer turbinas para o segundo complexo de energia a partir dos ventos no sudeste da Bahia. O Complexo Eólico Alto Sertão terá capacidade de 375 MW, suficiente para abastecer uma cidade de 3 milhões de habitantes.\n\nA pergunta: que consequência essa opção tecnológica traz para o sistema energético brasileiro?",
        "A energia eólica é produzida pela força do vento, que não se esgota: é uma fonte renovável. Um novo complexo eólico aumenta a parte da eletricidade brasileira que vem de fontes renováveis e torna o sistema menos dependente de uma só fonte. A consequência é a **expansão das fontes renováveis**. Resposta **C**.",
        {"A": "O complexo produz mais energia elétrica; ele não reduz o uso de eletricidade.",
         "B": "Bioenergia vem de biomassa (cana, madeira, resíduos); o vento não é biomassa.",
         "D": "Uma nova usina serve para atender à demanda, não para contê-la.",
         "E": "Energia geotérmica vem do calor do interior da Terra, não do vento."},
        "De onde vem a energia de um complexo eólico? Essa fonte acaba?",
        recs("43"),
        [cl(GEO, CGEO, "Fontes de energia e matriz energética", "Energia eólica no Brasil"),
         cl(GEO, AMB, "Origem e evolução do conceito de sustentabilidade", "Fontes renováveis de energia")],
        prof("43",
             "reconhecer a energia eólica como fonte renovável e seu papel na matriz elétrica.",
             "a palavra \"ventos\" no texto leva direto à energia eólica.",
             "o aluno precisa distinguir os tipos de fonte (bioenergia, geotérmica, eólica).",
             "A H28 pede relacionar o uso das tecnologias com os impactos socioambientais; aqui o passo decisivo é ver o complexo eólico como tecnologia que amplia a geração de energia por uma fonte renovável."),
        "Monte com os alunos um quadro com as fontes de energia elétrica do Brasil (hídrica, eólica, solar, biomassa, térmica fóssil, nuclear), classificando cada uma como renovável ou não e citando um impacto de cada.",
        "A geração de energia eólica cresceu muito no Brasil, sobretudo no Nordeste, e também levanta debates sobre impactos para comunidades próximas aos parques.",
        recsp("43"),
        fontes("43")),
    "44": mc(
        "Texto de Joaquim Nabuco (*O abolicionismo*, 1883): a escravidão não deve ser suprimida no Brasil por uma guerra servil, nem por insurreições ou atentados locais, nem por uma guerra civil como nos Estados Unidos. Poderia desaparecer depois de uma revolução, como na França, desde que fosse obra só da população livre. É no Parlamento, e não em fazendas, quilombos, ruas ou praças, que se há de ganhar ou perder a causa da liberdade.\n\nA pergunta: no texto, Nabuco defende um projeto político sobre como deveria acontecer o fim da escravidão no Brasil, no qual...",
        "Nabuco rejeita todos os caminhos violentos: revolta dos escravizados, guerra civil, insurreições. Para ele, a abolição deveria vir de uma decisão do Parlamento, ou seja, por meio de leis votadas pelos representantes. É uma proposta de mudança dentro das instituições. Nabuco **optava pela via legalista de libertação**. Resposta **C**.",
        {"A": "O Haiti aboliu a escravidão por uma revolução dos próprios escravizados, exatamente o caminho que Nabuco rejeita.",
         "B": "Nabuco fala do Parlamento, que faz leis, e não de ações judiciais individuais por alforria.",
         "D": "O texto não fala de indenização aos senhores.",
         "E": "O texto não trata de libertação concedida por bondade dos senhores; fala de decisão política no Parlamento."},
        "Onde, segundo Nabuco, deve ser decidida a causa da liberdade? E onde não deve?",
        recs("44"),
        [cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Abolicionismo parlamentar de Joaquim Nabuco"),
         cl(HIS, CHIS, "Brasil Império", "Crise da escravidão e abolição")],
        prof("44",
             "identificar o caráter legalista e parlamentar do abolicionismo de Nabuco.",
             "a última frase do texto resume a proposta (\"É no Parlamento...\").",
             "A e B exigem saber o que foi a revolução do Haiti e a diferença entre lei e ação judicial.",
             "A H13 pede analisar a atuação dos movimentos sociais em processos de disputa pelo poder; aqui o passo decisivo é ver que, dentro do movimento abolicionista, Nabuco defendia a luta pela via parlamentar, rejeitando revoltas e guerra."),
        "Compare a proposta de Nabuco com a atuação de outros abolicionistas (Luiz Gama nos tribunais, caifazes que ajudavam fugas, quilombos). Discuta quais caminhos levaram à Lei Áurea.",
        "O debate sobre reparação histórica à população negra, como as políticas de cotas, retoma as consequências de uma abolição feita sem medidas de inclusão.",
        recsp("44"),
        fontes("44")),
    "45": mc(
        "Texto de Andrew Ross (revista *Época*, 2013): \"Tenho 44 anos e presenciei uma transformação impressionante na condição de homens e mulheres gays nos Estados Unidos.\" Quando ele nasceu, relações homossexuais eram ilegais em quase todos os estados, gays e lésbicas não podiam trabalhar no governo federal e não havia nenhum político abertamente gay.\n\nA pergunta: a dimensão política da transformação sugerida no texto teve como condição necessária o quê?",
        "O texto descreve gays e lésbicas sem direitos: suas relações eram crime, não podiam ser funcionários federais nem se candidatar abertamente. A mudança veio quando esses direitos passaram a ser reconhecidos: trabalhar, participar da política, ter a relação aceita pela lei. Isso significa incluir um grupo antes excluído entre os cidadãos plenos. A condição necessária foi a **ampliação da noção de cidadania**. Resposta **A**.",
        {"B": "Mudanças religiosas podem ter ocorrido, mas a transformação política descrita depende de direitos reconhecidos pelo Estado.",
         "C": "Ideologias conservadoras sustentavam as proibições; mantê-las impediria a mudança.",
         "D": "O texto não fala de cotas em listas de partidos.",
         "E": "A transformação não tem relação com a composição étnica da população."},
        "Que direitos os gays não tinham quando o autor nasceu? O que mudou depois?",
        recs("45"),
        [cl(SOC, ORG, "A luta pela conquista de direitos pelos cidadãos", "Direitos da população LGBT"),
         cl(SOC, CSOC, "Gênero e sexualidade", "Diversidade sexual e cidadania")],
        prof("45",
             "relacionar a conquista de direitos pela população gay à ampliação da cidadania.",
             "o texto lista direitos negados, o que leva à ideia de cidadania.",
             "B pode atrair, mas o comando pede a dimensão política da transformação.",
             "A H10 pede reconhecer a dinâmica dos movimentos sociais e a importância da participação coletiva na transformação da realidade; aqui o passo decisivo é ver a mudança descrita como resultado da luta coletiva que ampliou a cidadania para incluir gays e lésbicas."),
        "Peça que os alunos montem uma linha do tempo de direitos conquistados pela população LGBT no Brasil (reconhecimento da união estável, casamento civil, criminalização da homofobia) e identifiquem quem tomou cada decisão (Judiciário, Legislativo).",
        "No Brasil, vários direitos da população LGBT foram reconhecidos por decisões do Supremo Tribunal Federal, e o tema continua em debate.",
        recsp("45"),
        fontes("45")),
    "46": mc(
        "Texto: músculos artificiais são dispositivos de plásticos inteligentes que se movem quando recebem corrente elétrica. Na figura, dois filmes escuros de polipirrol (um polímero condutor) ficam um de cada lado de um filme branco de eletrólito polimérico contendo um sal. Quando o polipirrol de uma face sofre oxidação, recebe ânions para compensar a carga positiva e se expande; na outra face, o polipirrol sofre redução, expulsa ânions e se contrai. Como o sistema é montado em sanduíche, ele se curva.\n\nA pergunta: por que a camada central de eletrólito polimérico é importante?",
        "Para um filme receber ânions e o outro expulsá-los, os íons precisam passar de um lado para o outro. Quem permite isso é a camada central: o eletrólito tem íons que se movem quando se aplica uma diferença de potencial (tensão elétrica). Sem esse caminho para os íons, o circuito ficaria aberto e as reações de oxidação e redução não aconteceriam. A camada central **permite a difusão dos íons promovida pela aplicação de diferença de potencial, fechando o circuito elétrico**. Resposta **B**.",
        {"A": "Não há radiação de partículas no dispositivo; o movimento vem de reações químicas com troca de íons.",
         "C": "A expansão e a contração vêm da entrada e saída de íons, não do calor.",
         "D": "No eletrólito, quem se move são os íons, não elétrons livres; os elétrons circulam pelo polipirrol e pelos fios.",
         "E": "O movimento vem da expansão e contração dos filmes pela troca de íons, não da polarização das moléculas."},
        "Um filme recebe ânions e o outro expulsa ânions. Por onde esses ânions passam?",
        recs("46"),
        [cl(QUI, QENE, "Reação de oxirredução", "Polímeros condutores e músculos artificiais"),
         cl(QUI, QCAR, "Noções básicas sobre polímeros", "Polímero condutor e eletrólito polimérico")],
        prof("46",
             "reconhecer o papel do eletrólito como condutor iônico que fecha o circuito.",
             "o texto descreve a entrada e saída de ânions, o que aponta para o movimento de íons.",
             "D é a pegadinha: o aluno precisa distinguir condução por elétrons (metais, polipirrol) de condução por íons (eletrólito).",
             "A H20 de Ciências da Natureza pede caracterizar causas ou efeitos dos movimentos de partículas; aqui o passo decisivo é identificar que a causa do movimento do músculo artificial é o deslocamento de íons através do eletrólito, promovido pela diferença de potencial."),
        "Compare o dispositivo com uma pilha comum: mostre onde ficam os eletrodos, o eletrólito e por onde passam elétrons e íons. Peça que os alunos indiquem qual filme de polipirrol faz o papel de cada eletrodo.",
        "Músculos artificiais feitos de polímeros são estudados para próteses e robôs mais leves e flexíveis.",
        recsp("46"),
        fontes("46")),
    "47": mc(
        "Texto da Anvisa: o brasileiro consome em média 500 miligramas de cálcio por dia, quando a quantidade recomendada é o dobro. A falta de cálcio pode levar à osteoporose, doença que torna os ossos frágeis.\n\nA pergunta: considerando a constante de Avogadro igual a 6 × 10²³ mol⁻¹ e a massa molar do cálcio igual a 40 g/mol, qual a quantidade mínima diária de átomos de cálcio que uma pessoa precisa ingerir?",
        "A quantidade recomendada é o dobro de 500 mg: 1.000 mg, ou seja, 1 g de cálcio.\n\nQuantos mols há em 1 g? n = massa ÷ massa molar = 1 ÷ 40 = 0,025 mol.\n\nCada mol tem 6 × 10²³ átomos: 0,025 × 6 × 10²³ = 0,15 × 10²³ = **1,5 × 10²² átomos**. Resposta **B**.",
        {"A": "7,5 × 10²¹ é a quantidade em 500 mg, o que o brasileiro consome hoje, e não o recomendado (o dobro).",
         "C": "7,5 × 10²³ não corresponde a nenhuma conversão correta: é cem vezes maior que o resultado certo para 500 mg, um erro na potência de 10.",
         "D": "1,5 × 10²⁵ sai de usar 1.000 mg como se fossem 1.000 g.",
         "E": "4,8 × 10²⁵ não corresponde a nenhuma conversão correta dos dados."},
        "Qual é a quantidade recomendada, em gramas? Quantos mols isso dá com massa molar 40 g/mol?",
        recs("47"),
        [cl(QUI, QREP, "Grandezas Químicas: massa, volume, mol, massa molar, constante de Avogadro", "Conversão de massa em número de átomos"),
         cl(BIO, SAUDE, "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Cálcio na alimentação e prevenção da osteoporose")],
        prof("47",
             "converter massa em número de átomos usando massa molar e constante de Avogadro.",
             "a conta é direta, com números redondos.",
             "o aluno precisa notar que o recomendado é o dobro de 500 mg e converter miligramas em gramas.",
             "A H24 de Ciências da Natureza pede utilizar códigos e nomenclatura da química para caracterizar materiais e substâncias; aqui o passo decisivo é usar mol, massa molar e constante de Avogadro para passar da massa de cálcio ao número de átomos."),
        "Peça que os alunos olhem o rótulo de um alimento rico em cálcio (leite, queijo) e calculem quantos átomos de cálcio há numa porção. Compare com a meta diária.",
        "A baixa ingestão de cálcio é apontada por pesquisas de nutrição como comum na população brasileira.",
        recsp("47"),
        fontes("47")),
    "48": mc(
        "Experimento: duas garrafas PET, uma pintada de branco e outra de preto, cada uma com um termômetro, ficam à mesma distância de uma lâmpada incandescente acesa por alguns minutos. Depois a lâmpada é desligada. As temperaturas são medidas enquanto a lâmpada está acesa e depois, até as garrafas voltarem ao equilíbrio com o ambiente.\n\nA pergunta: em comparação à garrafa branca, como foi a taxa de variação da temperatura da garrafa preta durante todo o experimento?",
        "Uma superfície preta absorve quase toda a radiação que recebe; a branca reflete a maior parte. Com a lâmpada acesa, a garrafa preta absorve mais energia e esquenta mais depressa. Depois que a lâmpada é desligada, vale outra propriedade: um bom absorvedor de radiação também é um bom emissor. A garrafa preta perde energia por radiação mais rápido e esfria mais depressa. A taxa da garrafa preta foi **maior no aquecimento e maior no resfriamento**. Resposta **E**.",
        {"A": "As duas cores não absorvem nem emitem radiação do mesmo jeito; as taxas não são iguais.",
         "B": "No resfriamento a preta também é mais rápida, porque emite mais radiação.",
         "C": "A preta absorve mais, então aquece mais depressa, e não mais devagar.",
         "D": "Errar o resfriamento é comum: quem absorve bem também emite bem, por isso a preta esfria mais rápido."},
        "A cor preta absorve muita ou pouca radiação? Será que quem absorve bem também emite bem?",
        recs("48"),
        [cl(FIS, TERM, "Transferência de calor e equilíbrio térmico", "Absorção e emissão de radiação térmica"),
         cl(FIS, TERM, "Aplicações e fenômenos térmicos de uso cotidiano", "Cor das superfícies e temperatura")],
        prof("48",
             "relacionar a cor da superfície à absorção e à emissão de radiação térmica.",
             "a ideia de que o preto esquenta mais é conhecida do dia a dia.",
             "o aluno precisa saber que um bom absorvedor também é um bom emissor; quem não sabe tende a marcar B ou D.",
             "A H22 de Ciências da Natureza pede compreender fenômenos da interação entre radiação e matéria; aqui o passo decisivo é aplicar a mesma propriedade da superfície preta (absorver e emitir bem a radiação) ao aquecimento e ao resfriamento."),
        "Repita o experimento em sala com duas latas pintadas e termômetros, anotando a temperatura a cada minuto. Peça que os alunos façam o gráfico das duas curvas.",
        "A escolha de cores claras para telhados e fachadas é estudada como forma de reduzir o calor dentro das casas e nas cidades.",
        recsp("48"),
        fontes("48")),
    "49": mc(
        "Texto: glicose marcada com carbono-11 é usada para obter imagens do cérebro por tomografia de emissão de pósitrons. O carbono-11 se desintegra emitindo um pósitron, com meia-vida de 20,4 min. O tempo de aquisição de uma imagem é de cinco meias-vidas.\n\nA pergunta: se o medicamento contém 1,00 g de carbono-11, qual a massa, em miligramas, do nuclídeo que resta após a aquisição da imagem?",
        "Meia-vida é o tempo em que a quantidade de um material radioativo cai pela metade. Começando com 1,00 g = 1.000 mg:\n\n- após 1 meia-vida: 500 mg;\n- após 2: 250 mg;\n- após 3: 125 mg;\n- após 4: 62,5 mg;\n- após 5: 31,25 mg.\n\nOu, de uma vez: 1.000 ÷ 2⁵ = 1.000 ÷ 32 = 31,25 mg, o valor mais próximo é **31,3 mg**. Resposta **D**.",
        {"A": "0,200 mg é muito menos do que resta: a cada meia-vida a massa só cai pela metade, e cinco metades seguidas levam a 31,25 mg.",
         "B": "0,969 é a massa, em gramas, que já se desintegrou (1 − 1/32 ≈ 0,969 g); a pergunta pede o que resta, em miligramas.",
         "C": "9,80 mg é menos do que resta após cinco meias-vidas; esse valor só seria atingido depois de quase sete meias-vidas.",
         "E": "200 mg sai de dividir 1.000 mg por 5, como se a massa caísse em partes iguais."},
        "O que acontece com a massa a cada meia-vida? Quantas vezes você precisa dividir por 2?",
        recs("49"),
        [cl(QUI, QENE, "Desintegração radioativa e radioisótopos", "Meia-vida do carbono-11 na tomografia PET"),
         cl(QUI, QAMB, "Química na agricultura e na saúde", "Radioisótopos em exames de imagem")],
        prof("49",
             "aplicar o conceito de meia-vida para calcular a massa restante de um radioisótopo.",
             "o número de meias-vidas é dado; não é preciso usar os 20,4 minutos.",
             "o dado de 20,4 min pode confundir; o aluno precisa perceber que a conta é só dividir por 2 cinco vezes.",
             "A H22 de Ciências da Natureza pede compreender fenômenos da interação entre radiação e matéria, inclusive suas implicações tecnológicas; aqui o passo decisivo é usar a meia-vida do carbono-11 para prever quanto do material radioativo resta ao fim do exame."),
        "Faça a simulação com moedas ou balas: a cada \"meia-vida\", retire metade. Peça que os alunos façam o gráfico da quantidade restante em função do número de meias-vidas.",
        "A tomografia por emissão de pósitrons (PET) é usada no diagnóstico de câncer e de doenças do cérebro.",
        recsp("49"),
        fontes("49")),
    "50": mc(
        "Texto (BBC): no fim do século XVIII, milhares de pessoas morriam de varíola. Em 1796, o médico Edward Jenner inoculou num menino de 8 anos o pus de feridas de vacas com varíola bovina, que causa doença branda em humanos. O menino teve uma infecção leve e se recuperou. Meses depois, Jenner inoculou no mesmo menino o pus da varíola humana, que matava muitas pessoas. O menino não adoeceu.\n\nA pergunta: considerando o resultado do experimento, qual a contribuição desse médico para a saúde humana?",
        "O contato com a varíola bovina, mais fraca, preparou o corpo do menino para se defender da varíola humana. Foi a primeira vacina: a própria palavra \"vacina\" vem de *vacca*, vaca em latim. O princípio descoberto por Jenner (expor o corpo a uma forma fraca ou inativa do agente para criar defesa) é a base das vacinas usadas até hoje contra muitas doenças. Sua contribuição foi **a prevenção de diversas doenças infectocontagiosas em todo o mundo**. Resposta **A**.",
        {"B": "O experimento não mostra o vírus se multiplicando; na época, nem se conheciam os vírus.",
         "C": "A vacina previne a doença; ela não trata quem já está doente.",
         "D": "O experimento usou uma criança sem as regras éticas de hoje; não estabeleceu a ética em pesquisa.",
         "E": "O próprio texto já parte da ideia de que a varíola bovina passa para humanos; a contribuição de Jenner foi usar isso para proteger contra a varíola humana."},
        "Por que o menino não adoeceu quando recebeu o pus da varíola humana? O que ele tinha recebido antes?",
        recs("50"),
        [cl(BIO, SAUDE, "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Vacinação e a varíola"),
         cl(BIO, ORIG, "A biologia como ciência: história, métodos, técnicas e experimentação", "O experimento de Jenner")],
        prof("50",
             "reconhecer o experimento de Jenner como origem da vacinação e de sua importância na prevenção de doenças.",
             "o resultado (o menino não adoeceu) aponta para prevenção.",
             "C confunde prevenção com tratamento, e E descreve um fato correto, mas que não é a contribuição de Jenner.",
             "A H15 de Ciências da Natureza pede interpretar modelos e experimentos para explicar fenômenos biológicos; aqui o passo decisivo é interpretar o experimento de Jenner como demonstração de que a exposição a um agente mais fraco protege contra a doença grave."),
        "Peça que os alunos confiram a própria carteira de vacinação e identifiquem contra quais doenças estão protegidos. Discuta a erradicação da varíola e a importância da cobertura vacinal.",
        "A queda da cobertura vacinal no Brasil preocupa autoridades de saúde, e campanhas buscam recuperar a vacinação de crianças.",
        recsp("50"),
        fontes("50")),
}

salvar(PROVA, F)

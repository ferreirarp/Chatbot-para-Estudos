#!/usr/bin/env python3
"""ENEM 2014, 3ª aplicação, 1º dia (caderno 3): fichas das questões 11 a 20 (Ciências Humanas)."""
from base import cl, mc, salvar
from r2014ter_D1_comum import FIL, GEO, HIS, PROVA, SOC, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
registrar("11", AS + "40141")
registrar("12", AS + "40163")
# 13: a página da Assaad (endereço por extenso; o ?p= da busca mostrava outro título) descarta A, B e C,
# mas o resumo não mostrou a letra marcada.
registrar("13", "https://plataformaassaad.com.br/questao-013-caderno-branco-enem-2014-3a-aplicacao-1-dia/", sem_letra=True)
registrar("14", AS + "40235")
registrar("15", AS + "40246")
registrar("16", AS + "40248")
# 17: no Agatha o título traz o número 13 (numeração própria do site); o texto é o mesmo da questão.
registrar("17", AS + "40290",
          AG + "sociologia/trabalho-1/13-enem-2014-3-aplicacao-em-pesquisa-realizada-revelou-se-que-o-brasil-e-o-pais-onde-os-empregadores-mais.php")
registrar("18", AS + "40302")
# 19: o resumo da página da Assaad visto na busca não mostrou a letra.
registrar("19", AS + "40322", sem_letra=True)
registrar("20", AS + "40330")

ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
CGEO = "Geografia: conceitos e população (complemento)"
CHIS = "História: períodos e historiografia (complemento)"
CFIL = "Filosofia: períodos e temas (complemento)"
CSOC = "Sociologia: conceitos e temas (complemento)"

F = {
    "11": mc(
        "Trecho de *A Política*, de Aristóteles: \"Bastar-se a si mesma é uma meta a que tende a produção da natureza [...]. É, portanto, evidente que **toda cidade está na natureza** e que o **homem é naturalmente feito para a sociedade política**.\" Quem vivesse sem pátria por natureza seria \"um ser sem lar, sem família e sem leis\".\n\nA pergunta: para Aristóteles, a cidade resulta de quê?",
        "Para Aristóteles, o ser humano é um **animal político**: por natureza, vive em comunidade. A família e a aldeia se juntam e formam a cidade (*pólis*), que é a forma mais completa de vida em comum, porque basta a si mesma. A cidade é uma **etapa natural do desenvolvimento humano**, cuja finalidade é a vida em sociedade. Resposta **D**.",
        {"A": "Para Aristóteles, a cidade não vem da razão corrigindo a natureza; ela é parte da própria natureza humana.",
         "B": "A ideia de convenção social para proteger a comunidade é típica dos contratualistas modernos, não de Aristóteles.",
         "C": "O texto não fala de força externa; o homem já é social por natureza.",
         "E": "\"Contrato político\" é ideia dos contratualistas modernos; e o texto não fala de castas."},
        "O texto diz que a cidade \"está na natureza\". Ela foi inventada por acordo ou surge naturalmente?",
        recs("11"),
        [cl(FIL, CFIL, "Filosofia antiga", "Aristóteles: o homem como animal político"),
         cl(FIL, CFIL, "Filosofia política", "Origem natural da cidade (*pólis*)")],
        prof("11",
             "identificar a concepção aristotélica da cidade como algo natural, e não fruto de convenção.",
             "o texto repete a palavra \"natureza\" e afirma que \"toda cidade está na natureza\".",
             "B e E atraem quem confunde Aristóteles com os contratualistas (Hobbes, Locke, Rousseau)."),
        "Monte com a turma um quadro comparando Aristóteles (cidade natural) e os contratualistas (sociedade por contrato).",
        "O debate sobre isolamento social e solidão, que cresceu depois da pandemia de covid-19, retoma a ideia de que o ser humano precisa da vida em comunidade.",
        recsp("11"),
        fontes("11")),
    "12": mc(
        "Tabela (DIEESE): **evolução do número de greves no Brasil** de 1985 a 1992. As greves passam de 664 (1985) para 2 193 (1989), o pico; os grevistas, de 6,2 milhões para 16,6 milhões; depois os números caem até 1992.\n\nA pergunta: a que se deveu a intensificação das greves na segunda metade da década de 1980?",
        "Com o fim da ditadura (1985), os sindicatos ganharam liberdade e força para se organizar (a CUT foi fundada em 1983). Ao mesmo tempo, a **inflação** era muito alta e os salários perdiam valor (**arrocho salarial**), e os planos econômicos fracassavam. A combinação da **conjuntura econômica e política** com a **maior capacidade de organização** dos trabalhadores explica o pico de greves. Resposta **E**.",
        {"A": "As políticas neoliberais e as privatizações ganharam força nos anos 1990, depois do pico de greves.",
         "B": "O Plano Collor é de 1990, quando as greves já começavam a diminuir.",
         "C": "Não houve crise do sindicalismo no Brasil nesse período; ao contrário, os sindicatos se fortaleceram.",
         "D": "Depois de 1985 a organização dos trabalhadores cresceu, o que contradiz a ideia de fragilidade."},
        "O que mudou na política em 1985? E como estava a inflação no fim dos anos 1980?",
        recs("12"),
        [cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Greves e sindicalismo na redemocratização"),
         cl(HIS, CHIS, "Redemocratização e Nova República", "Inflação e arrocho salarial nos anos 1980")],
        prof("12",
             "relacionar o pico de greves à redemocratização, à inflação e ao arrocho salarial.",
             "a tabela mostra claramente o crescimento até 1989.",
             "A e B atraem quem não situa o neoliberalismo e o Plano Collor nos anos 1990."),
        "Peça que a turma marque numa linha do tempo os planos econômicos (Cruzado, Bresser, Verão, Collor) e compare com a tabela de greves.",
        "O direito de greve está garantido no artigo 9º da Constituição de 1988, promulgada no auge desse ciclo de greves.",
        recsp("12"),
        fontes("12")),
    "13": mc(
        "Gráfico (IBGE, Censo 2010): **pirâmide etária do Brasil**, com a porcentagem de homens e mulheres em cada faixa de idade. As faixas de 0 a 4 anos (3,7% e 3,6%) e de 5 a 9 anos (4,0% e 3,9%) são **menores** que as de 10 a 14 e de 15 a 24 anos (cerca de 4,5%); as faixas adultas e idosas têm barras largas.\n\nA pergunta: o que o gráfico mostra sobre a dinâmica populacional do país?",
        "A base da pirâmide (crianças pequenas) está **mais estreita** que as faixas logo acima: nascem menos crianças, porque a taxa de fecundidade caiu. Ao mesmo tempo, as faixas adultas e idosas estão mais largas, porque as pessoas vivem mais. O gráfico mostra **decréscimo da população jovem** e **alargamento da parte intermediária e do topo**. Resposta **D**.",
        {"A": "A base não está se alargando; ela é mais estreita que as faixas de 10 a 24 anos.",
         "B": "Não houve *baby boom* nos anos 2000; a natalidade caiu, e a base encolheu.",
         "C": "Entre 0 e 14 anos, as porcentagens de meninos e meninas são quase iguais.",
         "E": "O topo da pirâmide está crescendo, não diminuindo."},
        "Compare a barra de 0 a 4 anos com a de 10 a 14 anos. Qual é maior? O que isso diz sobre os nascimentos?",
        recs("13"),
        [cl(GEO, CGEO, "População e demografia", "Pirâmide etária e transição demográfica no Brasil")],
        prof("13",
             "ler a pirâmide etária e identificar a redução da natalidade e o envelhecimento da população.",
             "os números estão impressos ao lado de cada barra.",
             "A atrai quem traz da memória a pirâmide antiga do Brasil, de base larga, sem ler o gráfico."),
        "Mostre as pirâmides do Brasil de 1980, 2010 e 2022 lado a lado e peça que a turma descreva as mudanças.",
        "O Censo 2022 do IBGE confirmou o envelhecimento da população brasileira, com aumento da idade mediana em relação a 2010.",
        recsp("13"),
        fontes("13")),
    "14": mc(
        "Texto (IBGE): em **2010**, a expectativa de vida do brasileiro era de **73,5 anos**, com grande diferença entre os sexos: as **mulheres** viviam, em média, **77,3 anos** e os **homens, 69,7 anos**.\n\nA pergunta: a que se associa essa diferença?",
        "A diferença de quase oito anos se deve em grande parte à **morte violenta de homens jovens**: homicídios e acidentes de trânsito atingem muito mais os homens, principalmente entre 15 e 29 anos. Essas mortes precoces puxam para baixo a média masculina. Resposta **A**.",
        {"B": "Não há base para afirmar que os homens trabalham mais que as mulheres; muitas mulheres têm dupla jornada.",
         "C": "O Brasil tem um sistema de saúde universal, o SUS, que atende os dois sexos.",
         "D": "O tempo de aposentadoria não explica a diferença na expectativa de vida.",
         "E": "A alternativa ignora a principal causa da diferença no Brasil, que é social: a violência contra homens jovens."},
        "Quem morre mais por homicídio e acidente de trânsito no Brasil? Em que idade?",
        recs("14"),
        [cl(SOC, CSOC, "Desigualdade e estratificação social", "Expectativa de vida por sexo e violência"),
         cl(SOC, ORG, "Vida urbana", "Violência e mortalidade de homens jovens")],
        prof("14",
             "associar a diferença na expectativa de vida entre os sexos à mortalidade violenta de homens jovens.",
             "o tema da violência entre jovens é bastante discutido na mídia.",
             "E atrai porque parece uma explicação biológica razoável, mas não é a principal causa no Brasil."),
        "Peça que a turma consulte o Atlas da Violência (Ipea) e compare as taxas de homicídio de homens e mulheres jovens.",
        "As Tábuas de Mortalidade do IBGE continuam mostrando que as mulheres vivem mais que os homens no Brasil.",
        recsp("14"),
        fontes("14")),
    "15": mc(
        "Texto atribuído a **Maria Quitéria**: \"Eu gostaria de entrar nua no rio, mas estou aqui entre homens, somos todos soldados.\" Ela conta que, depois do bombardeio de Cachoeira (Bahia) pelos portugueses, ela e outras mulheres, entre os \"Periquitos\", entraram no rio armadas, e que sua baioneta feriu um português \"que não quer reconhecer a Independência\".\n\nA pergunta: por que o texto mostra uma independência que vai além do Grito do Ipiranga e de D. Pedro I?",
        "Na Bahia, as tropas portuguesas resistiram à independência, e houve guerra até **2 de julho de 1823**. Lutaram ali soldados, voluntários, pessoas escravizadas e libertas, indígenas e mulheres, como **Maria Quitéria**, que se alistou disfarçada de homem. A independência contou com a **participação de diversos segmentos sociais**. Resposta **D**.",
        {"A": "Maria Quitéria e outros voluntários não eram de um exército profissional.",
         "B": "O texto descreve combates armados, não só acordos políticos.",
         "C": "A luta na Bahia era pela independência do Brasil, não por separatismo do Sul.",
         "E": "O texto não trata de excluir a herança portuguesa da ideia de pátria."},
        "Quem está lutando no texto? Era só a elite política do Rio de Janeiro?",
        recs("15"),
        [cl(HIS, CHIS, "Brasil Império", "Guerras de independência na Bahia"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Participação popular e de mulheres na independência")],
        prof("15",
             "reconhecer a participação de diversos grupos sociais nas lutas pela independência.",
             "o texto mostra uma mulher combatendo, o que contradiz a ideia de independência pacífica.",
             "B atrai quem conhece só a versão da independência negociada pelas elites."),
        "Peça que a turma pesquise o 2 de Julho, data da independência da Bahia, e os personagens que participaram, como Maria Quitéria e Maria Felipa.",
        "O bicentenário da independência da Bahia, em 2023, renovou o interesse pelas figuras populares dessa luta.",
        recsp("15"),
        fontes("15")),
    "16": mc(
        "Texto de Stephen Law (*Os arquivos filosóficos*): é importante não confundir **moralidade** (certo e errado) com **lei**. Muitas vezes elas coincidem (roubar e matar são errados e também ilegais), mas **não precisam coincidir**.\n\nA pergunta: quando há discordância entre moralidade e legalidade, o que existe na sociedade?",
        "Se algo é legal mas moralmente errado (ou ilegal mas moralmente certo), a lei está em desacordo com o que a sociedade considera justo. Isso significa que existem **leis injustas**. Exemplo histórico: a escravidão era legal no Brasil até 1888, mas é moralmente injusta. Resposta **D**.",
        {"A": "A questão não trata de religião; laicidade não é o resultado do desacordo entre lei e moral.",
         "B": "Leis fundadas em valores morais são o caso em que lei e moral coincidem.",
         "C": "Considerar imorais as ações ilegais é supor que lei e moral coincidem, o oposto do caso pedido.",
         "E": "A discordância produz leis injustas; não existem \"normas\" que oponham lei e justiça como regra."},
        "Pense num exemplo de algo que já foi permitido por lei e hoje é considerado errado. Como chamar essa lei?",
        recs("16"),
        [cl(FIL, CFIL, "Ética e moral", "Distinção entre moral e lei"),
         cl(FIL, CFIL, "Filosofia política", "Leis injustas")],
        prof("16",
             "deduzir que o desacordo entre moral e lei revela a existência de leis injustas.",
             "o texto dá exemplos claros da coincidência entre moral e lei.",
             "E usa as palavras \"lei\" e \"justiça\" e parece uma reformulação da alternativa correta."),
        "Peça que a turma liste leis que já existiram e hoje são vistas como injustas, e debata como elas foram mudadas.",
        "Debates sobre leis consideradas injustas costumam chegar ao STF, que pode declarar uma lei inconstitucional.",
        recsp("16"),
        fontes("16")),
    "17": mc(
        "Texto (IstoÉ Dinheiro): pesquisa com 2 819 executivos de treze países mostrou que o **Brasil é o país onde os empregadores mais usam sites e redes sociais para contratar**: 21% das empresas, à frente da Espanha (18%), Itália e Holanda (13%).\n\nA pergunta: nesse contexto, a forma de inserção no mundo do trabalho é resultado de quê?",
        "O uso de redes sociais na contratação só é possível por causa da **internet**. A forma de procurar e selecionar trabalhadores mudou com as **transformações tecnológicas**. A alternativa A liga o fato do texto à sua causa mais ampla. Resposta **A**.",
        {"B": "O texto não fala em redução de custos; essa é uma suposição.",
         "C": "O texto não fala em urgência para ocupar vagas.",
         "D": "O texto não trata de expansão de postos de trabalho.",
         "E": "O texto fala do uso pelas empresas, não de uma exigência de domínio pleno das ferramentas pelo candidato."},
        "O que precisou existir para que empresas contratassem pelas redes sociais?",
        recs("17"),
        [cl(SOC, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Internet e mercado de trabalho"),
         cl(SOC, CSOC, "Ciência, tecnologia e sociedade", "Redes sociais na seleção de trabalhadores")],
        prof("17",
             "relacionar o uso de redes sociais na contratação às transformações tecnológicas.",
             "a alternativa correta é a única que não acrescenta informação ausente do texto.",
             "B e E parecem plausíveis, mas trazem afirmações que o texto não sustenta."),
        "Peça que a turma analise um perfil profissional em rede social e discuta o que as empresas observam nele.",
        "Hoje as empresas também usam inteligência artificial para triar currículos, o que levanta debates sobre transparência e discriminação.",
        recsp("17"),
        fontes("17")),
    "18": mc(
        "Texto de Milton Santos (*Metamorfoses do espaço habitado*): para compreender a realidade global, é preciso entender a vida nas diferentes regiões e seu arranjo particular. Um mesmo elemento (um banco, um shopping center, uma loja de insumos agrícolas, uma autoestrada, um aeroporto) **terá impactos diferentes em áreas distintas**.\n\nA pergunta: que exemplo mostra as relações entre espaços diversos de que o autor trata?",
        "Milton Santos mostra que os espaços estão interligados e que um mesmo elemento muda conforme o lugar. A alternativa A dá um exemplo atual dessa relação: o **campo moderno** se articula cada vez mais com a **indústria** (insumos, máquinas, agroindústria), e o que se produz no campo não é necessariamente consumido ali, ligando o campo a outros espaços. Resposta **A**.",
        {"B": "O campo modernizado não está desarticulado das cidades; depende delas para insumos, crédito e mercado.",
         "C": "A cidade medieval era associada à liberdade em relação aos laços servis (\"o ar da cidade liberta\"), não à sua reprodução.",
         "D": "A modernização do campo resulta justamente de sua subordinação às técnicas vindas da cidade e da indústria.",
         "E": "O texto fala de articulação entre espaços, não de desarticulação dentro da cidade."},
        "Quatro alternativas falam em \"desarticulação\". O texto de Milton Santos fala em separação ou em relação entre os espaços?",
        recs("18"),
        [cl(GEO, CGEO, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Milton Santos: arranjos espaciais e relações entre lugares"),
         cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Articulação entre campo e indústria")],
        prof("18",
             "reconhecer a articulação entre campo e indústria como exemplo das relações entre espaços.",
             "B, D e E falam em desarticulação, o que contraria a ideia central do texto.",
             "as alternativas são longas e cheias de conceitos, o que exige leitura atenta."),
        "Peça que a turma trace o caminho de um alimento, do campo até o prato, listando os lugares e as indústrias envolvidos.",
        "O agronegócio brasileiro depende de cadeias que ligam o campo à indústria, aos portos e aos mercados externos.",
        recsp("18"),
        fontes("18")),
    "19": mc(
        "Carta de **Cristóvão Colombo** a Santangel (1493): \"À primeira [ilha] que encontrei, dei o nome de **San Salvador** [...]. Os índios chamam esta ilha de **Guanaani**. À segunda ilha dei o nome de Santa Maria de Concepción, à terceira, Fernandina [...], e assim a cada uma delas dei um novo nome.\"\n\nA pergunta: o que expressa o processo de nomear e renomear lugares na conquista da América?",
        "Colombo sabe que a ilha já tinha nome indígena (Guanaani), mas dá a ela um nome cristão e espanhol. **Renomear** era uma forma de **tomar posse** da terra e de **impor os signos culturais europeus** aos povos indígenas, ignorando os nomes e a cultura que já existiam. Resposta **C**.",
        {"A": "Os nomes dados homenageiam a fé cristã e os reis, não a natureza americana.",
         "B": "Trocar o nome indígena não ajuda na comunicação com os nativos; ignora a língua deles.",
         "D": "Embora alguns europeus tenham associado a América ao paraíso, o trecho mostra apropriação, não sacralização.",
         "E": "A ilha já tinha nome; o novo nome não era necessário para a orientação, mas para marcar a posse."},
        "Colombo sabia o nome indígena da ilha? Por que, mesmo assim, deu outro nome?",
        recs("19"),
        [cl(HIS, DIV, "A Conquista da América", "Colombo e a renomeação das terras como posse"),
         cl(HIS, CHIS, "Idade Moderna", "Expansão marítima e encontro com os povos indígenas")],
        prof("19",
             "interpretar a renomeação das terras americanas como forma de tomada de posse e imposição cultural.",
             "o próprio Colombo cita o nome indígena antes de substituí-lo.",
             "E atrai quem pensa na função prática dos nomes, esquecendo a dimensão simbólica do poder."),
        "Peça que a turma pesquise nomes de lugares brasileiros de origem indígena e outros que substituíram nomes indígenas.",
        "Vários países e cidades das Américas discutem retomar nomes indígenas de lugares, como o monte Denali, nos Estados Unidos.",
        recsp("19"),
        fontes("19")),
    "20": mc(
        "Texto de Nicholas Carr (*A geração superficial*): quando um carpinteiro apanha um martelo, o martelo se torna, para o cérebro, **parte da sua mão**; quando um soldado usa um binóculo, o cérebro se adapta a outro campo de visão. Nossa capacidade de **nos fundirmos com as ferramentas** nos distingue como espécie.\n\nA pergunta: se a tecnologia é uma extensão do ser humano, o que é o pensamento de um blogueiro que usa a internet como veículo de informação crítica?",
        "A internet funciona como uma extensão do blogueiro, assim como o martelo é para o carpinteiro. Por meio dela, seu pensamento crítico alcança outras pessoas e pode ser reconhecido e compartilhado na rede. O pensamento torna-se uma **ação intelectual com efeitos sociais**. Resposta **D**.",
        {"A": "O texto não fala de perda da noção de pertencimento; a fusão com a ferramenta amplia a ação.",
         "B": "A internet permite alcançar muitas pessoas, não um número limitado.",
         "C": "Um blog de informação crítica trata justamente da realidade social.",
         "E": "A difusão na rede não fica limitada a um público pontual e planejado."},
        "Se a internet é uma extensão do blogueiro, até onde chega o que ele escreve?",
        recs("20"),
        [cl(SOC, CSOC, "Ciência, tecnologia e sociedade", "Tecnologia como extensão do ser humano"),
         cl(SOC, CSOC, "Indústria cultural e meios de comunicação", "Blogs e circulação de informação crítica")],
        prof("20",
             "relacionar a ideia de tecnologia como extensão humana ao alcance social do pensamento difundido na internet.",
             "o texto dá exemplos concretos (martelo, binóculo) da fusão entre ser humano e ferramenta.",
             "A atrai quem lê a fusão com a tecnologia como alienação."),
        "Peça que a turma escolha uma postagem crítica que viralizou e discuta que efeitos sociais ela teve.",
        "O debate sobre desinformação e regulação das plataformas digitais mostra que o que circula na rede tem efeitos sociais concretos.",
        recsp("20"),
        fontes("20")),
}

salvar(PROVA, F)

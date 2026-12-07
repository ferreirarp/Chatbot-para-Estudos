#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 76 a 90 (Ciências Humanas).

Sem buscas neste lote (limite de buscas da sessão esgotado): cada questão foi resolvida duas vezes
por caminhos diferentes (regra 8) e só cita fontes vistas nesta sessão. A conta da Q78 foi refeita em Python.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D1_CD1"
GEO, HIS, FIL, SOC_D = "Geografia", "História", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
EST = "Características e transformações das estruturas produtivas"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
RHN = "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo"
POS = "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/1dia/enem2022_1dia.pdf"
SEM = ("\n\n**Pesquisa:** não foi possível consultar resoluções publicadas desta questão (limite de buscas da sessão); "
       "a resposta foi conferida duas vezes, pela leitura do texto e pela eliminação das demais alternativas, e bate com o gabarito oficial.")

novo("obj", "Resolução comentada do 1º dia do ENEM 2022 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    76: "na-construcao-empreendimento-descrito-destaca-se-presenca-de",
    82: "o-mapa-espacializa-um-recurso-natural-com-alto-potencial-para-ocorrencia-de",
    85: "o-rito-mencionado-nos-textos-demonstra-capacidade-da-igreja-em",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
novo("galeano_livros", "Livros de Eduardo Galeano (inclui As veias abertas da América Latina)", "https://pt.wikipedia.org/wiki/Categoria:Livros_de_Eduardo_Galeano", "wikipedia")
novo("ufrgs_palavra", "Palavra é chave que abre caminho (UFRGS, sobre saberes indígenas)", "https://www.ufrgs.br/sextante/palavra-e-chave-que-abre-caminho/", "artigo")


def fontes(n=None):
    return ((DESC.format(s=SLUG[n]),) if n in SLUG else ()) + (OBJ,)


def inep(h, nivel, nota):
    return f"**Dados do INEP:** habilidade H{h} de Ciências Humanas; dificuldade {nivel} (nota equivalente {nota})."


F = {
    "76": mc(
        "O texto descreve a construção do **Açude Itans**, em Caicó (RN): milhares de sertanejos, \"lavados em suor\", em longas filas, acompanhando centenas de burricos carregando terra, num \"labor organizado para a salvação da terra e do homem\". As famílias ficavam em pequenas casas de taipa e telha, \"**embrião de futura cidade**\".\n\nA pergunta: o que se destaca na construção do empreendimento?",
        "O destaque é o esforço de **milhares de trabalhadores** sertanejos e o fato de que, em torno da obra, nasce um povoado que vira \"embrião de futura cidade\". São **trabalhadores na formação de novos espaços**. Resposta **D**.",
        {"A": "O texto não fala de engenheiros nem de canais; o foco é o trabalho braçal dos sertanejos.",
         "B": "Coronéis e fazendas não aparecem.",
         "C": "Os operários estão **construindo** o açude (cavando e carregando terra), não distribuindo água.",
         "E": "Não há negociantes nem redes comerciais no texto."},
        "Procure no fim do texto a expressão que aponta para o futuro: \"embrião de futura cidade\". Ela mostra que a obra cria um espaço novo.",
        [rec("desc76", "correta", "Descomplica")],
        [cl(GEO, ORG, "Formação territorial brasileira", "Construção do Açude Itans e formação de povoados no sertão"),
         cl(GEO, DOM, RHN, "Obras contra a seca no semiárido")],
        "**Objetivo:** identificar o papel dos trabalhadores na produção de um novo espaço.\n\n**O que facilita:** a expressão \"embrião de futura cidade\".\n\n**O que dificulta:** C atrai porque açude lembra água; é preciso notar que a obra estava em construção.\n\n" + inep(29, "mediana", 650),
        "Mostre fotos de frentes de trabalho nas secas do Nordeste (como na construção de açudes nos anos 1930-1950) e discuta como cidades nasceram em torno de grandes obras.",
        "Grandes obras hídricas no semiárido, como a transposição do São Francisco, continuam atraindo trabalhadores e transformando o espaço regional.",
        recp("obj"),
        fontes(76)),
    "77": mc(
        "O texto diz que, para os impérios coloniais, as **doenças dos escravizados** eram um problema diário dos senhores. Por isso, publicaram-se obras sobre a **administração de escravos**, buscando uma \"moderna **gestão da mão de obra** escravista\", em sintonia com o Iluminismo. O saber médico era visto como \"instrumento fundamental ao **desenvolvimento colonial**\".\n\nA pergunta: a importância da medicina se justifica no âmbito de que objetivos?",
        "A medicina servia para manter os escravizados vivos e capazes de trabalhar, ou seja, para proteger a **mão de obra** e o **lucro** da colônia. Os objetivos eram **econômicos das elites**. Resposta **A**.",
        {"B": "Viajantes naturalistas não são mencionados.",
         "C": "As obras queriam **administrar melhor** a escravidão, não acabar com ela.",
         "D": "O texto fala do saber médico europeu, não de tradições dos povos nativos.",
         "E": "As metrópoles queriam desenvolver as colônias, não emancipá-las."},
        "Palavras como \"gestão da mão de obra\" e \"desenvolvimento colonial\" apontam para interesse **econômico**.",
        [],
        [cl(HIS, HISC, "Brasil Colônia", "Medicina e gestão da mão de obra escravizada"),
         cl(HIS, EST, "Economia agro-exportadora brasileira", "Saúde dos escravizados e lucro colonial")],
        "**Objetivo:** reconhecer o interesse econômico por trás do saber médico colonial.\n\n**O que facilita:** o vocabulário de administração e desenvolvimento.\n\n**O que dificulta:** C pode atrair quem associa Iluminismo a abolicionismo.\n\n" + inep(27, "fácil", 548) + SEM,
        "Discuta com a turma como o mesmo conhecimento (a medicina) pode servir a objetivos diferentes. Compare com a saúde do trabalhador hoje: quem se preocupa com ela e por quê?",
        "Pesquisas sobre a história da saúde da população negra ajudam a explicar desigualdades atuais no acesso ao SUS, tema da Política Nacional de Saúde Integral da População Negra.",
        recp("obj"),
        fontes()),
    "78": mc(
        "O mapa mostra o possível trajeto do voo MH370, que desapareceu em 2014, de Kuala Lumpur até o sul do Oceano Índico. A distância entre o **local onde os destroços foram avistados** e **Perth** (Austrália) é de **2 500 km**. No mapa, essa distância mede **2 cm**.\n\nA pergunta: qual é a escala aproximada do mapa?",
        "*Escala* é a relação entre a medida no mapa e a medida real, **na mesma unidade**.\n\n1. Converta 2 500 km para centímetros: 1 km = 100 000 cm, então 2 500 km = 250 000 000 cm.\n2. Divida pela medida no mapa: 250 000 000 ÷ 2 = 125 000 000.\n\nCada 1 cm no mapa vale 125 000 000 cm na realidade: escala **1 : 125 000 000**. Resposta **E**.",
        {"A": "1 : 12 500 sai de multiplicar 2 500 por 10 em vez de 100 000 (2 500 × 10 ÷ 2 = 12 500). Conversão errada de km para cm.",
         "B": "1 : 125 000 sai de multiplicar 2 500 por 100 (2 500 × 100 ÷ 2 = 125 000): é como se 1 km tivesse 100 cm.",
         "C": "1 : 1 250 000 sai de converter km em **metros** (× 1 000) e não em centímetros (2 500 × 1 000 ÷ 2 = 1 250 000).",
         "D": "1 : 12 500 000 sai de usar 1 km = 10 000 cm, faltando um zero (2 500 × 10 000 ÷ 2 = 12 500 000)."},
        "Antes de dividir, ponha tudo em **centímetros**: 1 km = 1 000 m = 100 000 cm. Conte os zeros com calma.",
        [],
        [cl(GEO, "Representação espacial", "Projeções cartográficas", "Cálculo de escala numérica"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Leitura de mapas: distância real × distância no mapa")],
        "**Objetivo:** calcular a escala numérica de um mapa a partir de uma distância conhecida.\n\n**O que facilita:** os dados (2 500 km e 2 cm) são dados no enunciado e no mapa.\n\n**O que dificulta:** a conversão de km para cm; cada alternativa errada corresponde a um erro de conversão (um ou mais zeros a menos). As contas dos distratores foram conferidas em Python.\n\n" + inep(6, "difícil", 651) + SEM,
        "Dê aos alunos um mapa do bairro com escala e peça que calculem distâncias reais. Depois façam o inverso: com a distância real casa-escola, calculem quanto ela mediria num mapa 1 : 50 000.",
        "As buscas pelo voo MH370 foram retomadas em 2025 por uma empresa de exploração marinha; o desaparecimento do avião segue um dos maiores mistérios da aviação.",
        recp("obj"),
        fontes()),
    "79": mc(
        "O texto é narrado por um **tamborete de baiana** que está num museu. Ele diz que já foi árvore, guarda apreço pelas **mãos que o fizeram**, venderam e usaram (as mulheres que vendiam suas mercadorias). Afirma que a história dos móveis de museu vai além de estilos e da patrimonialização: está ligada \"aos **dons individuais** das pessoas e suas práticas sociais\", como \"o conhecimento de modelos clássicos ou **destreza nos desenhos**\".\n\nA pergunta: a que o objeto associa a sua história?",
        "O tamborete diz que sua história é a das pessoas que o fizeram e usaram: seus **dons**, sua **destreza** e suas **práticas sociais**. Ou seja, às **habilidades artísticas e culturais dos sujeitos**. Resposta **A**.",
        {"B": "Não há vocação religiosa ou pedagógica no texto.",
         "C": "Os expositores (o museu) não são o foco; o tamborete fala de quem o fez e usou.",
         "D": "O texto não trata de arquitetura nem de conservatórios.",
         "E": "O tamborete foi vendido, mas o texto destaca dons e práticas, não competências financeiras."},
        "Ache no texto as palavras que dizem **de quem** é a história: \"dons individuais\", \"destreza nos desenhos\", \"práticas sociais\".",
        [],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Objeto de museu e a memória de quem o fez e usou"),
         cl(SOC_D, DIV, "Cultura Material e imaterial", "Tamborete de baiana e saberes artesanais")],
        "**Objetivo:** relacionar um objeto de museu às pessoas e práticas que o produziram.\n\n**O que facilita:** as expressões sobre dons e destreza.\n\n**O que dificulta:** o recurso de um objeto que fala pode confundir.\n\n" + inep(5, "fácil", 566) + SEM,
        "Peça que cada aluno escolha um objeto de casa e escreva, na voz dele, quem o fez, quem o usou e que histórias guarda. Monte com isso um \"museu da turma\".",
        "O ofício das baianas de acarajé é patrimônio imaterial registrado pelo Iphan; objetos ligados a ele, como o tabuleiro e o tamborete, fazem parte dessa tradição.",
        recp("obj"),
        fontes()),
    "80": mc(
        "O historiador Jean-Pierre Vernant diz que o **nascimento da filosofia** está estreitamente ligado ao **advento da pólis**, a cidade-Estado grega: o pensamento racional nasce \"solidário das estruturas sociais e mentais próprias da cidade grega\". A escola de Mileto \"construiu uma Razão\", uma primeira forma de racionalidade, diferente da razão experimental da ciência atual.\n\nA pergunta: que categoria de pensadores fortaleceu esses vínculos entre pólis e filosofia?",
        "Na pólis democrática (como Atenas), as decisões eram tomadas em assembleias, pela **palavra** e pelo **debate**. Os **sofistas** ensinavam retórica, a arte de argumentar e convencer em público, preparando os cidadãos para a vida política. Assim, ligaram diretamente o pensamento racional à vida da cidade. Resposta **C**.",
        {"A": "Os epicuristas surgem no período helenístico, depois do auge da pólis, e buscavam a felicidade afastando-se da vida pública.",
         "B": "Os estoicos também são helenísticos e se voltavam para a serenidade individual diante dos infortúnios.",
         "D": "Os peripatéticos são os seguidores de Aristóteles, posteriores e não ligados especificamente ao nascimento da razão na pólis.",
         "E": "Os rapsodos recitavam os poemas míticos (como os de Homero); representam o mito, não a razão da pólis."},
        "Pense no que a pólis exigia do cidadão: **falar e argumentar** em público. Quem ensinava isso?",
        [],
        [cl(FIL, FILC, "Filosofia antiga", "Pólis, razão e os sofistas"),
         cl(HIS, HISC, "Grécia e Roma antigas", "Democracia ateniense e retórica")],
        "**Objetivo:** relacionar o surgimento da filosofia à vida política da pólis.\n\n**O que facilita:** a alternativa C cita a retórica, ligada às assembleias.\n\n**O que dificulta:** é preciso situar no tempo as escolas filosóficas (helenísticas × clássicas).\n\n" + inep(3, "mediana", 594) + SEM,
        "Monte uma linha do tempo da filosofia grega (pré-socráticos, sofistas e Sócrates, Platão, Aristóteles, escolas helenísticas) e localize a democracia ateniense nela. Faça um mini-debate em que alunos defendem posições opostas, como faziam os sofistas.",
        "O debate público nas redes sociais reacende a discussão sobre retórica e manipulação, crítica que Platão já fazia aos sofistas.",
        recp("obj"),
        fontes()),
    "81": mc(
        "O Decreto-Lei de 27/12/1937, logo após o golpe do **Estado Novo**, cria o **Departamento de Imprensa e Propaganda (DIP)**, ligado diretamente ao presidente. Entre suas funções: aproximar a imprensa \"dos fatos que se ligam aos **interesses nacionais**\" e autorizar a devolução de depósitos que os jornais faziam para importar papel, \"**uma vez demonstrada, a seu juízo**, a eficiência e a utilidade pública\" dos jornais.\n\nA pergunta: o que as finalidades do órgão permitiram ao governo promover?",
        "O DIP decidia, \"a seu juízo\", quais jornais eram úteis e podiam receber de volta o dinheiro do papel, que era essencial para imprimir. Na prática, quem desagradasse o governo ficava sem papel. Junto com a censura, isso permitiu o **cerceamento da liberdade de expressão**. Resposta **D**.",
        {"A": "É o oposto: o órgão buscava alinhar a imprensa aos \"interesses nacionais\" definidos pelo governo.",
         "B": "O decreto trata da imprensa, não de transformar cultura popular em mercadoria.",
         "C": "O Estado Novo controlou sindicatos, mas por outras leis; o DIP cuidava da imprensa e da propaganda.",
         "E": "O DIP aumentou o controle do Estado sobre a imprensa; não privatizou nada."},
        "Repare na expressão \"a seu juízo\": quem decide é o governo. Poder de decidir quem recebe papel = poder de calar jornais.",
        [],
        [cl(HIS, HISC, "Era Vargas", "DIP e censura no Estado Novo"),
         cl(SOC_D, SOCC, "Indústria cultural e meios de comunicação", "Controle estatal da imprensa")],
        "**Objetivo:** reconhecer, num documento legal, um mecanismo de controle da imprensa.\n\n**O que facilita:** a criação do DIP é conteúdo clássico de Era Vargas.\n\n**O que dificulta:** o decreto usa linguagem burocrática, e o controle aparece de forma indireta (o papel); C atrai quem lembra do controle sindical no período.\n\n" + inep(12, "mediana", 610) + SEM,
        "Mostre cartazes e cinejornais do DIP e peça que a turma identifique a imagem de Vargas que eles constroem. Compare com o papel da imprensa livre numa democracia.",
        "A liberdade de imprensa no Brasil é protegida pela Constituição de 1988, que proíbe a censura; rankings internacionais de liberdade de imprensa acompanham ameaças a jornalistas no país.",
        recp("obj"),
        fontes()),
    "82": mc(
        "O mapa do IBGE mostra as **rochas ígneas da Amazônia Legal**: grandes manchas no norte do Pará, em Roraima, no sudeste do Pará (região de Carajás), no Amapá, em Rondônia e no Mato Grosso.\n\nA pergunta: esse recurso natural tem alto potencial para a ocorrência de quê?",
        "Rochas ígneas (ou magmáticas) se formam do resfriamento do magma e fazem parte dos antigos **escudos cristalinos**. É nesses terrenos que se concentram os **minerais metálicos** (ferro, manganês, ouro, cobre, bauxita). Não por acaso, a mancha no sudeste do Pará coincide com a Serra dos Carajás, uma das maiores províncias minerais do mundo. Resposta **B**.\n\n*Rochas ígneas* são as formadas pela solidificação do magma, como o granito e o basalto.",
        {"A": "O Brasil está no meio de uma placa tectônica, sobre terrenos antigos e estáveis; abalos sísmicos fortes e periódicos não ocorrem.",
         "C": "Petróleo, gás e carvão se formam em **bacias sedimentares**, não em rochas ígneas.",
         "D": "Aquíferos sedimentares, como o nome diz, ficam em rochas sedimentares porosas.",
         "E": "O mapa mostra rochas ígneas; estruturas metamórficas são outro tipo de rocha, formada pela transformação de rochas já existentes."},
        "Associe: rochas **ígneas** e escudos cristalinos → **minérios metálicos**; bacias **sedimentares** → **combustíveis fósseis** e aquíferos.",
        [rec("desc82", "correta", "Descomplica")],
        [cl(GEO, DOM, "Estrutura interna da terra", "Rochas ígneas, escudos cristalinos e minérios metálicos"),
         cl(GEO, DOM, RHN, "Mineração na Amazônia (Carajás)")],
        "**Objetivo:** relacionar o tipo de rocha ao recurso mineral associado.\n\n**O que facilita:** é conteúdo clássico de geologia escolar.\n\n**O que dificulta:** E atrai quem sabe que escudos cristalinos também têm rochas metamórficas; C e D exigem lembrar que fósseis e aquíferos estão em rochas sedimentares.\n\n" + inep(6, "difícil", 661),
        "Monte com a turma um quadro: tipo de rocha (ígnea, sedimentar, metamórfica), como se forma e que recursos guarda. Localize no mapa a Serra dos Carajás e as bacias sedimentares do Amazonas.",
        "A mineração na Amazônia segue no centro de debates: o garimpo ilegal de ouro em terras indígenas, como a Terra Yanomami, provocou crise sanitária e contaminação por mercúrio.",
        recp("obj"),
        fontes(82)),
    "83": mc(
        "A reportagem conta o caso de duas irmãs nascidas no **Líbano**, que não puderam ser registradas lá porque o país exige pai e mãe libaneses. Os pais, **sírios**, também não conseguiram registrá-las na Síria, que só registra filhos de pais oficialmente casados, o que não era o caso.\n\nA pergunta: em situações assim, em que condição as pessoas já se encontram ao nascer?",
        "Sem registro no Líbano nem na Síria, as meninas não são reconhecidas como cidadãs de **nenhum país**. Pessoa sem nacionalidade é **apátrida**. Resposta **B**.\n\n*Apátrida* é a pessoa que nenhum Estado reconhece como sua nacional.",
        {"A": "Exilado é quem foi obrigado a deixar o próprio país; as meninas nem chegaram a ter um país.",
         "C": "Foragido é quem foge da justiça.",
         "D": "Refugiado é quem fugiu do seu país por perseguição ou guerra; a condição descrita, desde o nascimento, é a falta de nacionalidade.",
         "E": "Clandestino é quem entra ou vive num país sem autorização; o problema aqui é não ter nacionalidade alguma."},
        "A pergunta diz \"ao nascerem\": a condição vem do **registro de nascimento**, não de uma viagem ou fuga.",
        [],
        [cl(GEO, ORG, POS, "Apatridia: pessoas sem nacionalidade"),
         cl(SOC_D, SOCC, "Poder, Estado e cidadania", "Nacionalidade e direito ao registro civil")],
        "**Objetivo:** reconhecer a condição de apatridia.\n\n**O que facilita:** o caso é claro: nenhum dos dois países registra as meninas.\n\n**O que dificulta:** D atrai porque o tema lembra refugiados sírios.\n\n" + inep(8, "fácil", 574) + SEM,
        "Conte a história de Maha Mamo, apátrida nascida no Líbano de pais sírios que recebeu a nacionalidade brasileira em 2018. Discuta por que o registro de nascimento é a porta de entrada para outros direitos (escola, saúde, documentos).",
        "A ONU estima milhões de apátridas no mundo e mantém a campanha #IBelong para acabar com a apatridia; a Lei de Migração brasileira (2017) criou um procedimento para reconhecer apátridas.",
        recp("obj"),
        fontes()),
    "84": mc(
        "**Texto I** (Merleau-Ponty): uma filosofia da percepção que queira **reaprender a ver o mundo** restituirá à pintura e às artes seu lugar verdadeiro.\n\n**Texto II** (Deleuze): os grandes autores de cinema são comparáveis a pensadores: \"Eles **pensam com imagens**, em vez de conceitos.\"\n\nA pergunta: como os textos sustentam um saber ancorado na sensibilidade?",
        "Os dois autores dizem que a arte **também conhece**: Merleau-Ponty fala em \"reaprender a ver o mundo\" pela pintura; Deleuze diz que cineastas **pensam** com imagens. Em ambos, ver e perceber são formas de conhecer. É considerar **o olhar como experiência de conhecimento**. Resposta **C**.",
        {"A": "Os textos não tratam do belo nem de algo transcendental (além da experiência); falam de percepção concreta.",
         "B": "\"Juízo de gosto\" é decidir se algo é belo (tema de Kant); os textos falam de conhecer o mundo, não de avaliar beleza.",
         "D": "Deleuze diz que cineastas pensam com imagens \"**em vez de** conceitos\": a imagem não é ajudante da razão, é outra forma de pensar.",
         "E": "A formulação é vaga e não corresponde a nenhum dos textos."},
        "Os verbos dos textos são \"ver\" e \"pensar\". Junte os dois: ver também é uma forma de conhecer.",
        [],
        [cl(FIL, FILC, "Estética", "Merleau-Ponty e Deleuze: arte como forma de pensamento"),
         cl(FIL, FILC, "Teoria do conhecimento", "Percepção e sensibilidade como conhecimento")],
        "**Objetivo:** reconhecer a tese comum de dois filósofos sobre arte e conhecimento.\n\n**O que facilita:** as expressões \"reaprender a ver\" e \"pensam com imagens\".\n\n**O que dificulta:** as alternativas usam vocabulário filosófico abstrato; D parece certa para quem não lê \"em vez de\".\n\n" + inep(3, "difícil", 679) + SEM,
        "Mostre uma cena de filme sem diálogo e peça que a turma diga o que ela \"pensa\" ou \"argumenta\". Discuta se uma imagem pode ensinar algo que um texto não ensina.",
        "Debates sobre imagens geradas por inteligência artificial reacenderam perguntas antigas da estética: o que é ver, o que é criar e o que uma imagem pode nos ensinar.",
        recp("obj"),
        fontes()),
    "85": mc(
        "**Texto I:** edital da Inquisição de Lima proíbe que alguém pare carroças ou ponha mesas no caminho da procissão do **auto de fé** do dia seguinte, que atravesse a procissão, e que, nesse dia ou nos dos açoites, atire maçãs, pedras ou laranjas nos réus.\n\n**Texto II:** o historiador Francisco Bethencourt explica que, como todo rito, o sentido do auto de fé vem da **sequência de atos**: lugares, posturas, gestos e palavras são **fixados previamente** em toda a sua complexidade.\n\nA pergunta: o que o rito demonstra sobre a capacidade da Igreja?",
        "O auto de fé tinha tudo determinado: onde cada um fica, o que pode fazer, por onde passa, como se comportar (até a plateia era proibida de atirar coisas). A Igreja mostrava sua capacidade de **produzir padrões de conduta**. Resposta **D**.\n\n*Auto de fé* era a cerimônia pública em que a Inquisição anunciava e executava as sentenças contra os acusados de heresia.",
        {"A": "O auto de fé era uma cerimônia de punição pública; organizá-lo não significa abrandá-lo.",
         "B": "O edital **proíbe** a plateia de atirar coisas nos réus; não incentiva a violência popular.",
         "C": "A Igreja não critica a disciplina; ela a **impõe**.",
         "E": "A Inquisição **punia** a heresia; não organizava cultos heréticos."},
        "Os dois textos falam de **regras**: o que pode e o que não pode, gestos fixados. A capacidade da Igreja é a de regular comportamentos.",
        [rec("desc85", "correta", "Descomplica")],
        [cl(HIS, HISC, "Idade Moderna", "Inquisição e o ritual do auto de fé"),
         cl(HIS, DIV, "A Conquista da América", "Inquisição de Lima e controle social na América espanhola")],
        "**Objetivo:** reconhecer a função disciplinadora de um ritual religioso.\n\n**O que facilita:** os dois textos falam de normas e de gestos fixados.\n\n**O que dificulta:** B pode atrair quem associa Inquisição só a violência.\n\n" + inep(4, "fácil", 534),
        "Compare o auto de fé com outros rituais públicos com regras rígidas (posse presidencial, formatura, julgamento). Discuta para que servem as regras de um ritual.",
        "Arquivos da Inquisição em Portugal, Espanha e América têm sido digitalizados e estudados para entender perseguições a judeus, cristãos-novos, mulheres acusadas de feitiçaria e outros grupos.",
        recp("obj"),
        fontes(85)),
    "86": mc(
        "Segundo Simplício, **Empédocles** propõe quatro elementos — **fogo, ar, água e terra** —, eternos, que mudam por **mistura e separação**. Os princípios que os movem são o **Amor** (que mistura) e o **Ódio** (que separa), alternadamente.\n\nA pergunta: por que esse texto mostra uma preocupação típica dos pré-socráticos com a *arché*?",
        "Os pré-socráticos buscavam a *arché*, o princípio de onde vem e de que é feito tudo o que existe. Empédocles explica a **origem e a organização do cosmos** por quatro elementos e duas forças. É uma **discussão cosmogônica** (sobre a formação do universo). Resposta **C**.\n\n*Cosmogonia* é a explicação de como o cosmos (o universo ordenado) se formou.",
        {"A": "A frase é genérica; não diz o que é típico dos pré-socráticos.",
         "B": "Os elementos (fogo, ar, água, terra) são do mundo **sensível**; Empédocles não vai além dele.",
         "D": "É a armadilha: Amor e Ódio aqui são **forças cósmicas** que unem e separam os elementos, não sentimentos humanos.",
         "E": "Os pré-socráticos buscavam explicações **racionais**, rompendo com o mito; a teoria dos quatro elementos não é narrativa mitológica."},
        "*Arché* = princípio de tudo. A pergunta, portanto, é sobre a **origem e a estrutura do universo**: cosmogonia.",
        [],
        [cl(FIL, FILC, "Filosofia antiga", "Empédocles: quatro elementos, Amor e Ódio"),
         cl(FIL, FILC, "Filosofia da ciência", "Pré-socráticos e a busca da arché")],
        "**Objetivo:** reconhecer a preocupação cosmológica dos pré-socráticos.\n\n**O que facilita:** os quatro elementos são conhecidos.\n\n**O que dificulta:** D é muito atraente por causa de \"Amor e Ódio\"; E confunde quem acha que a teoria parece mito.\n\n" + inep(1, "difícil", 688) + SEM,
        "Monte um quadro com os pré-socráticos e suas *archés* (Tales: água; Anaxímenes: ar; Heráclito: fogo; Empédocles: quatro elementos; Demócrito: átomos). Compare com a explicação atual da química sobre a matéria.",
        "A teoria dos quatro elementos influenciou a medicina e a alquimia por séculos; hoje sobrevive em expressões populares e nos signos do zodíaco, enquanto a ciência explica a matéria pela tabela periódica.",
        recp("obj"),
        fontes()),
    "87": mc(
        "Milton Santos define **macrocefalia urbana** como a concentração enorme das atividades econômicas em algumas metrópoles, o que provoca processos descompassados: **fluxos migratórios** convergindo para elas, falta de empregos, ocupação desordenada e estigmatização de grupos sociais, comprometendo a segurança pública.\n\nA pergunta: que fator geográfico estimulou esse processo de concentração?",
        "As metrópoles cresceram rápido porque receberam multidões vindas do **campo**, atraídas pelos empregos da indústria e expulsas pela mecanização e pela concentração de terras. Esse **êxodo rural** alimentou a macrocefalia. Resposta **B**.\n\n*Macrocefalia urbana* (\"cabeça grande\") é o crescimento exagerado de poucas grandes cidades em relação ao resto da rede urbana.",
        {"A": "A metrópole não tem área limitada; ela se espalha, inclusive de forma desordenada.",
         "C": "O risco habitacional (áreas de encosta, enchente) é **consequência** da ocupação desordenada, não causa da concentração.",
         "D": "Transporte deficiente é problema das metrópoles, não o motor da concentração.",
         "E": "A taxa de fecundidade vem caindo no Brasil; o crescimento das metrópoles veio sobretudo da migração."},
        "O próprio texto cita \"fluxos migratórios\". Pergunte: de onde vieram esses migrantes na urbanização brasileira? Do campo.",
        [],
        [cl(GEO, EST, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Macrocefalia urbana e êxodo rural"),
         cl(GEO, ORG, "Vida urbana", "Ocupação desordenada e problemas das metrópoles")],
        "**Objetivo:** relacionar a concentração urbana a um fator migratório.\n\n**O que facilita:** o texto fala em \"fluxos migratórios\".\n\n**O que dificulta:** C e D são problemas reais das metrópoles, mas são consequências, não causas.\n\n" + inep(19, "fácil", 584) + SEM,
        "Peça que os alunos entrevistem pais e avós sobre de onde vieram e por que migraram. Monte com as respostas um mapa de migrações da turma.",
        "O Censo 2022 mostrou crescimento mais lento das grandes metrópoles e expansão de cidades médias, sinal de mudança no padrão de urbanização brasileiro.",
        recp("obj"),
        fontes()),
    "88": mc(
        "Numa carta, o filósofo estoico **Sêneca** comenta que seu amigo Basso, velho e doente, \"tem o **ânimo alegre**\". E explica: isso \"resulta da filosofia: **estar alegre diante da morte**, forte e contente qualquer que seja o estado do corpo, sem desfalecer, ainda que desfaleça\".\n\nA pergunta: que bem fundamental da filosofia a carta apresenta?",
        "Para os estoicos, a filosofia ensina a não ser dominado pelo medo, pela dor ou pelo desespero, nem diante da morte. Basso mantém a calma e a alegria porque **domina as paixões**. A filosofia promove a **moderação das paixões**. Resposta **E**.\n\n*Paixões*, para os estoicos, são emoções fortes e descontroladas (medo, raiva, tristeza excessiva) que perturbam a razão.",
        {"A": "Debates (disputas dialógicas) não aparecem na carta.",
         "B": "Rejeitar convenções sociais é marca dos cínicos, não do trecho.",
         "C": "A serenidade vem da **filosofia**, não de inspiração religiosa.",
         "D": "É a armadilha: Basso não exalta o sofrimento; ele o enfrenta com calma. O estoico não busca a dor, busca não ser perturbado por ela."},
        "Quando o texto mostra alguém **calmo diante da dor ou da morte** por causa da filosofia, pense no estoicismo e no controle das paixões.",
        [],
        [cl(FIL, FILC, "Filosofia antiga", "Estoicismo: Sêneca e a serenidade diante da morte"),
         cl(FIL, FILC, "Ética e moral", "Domínio das paixões como bem filosófico")],
        "**Objetivo:** reconhecer a ética estoica num trecho de Sêneca.\n\n**O que facilita:** a ideia de \"alegre diante da morte\".\n\n**O que dificulta:** foi uma das questões mais difíceis da prova. \"Moderação\" pode parecer fraca diante de uma alegria tão forte, e D (exaltação do sofrimento) engana quem lê o trecho como elogio da dor.\n\n" + inep(2, "dificílima", 749) + SEM,
        "Leia outras frases de Sêneca e Marco Aurélio e peça que os alunos as apliquem a situações atuais (uma prova difícil, uma perda). Discuta a diferença entre controlar emoções e negá-las.",
        "O estoicismo virou moda em livros de autoajuda e redes sociais; professores de filosofia lembram que, para os antigos, ele era uma ética completa, ligada à razão e à vida em comunidade.",
        recp("obj"),
        fontes()),
    "89": mc(
        "No trecho de *As veias abertas da América Latina*, Eduardo Galeano descreve as sociedades encontradas pelos espanhóis: o império teocrático dos **Incas**, do Peru ao norte argentino; a confederação dos **Astecas**, eficiente no vale do México; os **Maias**, grandes **astrônomos**, que mediram tempo e espaço com precisão e descobriram o **zero** antes de qualquer povo; e os cirurgiões incas, que colocavam placas de ouro e prata em crânios.\n\nA pergunta: que legado essas sociedades deixaram?",
        "Astronomia, calendários, o número zero, cirurgias no crânio, organização política: são conhecimentos **criados por esses próprios povos**, antes da chegada dos europeus. O legado é uma diversidade de **heranças culturais constituídas em saberes próprios**. Resposta **C**.",
        {"A": "Essas sociedades são anteriores ao cristianismo na América; seus bens religiosos não têm matriz cristã.",
         "B": "O texto fala de conquistas culturais, não de armas tomadas em batalhas.",
         "D": "Os costumes de trabalho descritos são próprios, não moldados por estrangeiros.",
         "E": "Os cirurgiões incas são citados, mas chamar suas práticas de \"conhecimento científico\" (no sentido moderno) é anacrônico, e a medicina é só um dos exemplos."},
        "O texto destaca o que esses povos **descobriram por conta própria** (zero, astronomia, cirurgia). Procure a alternativa que valorize saberes próprios.",
        [rec("galeano_livros", "enunciado")],
        [cl(HIS, HISC, "América pré-colombiana", "Saberes de incas, astecas e maias"),
         cl(HIS, DIV, "A Conquista da América", "Legado cultural dos povos pré-colombianos")],
        "**Objetivo:** reconhecer o legado cultural de sociedades pré-colombianas.\n\n**O que facilita:** os exemplos de saberes são concretos.\n\n**O que dificulta:** E pega o exemplo da cirurgia e o transforma em \"ciência\", termo anacrônico.\n\n" + inep(5, "fácil", 532) + SEM,
        "Divida a turma em três grupos (incas, astecas, maias) e peça que cada um pesquise uma invenção ou saber desses povos (calendário maia, chinampas astecas, quipus incas). Apresentem como \"heranças\" ainda visíveis hoje.",
        "Sítios como Machu Picchu e Chichén Itzá estão entre os mais visitados do mundo; povos descendentes, como os quéchuas e os maias, mantêm línguas e tradições vivas.",
        recp("galeano_livros", "obj"),
        fontes()),
    "90": mc(
        "O texto apresenta as **paneleiras de Goiabeiras**, em Vitória (ES), mulheres que fazem as tradicionais **panelas de barro** da culinária capixaba. A tradição, **passada de mãe para filha**, tem origem indígena com influências africana e portuguesa, e teria cerca de 400 anos. As matérias-primas vêm da natureza: **argila** do Vale do Mulembá, **madeira** (hoje sobras da construção civil) e **tinta** tirada da casca do mangue-vermelho.\n\nA pergunta: práticas tradicionais como essa vinculam os recursos naturais a quê?",
        "O barro, a madeira e o mangue não são só matéria-prima: estão ligados a um **jeito de viver** passado de geração em geração, com saberes, família e identidade. A prática une natureza e **manutenção dos modos de vida** da comunidade. Resposta **A**.",
        {"B": "O texto não fala de roça nem de plantio.",
         "C": "Não há modelo de gestão sendo atualizado; a força da prática está na tradição.",
         "D": "As panelas são vendidas, mas o destaque é a tradição, não a participação no consumo.",
         "E": "O texto cita etapas da produção, mas não fala de especialização; todas as etapas fazem parte do saber das paneleiras."},
        "\"Passada de mãe para filha\", \"400 anos\": o texto insiste na **continuidade**. A alternativa certa fala de manter algo ao longo do tempo.",
        [rec("ufrgs_palavra", "analise", "UFRGS")],
        [cl(SOC_D, DIV, "Cultura Material e imaterial", "Paneleiras de Goiabeiras: saber tradicional"),
         cl(GEO, DOM, RHN, "Recursos naturais e modos de vida tradicionais")],
        "**Objetivo:** relacionar uma prática tradicional ao uso de recursos naturais e à reprodução de modos de vida.\n\n**O que facilita:** a ênfase na transmissão entre gerações.\n\n**O que dificulta:** E pega as \"etapas\" citadas no texto; D, a venda das panelas.\n\n" + inep(3, "difícil", 654) + SEM,
        "Mostre vídeos das paneleiras trabalhando e discuta o que é patrimônio imaterial. Peça que a turma identifique um saber tradicional da própria cidade (renda, cerâmica, pesca artesanal) e os recursos naturais de que ele depende.",
        "O ofício das paneleiras de Goiabeiras foi o primeiro bem registrado como patrimônio imaterial do Brasil pelo Iphan, em 2002; a preservação do manguezal é essencial para que ele continue.",
        recp("obj"),
        fontes()),
}

salvar(PROVA, F)

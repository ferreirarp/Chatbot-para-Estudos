#!/usr/bin/env python3
"""ENEM 2020, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 46 a 55."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_regular_D1_CD1"
GEO, HIS, SOC, FIL = "Geografia", "História", "Sociologia", "Filosofia"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
GEOC = "Geografia: conceitos e população (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2020/primeiro-dia/{s}/"

SLUG = {
    46: "uma-acao-estatal-de-longo-prazo-capaz-de-reduzir-assimetria-na-balanca-comercial",
    47: "sobre-o-espaco-brasileiro-o-texto-apresenta-argumentos-que-refletem",
    48: "transformacao-descrita-texto-tem-sido-insuficiente-para-o-estabelecimento-de-uma-condicao",
    49: "os-movimentos-em-prol-da-reforma-agraria-que-atuam-com-base-no-conceito-de-direito-propriedade",
    50: "expansao-das-cidades-e-formacao-das-aglomeracoes-urbanas-no-brasil-foram-marcadas-pela-producao",
    51: "dinamica-produtiva-apresentada-na-imagem-tem-como-estrategia-central",
    52: "os-acontecimentos-historicos-citados-ajudaram-esse-individuo",
    53: "o-texto-descreve-uma-confusao-na-personagem-em-relacao",
    54: "de-acordo-com-o-texto-arte-mencionada-e-importante-para-os-povos-que-cultivam-por-colaborar",
    55: "o-texto-confere-visibilidade-uma-doutrina-filosofica-contemporanea-conhecida-como",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
# páginas da Plataforma Assaad que a busca associou a cada questão
ASS = {46: "https://plataformaassaad.com.br/?p=12054",
       47: "https://plataformaassaad.com.br/questao-47-caderno-azul-enem-2020/",
       48: "https://plataformaassaad.com.br/?p=12116", 49: "https://plataformaassaad.com.br/?p=12134",
       50: "https://plataformaassaad.com.br/?p=12138", 51: "https://plataformaassaad.com.br/?p=12164",
       52: "https://plataformaassaad.com.br/?p=12167", 54: "https://plataformaassaad.com.br/?p=12172",
       55: "https://plataformaassaad.com.br/?p=12174"}
for k, u in ASS.items():
    novo(f"ass{k}", f"Questão {k}: resolução comentada (Plataforma Assaad)", u, "comentario")
AG49 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/sociologia/movimentos-sociais/02-enem-2020-a-propriedade-compreende-em-seu-conteudo-e-alcance-alem-do-tradicional-direito-de-uso-gozo-e.php"
AG52 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/historia/moderna-1/03-enem-2020-dois-grandes-eventos-historicos-tornaram-possivel-um-caso-como-o-de-menocchio-a.php"
AG54 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/historia/pre-historia/01-enem-2020-a-arte-pre-historica-africana-foi-incontestavelmente-um-veiculo-de-mensagens-pedagogicas-e.php"
AG55 = "https://projetoagathaedu.com.br/questoes-enem/resolucao-filosofia/contemporanea/solipsismo.php"
novo("agatha49", "Questão 49: resolução comentada (Projeto Agatha Edu)", AG49, "comentario")
novo("agatha52", "Questão 52: resolução comentada (Projeto Agatha Edu)", AG52, "comentario")
novo("agatha54", "Questão 54: resolução comentada (Projeto Agatha Edu)", AG54, "comentario")
novo("agatha55", "Questões do ENEM sobre solipsismo, com resolução (Projeto Agatha Edu)", AG55, "comentario")
PERIF = "https://descomplica.com.br/blog/periferizacao-e-metropolizacao-entenda-rapido-2/"
novo("perif", "Periferização e metropolização: entenda rápido (Blog Descomplica)", PERIF, "artigo")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + ((ASS[k],) if k in ASS else ()) + tuple(extra)


F = {
    "46": mc(
        "O texto (prefácio de livro do Ipea) diz que o Brasil quer uma relação comercial **menos assimétrica** com a China. Entre 75% e 80% das exportações brasileiras para lá são **produtos básicos** (soja, minério de ferro, petróleo), enquanto cerca de 95% das importações são **produtos industrializados** chineses, de bens de consumo a máquinas de alto valor.\n\nA pergunta: que ação do Estado, de longo prazo, poderia reduzir essa assimetria?",
        "A assimetria está no **valor agregado**: o Brasil vende matéria-prima barata e compra produtos industrializados caros. Para mudar isso, o país precisa produzir bens com mais tecnologia, o que depende de inovação. A ação de longo prazo é o **fortalecimento da pesquisa científica**. Resposta **D**.",
        {"A": "Ampliar o extrativismo aumentaria a venda de produtos básicos, reforçando a assimetria.",
         "B": "Mais agricultura também significa mais produtos básicos na pauta de exportação.",
         "C": "A matriz energética não é a causa da diferença entre exportar matéria-prima e importar industrializados.",
         "E": "Monitorar a alfândega controla o fluxo, mas não muda o tipo de produto que o Brasil produz."},
        "Quando o problema é vender barato e comprar caro, pense em **valor agregado** (tecnologia, indústria, inovação).",
        [rec("desc46", "correta", "Descomplica"), rec("ass46", "C", "Plataforma Assaad")],
        [cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Comércio Brasil-China: commodities × industrializados"),
         cl(GEO, EST, "Diferentes formas de organização da produção", "Valor agregado, ciência e inovação como estratégia de desenvolvimento")],
        "**Objetivo:** propor uma ação estatal coerente com o problema econômico descrito.\n\n**O que facilita:** os números do texto mostram claramente a diferença entre básicos e industrializados.\n\n**O que dificulta:** é preciso fazer a ponte entre \"assimetria comercial\" e \"pesquisa científica\", que o texto não cita.\n\n**Dados do INEP:** habilidade H8 de Ciências Humanas; dificuldade mediana (nota equivalente 652).",
        "Mostre dados do comércio Brasil-China (por exemplo, no Comex Stat) e peça que os alunos classifiquem os principais produtos em básicos ou industrializados.",
        "A China segue como o maior parceiro comercial do Brasil, e a pauta continua concentrada em soja, minério e petróleo; o debate sobre neoindustrialização (programa Nova Indústria Brasil, 2024) retoma o tema.",
        recp("desc46", "ass46"),
        fontes(46)),
    "47": mc(
        "José Graziano da Silva aponta um paradoxo no Brasil rural: o **emprego agrícola diminui**, mas a **população que mora no campo voltou a crescer** (ou parou de cair). A dinâmica agrícola já não decide sozinha a demografia rural. Isso se explica pelo aumento do **emprego não agrícola** no campo e pelo crescimento de desempregados, inativos e **aposentados** que mantêm residência rural.\n\nA pergunta: os argumentos do texto refletem o quê?",
        "O campo deixou de ser só o lugar da agricultura: lá moram trabalhadores de atividades não agrícolas (turismo, serviços, indústria), aposentados e desempregados. É a **heterogeneidade do modo de vida agrário**. Resposta **A**.",
        {"B": "O texto fala do campo; não trata de redução da população nas cidades.",
         "C": "Não há menção a migração sazonal; o texto fala de quem **mantém residência** rural.",
         "D": "O texto mostra o contrário: muitos moram no campo sem tirar a renda da terra (aposentados, empregos não agrícolas).",
         "E": "O texto não trata de fronteira agrícola nem de regularização de terras."},
        "Quando um texto mostra que um lugar reúne **vários tipos de gente e de atividade**, a palavra-chave costuma ser heterogeneidade (diversidade).",
        [rec("desc47", "correta", "Descomplica"), rec("ass47", "C", "Plataforma Assaad")],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "Novo rural brasileiro: atividades não agrícolas e pluriatividade"),
         cl(GEO, GEOC, "População e demografia", "População rural que deixa de cair apesar da queda do emprego agrícola")],
        "**Objetivo:** interpretar transformações no espaço rural brasileiro.\n\n**O que facilita:** o texto lista os novos moradores do campo.\n\n**O que dificulta:** a alternativa certa usa o termo \"modo de vida agrário\", que pode parecer contradizer a queda do emprego agrícola.\n\n**Dados do INEP:** habilidade H17 de Ciências Humanas; dificuldade difícil (nota equivalente 707).",
        "Peça que os alunos listem atividades que existem hoje no campo da sua região além da agricultura (pousadas, chácaras de lazer, indústrias, comércio).",
        "O Censo 2022 do IBGE mostrou a continuidade da urbanização, mas também o crescimento de atividades não agrícolas e do turismo rural.",
        recp("desc47", "ass47"),
        fontes(47)),
    "48": mc(
        "O texto mostra uma **feminização do mundo do trabalho**: desde os anos 1970 a participação das mulheres cresceu muito mais que a dos homens. Mas essa presença se dá sobretudo em **empregos precários**, onde a exploração é maior (o livro trata das trabalhadoras de telemarketing).\n\nA pergunta: por que essa transformação não basta para criar igualdade de oportunidades?",
        "As mulheres entraram no mercado, mas ficaram nos postos de base, enquanto os cargos de chefia seguem masculinos (**status quo gerencial**). Ao mesmo tempo, a socialização familiar continua atribuindo às mulheres o cuidado da casa e dos filhos. É a **manutenção do status quo gerencial e dos padrões de socialização familiar**. Resposta **B**.",
        {"A": "O texto não fala em legislação ultrapassada nem em perda de direitos.",
         "C": "Se a herança patriarcal estivesse se desestruturando, haveria mais igualdade, não menos.",
         "D": "Disputas sindicais e partidárias não aparecem no texto.",
         "E": "A alternativa culpa a qualificação das mulheres; o texto aponta a estrutura do trabalho, não falta de preparo."},
        "*Status quo* = situação atual que se mantém. Se a desigualdade continua, procure o que **não mudou** (chefia e papéis em casa).",
        [rec("desc48", "correta", "Descomplica"), rec("ass48", "B", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Gênero e sexualidade", "Divisão sexual do trabalho e teto de vidro"),
         cl(SOC, SOCC, "Trabalho e sociedade", "Feminização de empregos precários (telemarketing)")],
        "**Objetivo:** explicar por que o aumento do trabalho feminino não gerou igualdade.\n\n**O que facilita:** o texto aponta a precariedade.\n\n**O que dificulta:** a linguagem das alternativas é abstrata (\"status quo gerencial\", \"padrões de socialização\").\n\n**Dados do INEP:** habilidade H16 de Ciências Humanas; dificuldade difícil (nota equivalente 707).",
        "Peça que a turma procure dados sobre mulheres em cargos de direção nas empresas e sobre horas dedicadas ao trabalho doméstico (IBGE) e relacione os dois.",
        "A Lei 14.611/2023 exige igualdade salarial entre homens e mulheres na mesma função, e o IBGE mostra que as mulheres ainda dedicam quase o dobro de horas aos cuidados e afazeres domésticos.",
        recp("desc48", "ass48"),
        fontes(48)),
    "49": mc(
        "O texto explica que a propriedade, além do direito de usar, aproveitar e dispor do bem, tem a obrigação de cumprir sua **função social**, que inclui o uso racional da terra e dos recursos ambientais. O proprietário se sujeita a obrigações com a coletividade, visando o bem-estar geral.\n\nA pergunta: os movimentos de reforma agrária que atuam com base nesse conceito propõem o quê?",
        "Se a propriedade precisa cumprir função social, a terra **improdutiva** não cumpre esse dever e pode ser desapropriada para reforma agrária (a Constituição de 1988 prevê isso). Os movimentos **defendem a desapropriação dos espaços improdutivos**. Resposta **C**.",
        {"A": "O conceito não nega a propriedade privada; ele a condiciona à função social.",
         "B": "O problema não é o latifúndio produtivo ser \"inviável\", e sim a terra que não produz.",
         "D": "Função social não proíbe produzir para exportar.",
         "E": "O texto não fala em proibir empresas agroindustriais."},
        "Ligue \"função social\" a **uso produtivo e racional**. O que não cumpre a função? A terra parada.",
        [rec("desc49", "correta", "Descomplica"), rec("agatha49", "A", "Projeto Agatha Edu"), rec("ass49", "D", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Movimentos sociais", "Reforma agrária e função social da propriedade"),
         cl(GEO, EST, "Produção e transformação dos espaços agrários", "Desapropriação de terras improdutivas")],
        "**Objetivo:** aplicar o conceito de função social da propriedade às propostas dos movimentos pela reforma agrária.\n\n**O que facilita:** a ligação entre função social e uso racional da terra.\n\n**O que dificulta:** A, D e E soam como bandeiras radicais que alguns alunos associam a esses movimentos.\n\n**Dados do INEP:** habilidade H13 de Ciências Humanas; dificuldade mediana (nota equivalente 652).",
        "Leia com a turma os artigos 184 a 186 da Constituição e peça que identifiquem quais critérios definem se uma terra cumpre a função social.",
        "A reforma agrária e as ocupações de terra seguem em debate no Congresso e no governo, com o INCRA anunciando metas anuais de assentamento.",
        recp("desc49", "agatha49", "ass49"),
        fontes(49, AG49)),
    "50": mc(
        "O texto diz que a expansão das cidades brasileiras foi marcada pela produção industrial e pela consolidação das **metrópoles**. Na segunda metade do século XX, elas se estenderam por **áreas de ocupação contínua**, formando densas regiões urbanizadas.\n\nA pergunta: qual foi o resultado desse processo?",
        "Quando a metrópole cresce e se espalha, ocupa as bordas da cidade e os municípios vizinhos, muitas vezes com bairros pobres e pouca infraestrutura. É o **crescimento das áreas periféricas** (periferização). Resposta **B**.",
        {"A": "A metropolização valoriza a escala regional (a região metropolitana), não a local.",
         "C": "A expansão urbana brasileira foi apoiada sobretudo no transporte rodoviário (ônibus e carros), não no ferroviário.",
         "D": "Planejamento é tema de gestão; o texto descreve a forma física do crescimento.",
         "E": "A conurbação, ao contrário, estimula consórcios entre municípios para problemas comuns (transporte, lixo)."},
        "\"Ocupação contínua\" + metrópole em expansão = a cidade **se espalha para as bordas**: periferia.",
        [rec("desc50", "correta", "Descomplica"), rec("ass50", "E", "Plataforma Assaad"), rec("perif", "analise", "Blog Descomplica")],
        [cl(GEO, ORG, "Vida urbana", "Metropolização e periferização no Brasil"),
         cl(GEO, EST, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Industrialização e expansão das metrópoles")],
        "**Objetivo:** reconhecer a consequência espacial da metropolização.\n\n**O que facilita:** o conceito de periferização é muito trabalhado no ensino médio.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n**Dados do INEP:** habilidade H19 de Ciências Humanas; dificuldade facílima (nota equivalente 474).",
        "Use um mapa da região metropolitana mais próxima e peça que os alunos localizem onde ficam os bairros mais novos e mais distantes do centro.",
        "O Censo 2022 mostrou o crescimento de cidades das bordas metropolitanas e a persistência de favelas e comunidades urbanas, nome adotado pelo IBGE em 2024.",
        recp("desc50", "ass50", "perif"),
        fontes(50, PERIF)),
    "51": mc(
        "A figura (de Manuel Correia de Andrade, 1963) é um **calendário circular** do agreste nordestino, com os doze meses em volta e anéis para feijão, milho e algodão. Mostra quando ocorrem o pastoreio, o plantio e limpa, o crescimento e as colheitas: o plantio começa por volta de março e abril, as colheitas de feijão e milho vêm a partir de maio e junho, o algodão é colhido no fim do ano e o gado pasta nos campos no começo do ano.\n\nA pergunta: qual é a estratégia central dessa dinâmica produtiva?",
        "O calendário organiza todas as atividades conforme as estações: planta-se quando chegam as chuvas, colhe-se na transição para a seca e o gado ocupa o campo depois da colheita. A estratégia é a **adequação pelo tempo da natureza**. Resposta **D**.",
        {"A": "A figura não separa as culturas por tipo de solo; separa por tempo (meses).",
         "B": "Não há indicação de exportação; trata-se de produção tradicional do agreste.",
         "C": "Nada na figura mostra tecnologia moderna; o calendário depende do clima.",
         "E": "A pecuária aparece só em alguns meses, alternando com a lavoura; não é intensificada."},
        "A figura é um **relógio do ano**. Se tudo está organizado por meses, a estratégia é seguir o ritmo da natureza.",
        [rec("desc51", "correta", "Descomplica"), rec("ass51", "analise", "Plataforma Assaad")],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "Calendário agrícola do agreste: lavoura e pastoreio"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Agricultura tradicional ajustada ao regime de chuvas")],
        "**Objetivo:** interpretar uma representação gráfica de atividades agrícolas ao longo do ano.\n\n**O que facilita:** os meses em volta do círculo.\n\n**O que dificulta:** a figura é densa e exige atenção às convenções (legenda).\n\n**Dados do INEP:** habilidade H6 de Ciências Humanas; dificuldade fácil (nota equivalente 563).",
        "Peça que a turma monte um calendário agrícola de uma cultura da região, marcando plantio e colheita conforme as chuvas.",
        "Secas prolongadas no semiárido e a irregularidade das chuvas ligadas às mudanças climáticas afetam diretamente esse calendário tradicional.",
        recp("desc51", "ass51"),
        fontes(51)),
    "52": mc(
        "Carlo Ginzburg, em *O queijo e os vermes*, explica que dois grandes eventos tornaram possível o caso de **Menocchio**, um moleiro italiano do século XVI perseguido pela Inquisição: a **invenção da imprensa**, que lhe permitiu confrontar os livros com a tradição oral e lhe deu palavras para organizar suas ideias; e a **Reforma**, que lhe deu audácia para dizer o que pensava ao padre, aos vizinhos e aos inquisidores.\n\nA pergunta: esses acontecimentos ajudaram Menocchio a repensar a visão católica ao possibilitar o quê?",
        "Com a imprensa, os livros (inclusive a Bíblia) passaram a circular; com a Reforma, ganhou força a ideia de que cada fiel pode ler e entender as escrituras por conta própria. Juntas, elas permitiram a **interpretação autônoma dos textos bíblicos**. Resposta **D**.",
        {"A": "Menocchio não frequentava bibliotecas reais; os livros chegavam a ele pela imprensa.",
         "B": "O barroco ritual é da Contrarreforma católica e não ajudaria ninguém a questionar a Igreja.",
         "C": "A educação secular popular não é um fenômeno do século XVI.",
         "E": "Menocchio foi julgado justamente como herege; os eventos não serviram para corrigir heresias."},
        "Imprensa = acesso aos livros. Reforma = liberdade para interpretá-los. Junte as duas coisas.",
        [rec("desc52", "correta", "Descomplica"), rec("agatha52", "A", "Projeto Agatha Edu"), rec("ass52", "analise", "Plataforma Assaad")],
        [cl(HIS, HISC, "Idade Moderna", "Imprensa, Reforma e o caso de Menocchio"),
         cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Livre interpretação da Bíblia e Inquisição")],
        "**Objetivo:** relacionar imprensa e Reforma à mudança na relação com os textos religiosos.\n\n**O que facilita:** o texto explica o papel de cada evento.\n\n**O que dificulta:** é preciso saber que a Reforma defendia a leitura individual da Bíblia (livre exame).\n\n**Dados do INEP:** habilidade H15 de Ciências Humanas; dificuldade fácil (nota equivalente 584).",
        "Apresente o livro de Ginzburg como exemplo de micro-história e discuta: o que a vida de um moleiro pode revelar sobre uma época?",
        "A circulação de ideias pela internet e as redes sociais costuma ser comparada à revolução da imprensa: mais acesso a textos e mais interpretações independentes.",
        recp("desc52", "agatha52", "ass52"),
        fontes(52, AG52)),
    "53": mc(
        "No trecho de *Alice no País das Maravilhas*, Alice cai pela toca e pensa: \"Devo estar chegando perto do **centro da Terra**... deve ter sido mais de seis mil quilômetros\" e pergunta \"qual seria a **latitude ou longitude** em que estou?\". O narrador comenta que Alice não tinha a menor ideia do que fossem latitude e longitude, mas achava que eram palavras imponentes.\n\nA pergunta: o texto descreve uma confusão da personagem em relação a quê?",
        "Latitude e longitude são **coordenadas geográficas**: localizam um ponto na superfície da Terra **em relação** a linhas de referência (Equador e meridiano de Greenwich). Alice usa as palavras sem saber o que significam, e ainda perto do centro da Terra. A confusão é sobre os **referenciais de posição relativa**. Resposta **D**.",
        {"A": "Projeções cartográficas são formas de desenhar a Terra num plano; Alice não fala de mapas.",
         "B": "Fusos horários dependem da longitude, mas Alice não fala de horas.",
         "C": "O norte magnético é referência da bússola; não aparece no texto.",
         "E": "Distorções de formas são problema das projeções; não aparecem no texto."},
        "Latitude e longitude respondem à pergunta \"**onde estou?**\". A confusão de Alice é sobre esse sistema de localização.",
        [rec("desc53", "correta", "Descomplica")],
        [cl(GEO, "Representação espacial", "Projeções cartográficas", "Coordenadas geográficas: latitude e longitude como referenciais"),
         cl(GEO, GEOC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Localização e orientação no espaço")],
        "**Objetivo:** reconhecer o conceito de coordenadas geográficas num texto literário.\n\n**O que facilita:** as palavras latitude e longitude estão explícitas.\n\n**O que dificulta:** as alternativas usam outros termos de cartografia que o aluno conhece de nome.\n\n**Dados do INEP:** habilidade H27 de Ciências Humanas; dificuldade fácil (nota equivalente 588).\n\n**Fontes:** só encontramos a resolução da Descomplica; o gabarito oficial confirma a letra D.",
        "Peça que os alunos achem a latitude e a longitude da escola num aplicativo de mapas e expliquem em relação a que linhas esses números são medidos.",
        "O GPS dos celulares usa latitude e longitude o tempo todo; vale mostrar as coordenadas na tela de um aplicativo de mapas.",
        recp("desc53"),
        fontes(53)),
    "54": mc(
        "Joseph Ki-Zerbo, na *História geral da África* (Unesco), diz que a **arte pré-histórica africana** foi um veículo de mensagens pedagógicas e sociais. O povo **San**, hoje o mais próximo das pinturas rupestres, afirma que seus antepassados lhes explicaram a visão de mundo a partir dessas galerias, um \"gigantesco livro de imagens\". Entre povos sem escrita, a educação se baseia sobretudo na imagem e no som.\n\nA pergunta: por que essa arte é importante para os povos que a cultivam?",
        "O texto compara as galerias a um livro usado pelos antepassados para ensinar a visão de mundo aos descendentes. A arte colabora para a **transmissão dos saberes acumulados**. Resposta **A**.",
        {"B": "Nada no texto fala de propriedade individual.",
         "C": "A arte serve para ensinar e manter tradições, não para romper hierarquias.",
         "D": "Os laços familiares já existiam; a arte transmite saberes entre gerações.",
         "E": "O texto não fala de rejeitar práticas de outros povos."},
        "Procure as palavras do texto ligadas a **ensinar**: \"pedagógicas\", \"explicaram\", \"livro\", \"educação\".",
        [rec("desc54", "correta", "Descomplica"), rec("agatha54", "A", "Projeto Agatha Edu")],
        [cl(HIS, HISC, "Pré-história e Antiguidade oriental", "Arte rupestre africana e transmissão de saberes"),
         cl(HIS, DIV, "História cultural dos povos africanos", "Os San e a educação pela imagem em sociedades sem escrita")],
        "**Objetivo:** reconhecer a função social da arte rupestre em sociedades sem escrita.\n\n**O que facilita:** o texto é explícito (\"mensagens pedagógicas\", \"livro de imagens\").\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n**Dados do INEP:** habilidade H5 de Ciências Humanas; dificuldade facílima (nota equivalente 512).",
        "Compare com a turma pinturas rupestres africanas e as da Serra da Capivara (PI). Pergunte que mensagens elas poderiam transmitir.",
        "A coleção *História geral da África*, da Unesco, foi traduzida e disponibilizada gratuitamente no Brasil; a Serra da Capivara é Patrimônio Mundial.",
        recp("desc54", "agatha54"),
        fontes(54, AG54)),
    "55": mc(
        "Thomas Nagel propõe um experimento mental: e se tudo o que você julga ser o mundo externo existisse **apenas na sua mente**, como um sonho ou alucinação de que você nunca despertaria? Nesse caso, não haveria mundo \"real\" para onde acordar, e por isso não seria igual a um sonho normal.\n\nA pergunta: o texto dá visibilidade a qual doutrina filosófica contemporânea?",
        "A hipótese de que só existe a **minha** mente, e de que não posso ter certeza de que há um mundo e outras pessoas fora dela, é o **solipsismo** (do latim *solus ipse*, \"só eu mesmo\"). Ele reconhece os limites do conhecimento para afirmar uma experiência compartilhada com outros. Resposta **E**.",
        {"A": "O personalismo valoriza a pessoa humana em relação com outras; não põe em dúvida a existência do mundo externo.",
         "B": "O falsificacionismo (Popper) trata de testar e refutar teorias científicas; não é o tema do texto.",
         "C": "O falibilismo diz que nossas crenças podem estar erradas, mas não supõe que o mundo exista só na mente.",
         "D": "É a armadilha mais forte. O idealismo se aproxima do texto, mas a ênfase em **você** e na **sua** mente, sozinho, caracteriza o solipsismo, a forma mais extrema dessa dúvida."},
        "Repare no pronome do texto: \"**sua** mente\", \"**você** jamais fosse despertar\". Tudo gira em torno de um único sujeito: solipsismo.",
        [rec("desc55", "correta", "Descomplica"), rec("ass55", "D", "Plataforma Assaad"), rec("agatha55", "analise", "Projeto Agatha Edu")],
        [cl(FIL, FILC, "Teoria do conhecimento", "Solipsismo: a dúvida sobre o mundo externo e outras mentes"),
         cl(FIL, FILC, "Filosofia contemporânea", "Experimento mental de Thomas Nagel")],
        "**Objetivo:** identificar uma doutrina filosófica a partir de um experimento mental.\n\n**O que facilita:** quem conhece o termo solipsismo reconhece a ideia.\n\n**O que dificulta:** as alternativas citam várias doutrinas parecidas, e D (idealismo) é muito próxima. Pela nota do INEP, foi uma das questões mais difíceis do 1º dia.\n\n**Dados do INEP:** habilidade H1 de Ciências Humanas; dificuldade classificada como impossível (nota equivalente 897).",
        "Use filmes como *Matrix* para apresentar o experimento mental e peça que os alunos tentem provar que o mundo externo existe.",
        "A realidade virtual e as discussões sobre simulação (\"vivemos numa simulação?\") recolocam a questão do solipsismo em debates populares.",
        recp("desc55", "ass55", "agatha55"),
        fontes(55, AG55)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 46 a 55 (Ciências Humanas)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D1_CD1"
GEO, HIS, FIL, SOC_D = "Geografia", "História", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
EST = "Características e transformações das estruturas produtivas"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/1dia/enem2022_1dia.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2022 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    46: "no-experimento-descrito-relacao-com-paisagem-e-com-religiosidade-permite-que-o-sertanejo-seja",
    47: "no-trecho-filosofa-hannah-arendt-mostra-importancia-da-linguagem-no-processo-de",
    48: "o-texto-que-guarda-grafia-original-da-autora-expoe-uma-caracteristica-da-sociedade-brasileira-qu",
    49: "intensificacao-da-ocupacao-urbana-demonstrada-afeta-de-forma-imediata-oa",
    50: "no-texto-ha-uma-critica-ao-modo-de-ocupacao-espaco-amazonico-pautada-na",
    51: "qual-mudanca-estrutural-e-resultado-da-forma-de-organizacao-economica-descrita-no-texto",
    52: "letra-da-cancao-valoriza-uma-dimensao-espaco-rural-brasileiro-em-sua-relacao-com-cidade-ao-re",
    53: "o-registro-das-atividades-descritas-associa-insercao-da-figura-feminina-nos-espacos-de-leitura-e-e",
    54: "atuacao-dos-trabalhadores-mencionados-no-texto-representou-na-capital-imperio-um-momento-de",
    55: "atividades-agricolas-desenvolvidas-na-regiao-mencionada-intensificam-o-problema-ambiental-expos",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2022-d1/"
for n in (49, 54):
    novo(f"ass{n}", f"Questão {n}, caderno azul, 1º dia: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("canudos", "Guerra de Canudos (tema de Os Sertões)", "https://pt.wikipedia.org/wiki/Revolta_dos_Canudos", "wikipedia")
novo("blog_arendt", "Hannah Arendt no Enem: banalidade do mal e vida ativa (Blog Descomplica)", "https://descomplica.com.br/blog/hannah-arendt-no-enem-banalidade-do-mal-vida-ativa-2/", "artigo")
novo("quarto", "Quarto de Despejo (diário de Carolina Maria de Jesus)", "https://pt.wikipedia.org/wiki/Quarto_de_Despejo", "wikipedia")
novo("negro_termo", "Negro (termo)", "https://pt.wikipedia.org/wiki/Negro_(termo)", "wikipedia")
novo("blog_impermeaveis", "Cidades impermeáveis: entenda o tema no Enem (Blog Descomplica)", "https://descomplica.com.br/blog/cidades-impermeaveis-entenda-a-bomba-no-enem-2/", "artigo")
novo("madeira_mamore", "Estrada de Ferro Madeira-Mamoré", "https://pt.wikipedia.org/wiki/Estrada_de_Ferro_Madeira-Mamor%C3%A9", "wikipedia")
novo("mad_maria", "Mad Maria (romance e série sobre a construção da ferrovia)", "https://pt.wikipedia.org/wiki/Mad_Maria", "wikipedia")
novo("castells_en", "The Information Age, de Manuel Castells (em inglês)", "https://en.wikipedia.org/wiki/The_Information_Age:_Economy,_Society_and_Culture", "wikipedia")
novo("blog_castells", "Sociedade em rede: use Castells no Enem (Blog Descomplica)", "https://descomplica.com.br/blog/sociedade-em-rede-use-castells-para-arrasar-no-enem-2/", "artigo")
novo("embrapa_sal", "Salinidade no Semiárido (Embrapa, Documentos 298, PDF)", "https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1174794/1/DOCUMENTOS-MAGNA-298.pdf", "artigo")
novo("cna_sal", "Solo salinizado: saiba como recuperar (CNA)", "https://cnabrasil.org.br/noticias/solo-salinizado-saiba-como-recuperar", "artigo")


def fontes(n, *extra):
    return (DESC.format(s=SLUG[n]),) + tuple(extra) + (OBJ,)


F = {
    "46": mc(
        "Em *Os sertões*, Euclides da Cunha descreve a \"experiência de Santa Luzia\". Na noite de 12 de dezembro, o sertanejo deixa ao relento **seis pedrinhas de sal**, cada uma representando um mês, de janeiro a junho. Na manhã do dia 13, observa: se estão **intactas**, haverá seca; se a primeira **se dissolveu** (\"transmudada em aljôfar límpido\", uma gota), choverá em janeiro; se a segunda, em fevereiro; se a maioria ou todas, \"é inevitável o inverno benfazejo\" (a estação de chuvas).\n\nA pergunta: a relação com a paisagem e a religiosidade permite que o sertanejo seja o quê?",
        "O ritual é religioso (dia de Santa Luzia), mas o que o sertanejo faz é **ler o ambiente**: o sal absorve a umidade do ar e se dissolve quando o ar está úmido, sinal de chuva próxima. Ele conhece a Caatinga a ponto de transformar um sinal da natureza em previsão. É **íntimo à Caatinga ao interpretar condições ambientais**. Resposta **D**.",
        {"A": "É a armadilha. Há devoção, mas o sertanejo não **aceita** passivamente o destino: ele **observa** e interpreta a natureza para se preparar.",
         "B": "A pobreza não é tratada no trecho, e o ritual serve justamente para não depender do acaso.",
         "C": "O experimento não trata de solos ou terrenos cultiváveis, e sim de umidade e chuva.",
         "E": "Não há identificação de plantas; o elemento observado é o sal."},
        "Pergunte **o que** o sertanejo observa (o sal) e **para quê** (saber se vai chover). A resposta liga a tradição ao conhecimento do ambiente.",
        [rec("caatinga", "correta"), rec("canudos", "enunciado"), rec("desc46", "A", "Descomplica")],
        [cl(GEO, DOM, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Saber tradicional sertanejo: a experiência de Santa Luzia"),
         cl(SOC_D, DIV, "Cultura Material e imaterial", "Religiosidade popular e previsão de chuva no semiárido")],
        "**Objetivo:** reconhecer o conhecimento ambiental contido numa prática religiosa tradicional.\n\n**O que facilita:** o texto descreve o experimento passo a passo.\n\n**O que dificulta:** A usa a palavra \"devoção\", que combina com o ritual; é preciso perceber que a prática é de observação ativa.\n\n**Dados do INEP:** habilidade H26 de Ciências Humanas; dificuldade difícil (nota equivalente 653).",
        "Faça o experimento em sala: deixe sal grosso em pires em dias secos e úmidos e compare. Explique por que o sal é *higroscópico* (absorve água do ar). Depois discuta outros saberes populares de previsão do tempo (formigas, canto de aves).",
        "Os \"profetas da chuva\" do sertão nordestino se reúnem anualmente em Quixadá (CE) para dar previsões baseadas em sinais da natureza; o encontro é tema de estudos de antropologia e meteorologia.",
        recp("caatinga", "canudos", "obj"),
        fontes(46)),
    "47": mc(
        "No trecho de *A condição humana*, Hannah Arendt diz que, quando o discurso entra em jogo, a questão se torna política, \"pois é o discurso que faz do homem um ser político\". Tudo o que os homens fazem só tem sentido \"na medida em que pode ser discutido\". Talvez existam verdades além da linguagem importantes para o homem **no singular**, mas os homens **no plural**, que vivem e agem no mundo, só experimentam o significado das coisas \"**por poderem falar e ser inteligíveis entre si**\".\n\nA pergunta: a linguagem é importante em que processo?",
        "Para Arendt, é pela fala que as pessoas se entendem, discutem e dão sentido ao que fazem **juntas**. A linguagem é o que torna possível a vida em comum, a vida política. Ela é central na **construção da sociabilidade**. Resposta **E**.",
        {"A": "O texto não fala de cultura em geral; fala de dar sentido às ações compartilhadas.",
         "B": "Criatividade não aparece no trecho.",
         "C": "É o oposto. A individualidade é o \"homem no singular\", que Arendt separa da dimensão política. A linguagem importa para os homens **no plural**.",
         "D": "A técnica não é tratada no trecho."},
        "Repare na oposição **singular × plural** que Arendt faz. A linguagem é ligada ao plural: viver com os outros.",
        [rec("blog_arendt", "correta", "Descomplica"), rec("desc47", "C", "Descomplica")],
        [cl(FIL, FILC, "Filosofia política", "Hannah Arendt: discurso e pluralidade"),
         cl(FIL, FILC, "Filosofia da linguagem", "Linguagem como base da vida em comum")],
        "**Objetivo:** identificar a função da linguagem no pensamento político de Arendt.\n\n**O que facilita:** as expressões \"ser político\" e \"inteligíveis entre si\".\n\n**O que dificulta:** C (individualidade) é tentadora para quem não percebe a oposição singular × plural.\n\n**Dados do INEP:** habilidade H24 de Ciências Humanas; dificuldade fácil (nota equivalente 575).",
        "Proponha que a turma tente resolver uma decisão coletiva (escolher um passeio) sem falar nem escrever. Depois discutam: o que a linguagem torna possível na vida em grupo?",
        "O debate sobre polarização e bolhas nas redes sociais retoma a ideia de Arendt: sem diálogo entre pessoas que pensam diferente, a vida política se empobrece.",
        recp("blog_arendt", "obj"),
        fontes(47)),
    "48": mc(
        "No diário *Quarto de despejo*, Carolina Maria de Jesus conta que conversava com um homem negro que lia o jornal, **revoltado** com um guarda civil **branco** que **espancou um homem negro e o amarrou numa árvore**. Ela comenta: \"há certos brancos que transforma preto em bode expiatório. Quem sabe se guarda civil ignora que já foi extinta a escravidão e **ainda estamos no regime da chibata**?\"\n\nA pergunta: que característica da sociedade brasileira o texto expõe?",
        "O episódio mostra a violência de um agente do Estado contra um homem negro, e Carolina liga isso diretamente à escravidão (\"regime da chibata\"). A discriminação não é um ato isolado: está nas instituições e vem da história do país. É o **racismo estrutural**. Resposta **A**.\n\n*Racismo estrutural* é o racismo que está entranhado nas instituições e no funcionamento normal da sociedade, e não só em atitudes individuais.",
        {"B": "O texto não fala de emprego.",
         "C": "Concentração de renda não é tratada no episódio.",
         "D": "O homem lê o jornal; não há exclusão de acesso à informação.",
         "E": "A educação não aparece no trecho."},
        "Busque a palavra-chave que liga passado e presente: \"chibata\" lembra a escravidão. Quando a violência racial de hoje é ligada à escravidão, pense em racismo estrutural.",
        [rec("quarto", "enunciado"), rec("desc48", "correta", "Descomplica")],
        [cl(SOC_D, SOCC, "Relações étnico-raciais", "Racismo estrutural e violência policial em Carolina Maria de Jesus"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Herança da escravidão no Brasil do século XX")],
        "**Objetivo:** reconhecer o racismo estrutural num relato de violência.\n\n**O que facilita:** as outras alternativas não têm relação com o texto.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n**Dados do INEP:** habilidade H24 de Ciências Humanas; dificuldade na faixa \"para não zerar\" (nota equivalente 454).",
        "Relacione o trecho (anos 1950) com dados atuais de violência policial por cor da pele, como os do Anuário Brasileiro de Segurança Pública. Discuta a diferença entre racismo individual e estrutural.",
        "Segundo o Anuário Brasileiro de Segurança Pública, a grande maioria das pessoas mortas em intervenções policiais no Brasil é negra. A injúria racial foi equiparada ao crime de racismo pela Lei nº 14.532/2023.",
        recp("quarto", "obj"),
        fontes(48)),
    "49": mc(
        "O esquema mostra o que acontece com a água da chuva conforme a cidade cresce:\n\n- **Cobertura natural:** evapotranspiração 40%, escoamento superficial 10%, infiltração subsuperficial 25%, percolação profunda 25%.\n- **10%-20% de superfície impermeável:** 38%, 20%, 21%, 21%.\n- **35%-50%:** 35%, 30%, 20%, 15%.\n- **75%-100%:** 30%, **55%**, **10%**, **5%**.\n\nA pergunta: a intensificação da ocupação urbana afeta de forma imediata o quê?",
        "Com asfalto e concreto, a água não consegue entrar no solo: o **escoamento superficial** sobe de 10% para 55%, e a infiltração e a percolação despencam (de 25% para 10% e de 25% para 5%). A evapotranspiração também cai. Tudo isso é o caminho da água na natureza: a cidade altera o **ciclo hidrológico**. Resposta **B**.\n\n*Ciclo hidrológico* é o caminho da água entre atmosfera, superfície e subsolo (chuva, evaporação, infiltração, escoamento).",
        {"A": "O nível altimétrico (altitude do terreno) não muda com a impermeabilização.",
         "C": "A cidade pode influenciar o clima local, mas o esquema mostra só a água, e o padrão climático não muda \"de forma imediata\".",
         "D": "A tectônica de placas acontece nas profundezas da Terra e não depende da cidade.",
         "E": "A estrutura das rochas não se altera por causa do tipo de cobertura do solo."},
        "Olhe o que o gráfico mede: só fluxos de **água**. A alternativa certa tem de tratar da água.",
        [rec("ass49", "correta", "Plataforma Assaad"), rec("blog_impermeaveis", "analise", "Descomplica"), rec("desc49", "C", "Descomplica")],
        [cl(GEO, DOM, "As questões ambientais contemporâneas", "Impermeabilização urbana e ciclo hidrológico"),
         cl(GEO, ORG, "Vida urbana", "Escoamento superficial, enchentes e cidade")],
        "**Objetivo:** interpretar um esquema e relacionar urbanização com alterações no ciclo da água.\n\n**O que facilita:** os números mostram claramente a mudança no escoamento e na infiltração.\n\n**O que dificulta:** C pode atrair quem lembra das ilhas de calor urbanas.\n\n**Dados do INEP:** habilidade H30 de Ciências Humanas; dificuldade fácil (nota equivalente 568).",
        "Faça a experiência: despeje a mesma quantidade de água sobre terra, grama e cimento e meça quanto escorre. Relacione com as enchentes na sua cidade e com soluções como jardins de chuva e calçadas permeáveis.",
        "Chuvas extremas em cidades muito impermeabilizadas, como as enchentes em Porto Alegre em 2024 e os alagamentos frequentes em São Paulo, trouxeram o debate sobre \"cidades-esponja\".",
        recp("blog_impermeaveis", "obj"),
        fontes(49, ASS.format(n=49))),
    "50": mc(
        "O trecho de *Trem fantasma*, de Francisco Foot Hardman, fala da construção da ferrovia **Madeira-Mamoré**, na Amazônia (1907-1912). Os doentes eram \"eternos moribundos a vagar entre delírios febris, doses de quinino e corredores da morte\". O moderníssimo Hospital da Candelária era \"santuário e túmulo, monumento ao **progresso científico** e preâmbulo da escuridão\". E as maiores vítimas, os **trabalhadores**, ficaram \"na sombra à margem do palco, **cobaias sem consolo, credores sem nome**\".\n\nA pergunta: em que se baseia a crítica ao modo de ocupação do espaço amazônico?",
        "A ferrovia e o hospital eram símbolos de modernidade e progresso. Mas, para construí-los, milhares de trabalhadores adoeceram e morreram, sem nome nem reconhecimento. A crítica está na **contradição entre desenvolvimento nacional e respeito aos trabalhadores**. Resposta **E**.",
        {"A": "O texto não fala de fauna nem de engenharia ambiental; o foco são as pessoas doentes.",
         "B": "Não se discute a origem das máquinas nem o controle da floresta.",
         "C": "As vítimas do texto são os **trabalhadores** da obra, não os povos nativos.",
         "D": "O quinino aparece como remédio, mas não há disputa entre farmacologia e fitoterapia."},
        "Procure **quem** são as vítimas no texto (\"cobaias\", \"credores sem nome\"). A crítica gira em torno delas.",
        [rec("madeira_mamore", "correta"), rec("mad_maria", "analise"), rec("desc50", "C", "Descomplica")],
        [cl(HIS, HISC, "Brasil República (1889-1930)", "Ferrovia Madeira-Mamoré: progresso e morte de trabalhadores"),
         cl(GEO, ORG, "Formação territorial brasileira", "Ocupação da Amazônia no início do século XX")],
        "**Objetivo:** identificar a crítica histórica contida num texto sobre a ocupação da Amazônia.\n\n**O que facilita:** as metáforas sobre as vítimas (\"cobaias\", \"credores\").\n\n**O que dificulta:** o texto é muito literário; C atrai quem associa Amazônia a povos indígenas.\n\n**Dados do INEP:** habilidade H27 de Ciências Humanas; dificuldade difícil (nota equivalente 680).",
        "Mostre fotos da construção da Madeira-Mamoré (feitas por Dana Merrill) e conte por que ela ganhou o apelido de \"Ferrovia do Diabo\". Compare com grandes obras recentes na Amazônia, como a usina de Belo Monte.",
        "A ferrovia foi tombada pelo Iphan e hoje funciona em trechos turísticos em Porto Velho. Grandes obras na Amazônia continuam a levantar debates sobre condições de trabalho e impactos sociais.",
        recp("madeira_mamore", "mad_maria", "obj"),
        fontes(50)),
    "51": mc(
        "Manuel Castells descreve a nova economia do fim do século XX como **informacional** (depende de gerar e aplicar informação), **global** (seus componentes se organizam em escala mundial, por redes de conexão) e **em rede** (feita da interação entre redes de empresas).\n\nA pergunta: que mudança estrutural resulta dessa forma de organização econômica?",
        "Se a produção é organizada em rede e em escala mundial, ela não fica mais presa a um único lugar: uma empresa pode projetar num país, fabricar peças em outros e montar em outro ainda. Essa é a **desterritorialização da produção**. Resposta **E**.\n\n*Desterritorializar* é desligar uma atividade de um território fixo.",
        {"A": "Fabricação em série é marca do fordismo, modelo anterior ao descrito.",
         "B": "A economia em rede tende a **reduzir** estoques (produção sob demanda, o chamado *just in time*).",
         "C": "Castells não fala de cartéis; a globalização até favoreceu grandes conglomerados.",
         "D": "Padronização também é marca do fordismo; a economia em rede tende à produção flexível e diversificada."},
        "Palavras como \"global\" e \"rede\" indicam produção **espalhada** pelo mundo. Alternativas com série e padronização falam do modelo industrial antigo.",
        [rec("castells_en", "enunciado"), rec("blog_castells", "correta", "Descomplica"), rec("desc51", "analise", "Descomplica")],
        [cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Sociedade em rede e desterritorialização da produção"),
         cl(SOC_D, SOCC, "Ciência, tecnologia e sociedade", "Economia informacional segundo Castells")],
        "**Objetivo:** relacionar a economia em rede descrita por Castells a uma mudança na organização da produção.\n\n**O que facilita:** o texto insiste em \"global\" e \"rede\".\n\n**O que dificulta:** exige diferenciar fordismo de produção flexível.\n\n**Dados do INEP:** habilidade H17 de Ciências Humanas; dificuldade mediana (nota equivalente 636).",
        "Peça que os alunos investiguem onde cada parte do celular deles foi projetada, fabricada e montada. Monte um mapa com as rotas e discuta o que é uma cadeia global de produção.",
        "A pandemia e as tensões entre EUA e China expuseram a fragilidade das cadeias globais; empresas passaram a falar em *nearshoring*, trazendo parte da produção para mais perto.",
        recp("blog_castells", "castells_en", "obj"),
        fontes(51)),
    "52": mc(
        "A canção \"Do Brasil\", de Vander Lee, diz que olhar o Brasil sem ver o sertão \"é como negar o queijo com a faca na mão\". O país \"movido a tijolo e cimento / precisa de **arroz com feijão**\", de \"comida na mesa\". E manda agradecer a Clemente, que leva **a semente**; a Zezé, no \"penoso balé de pisar no **cacau**\"; e a Maria, que amanhece \"lá no **milharal**\".\n\nA pergunta: que função do espaço rural a canção ressalta em sua relação com a cidade?",
        "A cidade (\"tijolo e cimento\") depende do campo para comer: arroz, feijão, pão, semente, cacau, milho. A canção agradece aos trabalhadores rurais por isso. A função ressaltada é **promover a produção alimentar**. Resposta **D**.",
        {"A": "Os trabalhadores citados estão no campo, produzindo; a canção não fala de mão de obra qualificada indo para a cidade.",
         "B": "O trabalho descrito é manual (\"pisar no cacau\", levar semente no embornal); não há tecnologia.",
         "C": "A canção não fala de biodiversidade ou preservação.",
         "E": "Moradia não aparece; o tema é a comida."},
        "Faça uma lista do vocabulário da canção: arroz, feijão, pão, semente, cacau, milharal. O campo de sentido é **alimento**.",
        [rec("desc52", "correta", "Descomplica")],
        [cl(GEO, EST, "Produção e transformação dos espaços agrários", "Campo e cidade: o rural como produtor de alimentos"),
         cl(GEO, EST, "Diferentes formas de organização da produção", "Trabalho rural na canção Do Brasil")],
        "**Objetivo:** reconhecer a relação campo-cidade representada numa canção.\n\n**O que facilita:** o vocabulário de comida é muito forte.\n\n**O que dificulta:** quase nada.\n\n**Dados do INEP:** habilidade H18 de Ciências Humanas; dificuldade fácil (nota equivalente 559).",
        "Peça que os alunos rastreiem de onde vêm os alimentos do almoço da escola. Discuta a agricultura familiar e o Programa Nacional de Alimentação Escolar (PNAE), que obriga a compra de parte dos alimentos de agricultores familiares.",
        "Segundo o IBGE, a agricultura familiar responde por grande parte dos alimentos que chegam à mesa dos brasileiros; a volta do Brasil ao Mapa da Fome da ONU e sua saída em 2025 recolocaram o tema em pauta.",
        recp("obj"),
        fontes(52)),
    "53": mc(
        "O texto conta que, a partir de 1840, um número cada vez maior de **mulheres letradas** passou a ler novelas e **folhetins** (histórias publicadas em capítulos nos jornais). Isso ampliou um público leitor feminino ávido por narrativas que mostravam \"os dramas e os conflitos de uma mulher em processo de transformação\". No Segundo Reinado, as mulheres se tornaram **público determinante** da literatura e da imprensa e, além disso, cresceu o número de **escritoras** e surgiu uma **imprensa feminina**, \"editada, escrita e dirigida por e para mulheres\".\n\nA pergunta: a que o texto associa a inserção das mulheres na leitura e na escrita?",
        "Ler folhetins, formar um público feminino, escrever e criar jornais de mulheres: são **práticas culturais novas** no Brasil do século XIX. A inserção feminina está associada ao **surgimento de novas práticas culturais**. Resposta **A**.",
        {"B": "O texto não diz que as mulheres contestavam hábitos masculinos; mostra a criação de práticas próprias.",
         "C": "O público citado é de mulheres, não de jovens.",
         "D": "Manuais pedagógicos não são mencionados; o texto fala de folhetins e imprensa.",
         "E": "O texto fala de imprensa feminina, não do aparecimento de várias editoras comerciais."},
        "Junte as atividades do texto (ler, escrever, publicar) e pergunte: o que elas têm em comum? São formas de cultura que estão surgindo.",
        [rec("desc53", "correta", "Descomplica")],
        [cl(HIS, HISC, "Brasil Império", "Mulheres leitoras e escritoras no Segundo Reinado"),
         cl(SOC_D, SOCC, "Gênero e sexualidade", "Público feminino, folhetim e imprensa de mulheres")],
        "**Objetivo:** relacionar a presença feminina na leitura e na escrita a mudanças culturais do século XIX.\n\n**O que facilita:** o texto descreve atividades novas (folhetim, imprensa feminina).\n\n**O que dificulta:** B e E soam plausíveis no contexto, mas o texto não as sustenta.\n\n**Dados do INEP:** habilidade H21 de Ciências Humanas; dificuldade mediana (nota equivalente 600).",
        "Mostre páginas de jornais femininos do século XIX (como *O Sexo Feminino*, de Francisca Senhorinha da Motta Diniz) e compare com o folhetim *A Moreninha*, de Macedo. Discuta o que as mulheres liam e escreviam.",
        "Pesquisas sobre escritoras brasileiras do século XIX, como Maria Firmina dos Reis e Nísia Floresta, têm recuperado autoras antes esquecidas pelos livros didáticos.",
        recp("obj"),
        fontes(53)),
    "54": mc(
        "O texto diz que os **caixeiros** do comércio varejista do Rio de Janeiro (empregados de lojas) estiveram entre os primeiros trabalhadores a se **organizar em associações** e a exigir que o poder público mediasse suas lutas por direitos. Na década de **1880**, eles \"participaram da arena política e ganharam as ruas\" junto com **republicanos e abolicionistas**.\n\nA pergunta: a atuação desses trabalhadores representou, na capital do Império, um momento de quê?",
        "Nos anos 1880, a monarquia vivia sua crise final. Os caixeiros se juntaram aos **republicanos** (que queriam acabar com a monarquia) e aos **abolicionistas** (que atacavam a escravidão, base do Império). Essa mobilização representou um momento de **contestação dos princípios monárquicos**. Resposta **E**.",
        {"A": "Os caixeiros lutavam por direitos, ou seja, contra as regras impostas pelos patrões.",
         "B": "Republicanos e abolicionistas defendiam ideias liberais (liberdade, cidadania); não houve abandono delas.",
         "C": "O texto fala de lutas por direitos, não de contratos de trabalho fortalecidos.",
         "D": "Eram associações iniciais; falar em \"consolidação\" de sindicatos é anacrônico para a década de 1880."},
        "Data + companhia: anos 1880 + republicanos + abolicionistas = crise do Império. Procure a alternativa que fala contra a monarquia.",
        [rec("ass54", "correta", "Plataforma Assaad"), rec("desc54", "D", "Descomplica")],
        [cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Caixeiros, republicanos e abolicionistas na crise do Império"),
         cl(HIS, HISC, "Brasil Império", "Organização de trabalhadores urbanos na década de 1880")],
        "**Objetivo:** situar a mobilização de trabalhadores no contexto da crise da monarquia.\n\n**O que facilita:** a menção a republicanos e abolicionistas.\n\n**O que dificulta:** foi uma das questões mais difíceis da prova. D é atraente para quem pensa em sindicatos, mas é anacrônica; exige conhecer o contexto dos anos 1880.\n\n**Dados do INEP:** habilidade H25 de Ciências Humanas; dificuldade dificílima (nota equivalente 736).",
        "Monte com a turma uma linha do tempo de 1870 a 1889 (Manifesto Republicano, Lei do Ventre Livre, Lei Áurea, Proclamação da República) e localize nela a mobilização dos caixeiros.",
        "Trabalhadores do comércio continuam entre as maiores categorias do país; o debate sobre jornadas de trabalho (como a escala 6x1) mobilizou comerciários em 2024.",
        recp("ass54", "obj"),
        fontes(54, ASS.format(n=54))),
    "55": mc(
        "O texto explica que **solos salinos** têm alta concentração de sais e ocorrem em partes baixas do relevo, em regiões áridas e semiáridas. No polígono das secas do Nordeste, a água da chuva escorre para os locais baixos levando sais e **evapora rápido antes de se infiltrar**; a cada repetição, sobra um pouco de sal na superfície, e com os anos o solo se **saliniza**. Nas últimas décadas, a **expansão agrícola** ampliou esse processo.\n\nA pergunta: como as atividades agrícolas intensificam o problema?",
        "A irrigação leva muita água (com sais dissolvidos) para o solo. No semiárido, com calor forte, a água evapora e **o sal fica**. Se não houver **drenagem** para levar o excesso de água e sais embora, o sal se acumula a cada ciclo, repetindo o processo natural descrito no texto, só que em ritmo maior. Resposta **B**.",
        {"A": "Pinus não é cultura típica do semiárido nordestino, e o pousio (descanso da terra) não tem relação direta com acúmulo de sais.",
         "C": "Açudes armazenam água, mas o mecanismo descrito (retardar a vazão dos rios) não explica o acúmulo de sal na camada superficial do solo agrícola.",
         "D": "Desmatar margens causa assoreamento dos rios, outro problema ambiental, diferente da salinização.",
         "E": "Fertilizantes orgânicos não são a causa apontada; o processo descrito depende de água que evapora deixando sais."},
        "Use o **mecanismo** do texto (água com sais + evaporação + pouca infiltração) e procure a atividade agrícola que repete esse mecanismo: irrigação sem drenagem.",
        [rec("embrapa_sal", "correta", "Embrapa"), rec("cna_sal", "analise", "CNA"), rec("desc55", "E", "Descomplica")],
        [cl(GEO, DOM, "As questões ambientais contemporâneas", "Salinização dos solos no semiárido"),
         cl(GEO, EST, "Produção e transformação dos espaços agrários", "Agricultura irrigada no Nordeste e manejo do solo")],
        "**Objetivo:** relacionar o processo natural de salinização à ação humana na agricultura.\n\n**O que facilita:** o texto explica o mecanismo em detalhe.\n\n**O que dificulta:** foi a questão de maior nota do 1º dia. É preciso transferir o mecanismo natural para a irrigação, que nem é citada no texto; D e E falam de problemas ambientais reais, mas diferentes.\n\n**Dados do INEP:** habilidade H28 de Ciências Humanas; dificuldade dificílima (nota equivalente 764).",
        "Faça um experimento: dissolva sal em água, coloque em um pote com terra e deixe evaporar ao sol; observe a crosta branca. Relacione com os perímetros irrigados do Vale do São Francisco.",
        "Projetos de irrigação no semiárido, como os ligados à transposição do Rio São Francisco, discutem técnicas de drenagem e gotejamento para evitar a salinização.",
        recp("embrapa_sal", "cna_sal", "obj"),
        fontes(55)),
}

salvar(PROVA, F)

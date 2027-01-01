#!/usr/bin/env python3
"""ENEM 2009, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 81 a 90 (Ciências Humanas).
Modelo de Humanas do lote 5 (tópicos com topico("CH", ...)); 2009 não tem habilidade do INEP no banco.
Figuras vistas antes de escrever: Q83 (gráficos das dez maiores reservas de gás e de petróleo, jan. 2008), Q84 (mapa
dos tratados de Tordesilhas, Madri e San Ildefonso), Q85 (cinco fotos com legenda: vinícola no Chile, pequena
agricultura andina, engorda de bovinos nos EUA, irrigação por aspersão na Arábia Saudita, parque eólico na
Califórnia), Q86 (duas charges: pinguins suando no "Polo Sul 2100" e pai e filho indígenas entre tocos queimados) e
Q87 (mapa da aridez na América do Sul)."""
from base import cl, mc, salvar
from r2009reg_D1_comum import GEO, HIS, PROVA, fontes, prof, recs, recsp, registrar, topico

# Endereços tirados do índice da prova no Descomplica (aberto por curl em 01/01/2027) e páginas abertas uma a uma: a
# frase "A resposta correta da questão N ... é a alternativa X" confere com o gabarito do banco nas 10 questões.
for _k, _f in (("81", "no-presente-observa-se-crescente-atencao-aos-efeitos-da-atividade-humana-em-diferentes-areas/"),
               ("82", "com-a-perspectiva-do-desaparecimento-das-geleiras-no-polo-norte-grandes-reservas-de-petroleo/"),
               ("83", "no-mundo-contemporaneo-as-reservas-energeticas-tornam-se-estrategicas-para-muitos-paises-no-cenario/"),
               ("84", "terras-brasileiras-foram-divididas-por-meio-de-tratados-entre-portugal-e-espanha-de-acordo-com-e/"),
               ("85", "o-clima-e-um-dos-elementos-fundamentais-nao-so-na-caracterizacao-das-paisagens-naturais-mas-tambem/"),
               ("86", "reunindo-se-as-informacoes-contidas-nas-duas-charges-infere-se-que/"),
               ("87", "na-figura-observa-se-uma-classificacao-de-regioes-da-america-do-sul-segundo-o-grau-de-aridez/"),
               ("88", "a-medida-que-a-demanda-por-agua-aumenta-as-reservas-desse-recurso-vao-se-tornando-imprevisiveis/"),
               ("89", "a-mais-profunda-objecao-que-se-faz-a-ideia-da-criacao-de-uma-cidade-como-brasilia-e-que-o-seu-dese/"),
               ("90", "as-areas-do-planalto-do-cerrado-como-a-chapada-dos-guimaraes-a-serra-de-tapirapua-e-a-serra-dos-p/")):
    registrar(_k, _f)

# Conteúdos de Ciências Humanas (exatamente como em data/enem/taxonomia.json)
PROD = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
GPOP = "Geografia: conceitos e população (complemento)"

# Fontes das atualidades com data, número ou nome (vistas em resultado de busca, 01/01/2027)
F_COP30 = "https://agenciagov.ebc.com.br/noticias/202511/cop30-e-encerrada-com-o-pacote-de-belem-aprovado-por-195-paises"
F_BRUNDT = "https://www.are.admin.ch/en/1987-brundtland-report"
F_ESSEQ = "https://www.correiobraziliense.com.br/mundo/2023/12/6664634-essequibo-5-pontos-para-entender-o-polemico-referendo-na-venezuela-sobre-anexar-parte-da-guiana.html"
F_2024 = "https://eu-space.europa.eu/news/copernicus-global-climate-report-2024-confirms-last-year-warmest-record-first-ever-above-15degc-annual-average-temperature"
F_FRUTA = "https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/571922/1/doc201.pdf"
F_CANT = "https://agenciabrasil.ebc.com.br/geral/noticia/2014-12/sao-paulo-sofreu-pior-crise-de-agua-da-sua-historia-em-2014"
F_BSB = "https://catracalivre.com.br/noticias/inaugurada-em-1960-e-reconhecida-pela-unesco-em-1987-a-capital-brasileira-desenhada-por-lucio-costa-e-a-unica-cidade-moderna-com-o-titulo-de-patrimonio-mundial/"
F_PANT = "https://agencia.fapesp.br/em-2020-grandes-incendios-queimaram-30-da-area-do-pantanal/44693"


def TH(prefixo):
    return topico("CH", prefixo)


F = {
    "81": mc(
        "Hoje há crescente atenção aos efeitos da atividade humana sobre o meio ambiente, e a sustentabilidade aparece com frequência, nos fóruns internacionais e nacionais, como princípio orientador de ações e propostas.\n\nA pergunta: como se explica a sustentabilidade?",
        "A definição mais conhecida de **desenvolvimento sustentável** vem do Relatório Brundtland, da ONU (*Nosso futuro comum*, 1987): é o desenvolvimento que **satisfaz as necessidades atuais sem comprometer a capacidade das gerações futuras de atender às suas próprias necessidades**. Ela considera juntas as dimensões **econômica, social e ambiental**. Resposta **E**.",
        {"A": "A sustentabilidade parte da ideia contrária: é possível manter atividades econômicas ao longo do tempo reduzindo os danos ao ambiente.",
         "B": "A sustentabilidade busca conciliar crescimento e preservação, e não afirmar que eles são incompatíveis.",
         "C": "A sustentabilidade inclui a conservação dos recursos naturais; a alternativa diz o contrário.",
         "D": "A proteção da biodiversidade é parte da sustentabilidade, mas não a explica inteira: faltam as dimensões econômica e social."},
        "A sustentabilidade pensa só no presente ou também em quem ainda vai nascer?",
        recs("81"),
        [cl(GEO, NAT, TH("Origem e evolução do conceito de sustentabilidade"), "Desenvolvimento sustentável: necessidades atuais e gerações futuras")],
        prof("81",
             "reconhecer a definição de desenvolvimento sustentável, com as dimensões econômica, social e ambiental.",
             "a alternativa E traz a definição clássica, bastante difundida.",
             "D descreve um objetivo real ligado à sustentabilidade, mas parcial, e pode atrair quem associa o tema só à proteção das florestas."),
        "Peça que os alunos escolham uma atividade econômica da região e discutam o que seria preciso mudar nela para atender às três dimensões da sustentabilidade.",
        "Em novembro de 2025, Belém sediou a COP30, a conferência do clima da ONU, que terminou com um conjunto de decisões chamado Pacote de Belém.",
        recsp("81"),
        fontes("81") + (F_BRUNDT, F_COP30)),
    "82": mc(
        "Com a perspectiva de desaparecimento das geleiras do Polo Norte, grandes reservas de petróleo e minérios, hoje inacessíveis, poderão ser exploradas, e já atiçam a cobiça das potências (texto do *Le Monde Diplomatique Brasil*, \"Guerra Fria sobre o Ártico\").\n\nA pergunta: além do grande potencial, por que a exploração de petróleo e minérios no Ártico se torna atraente?",
        "O **Oriente Médio**, onde estão as maiores reservas de petróleo, tem guerras e instabilidade política que ameaçam o abastecimento. O Ártico é cercado por países como Rússia, Estados Unidos, Canadá, Noruega e Dinamarca, numa **zona geopolítica mais estável**. Isso torna as suas reservas atraentes como alternativa. Resposta **A**.",
        {"B": "O clima muito frio faz do Ártico uma região pouco atraente para o povoamento; o interesse é pelos recursos, e não pela ocupação humana.",
         "C": "Os países que disputam o Ártico são, em sua maioria, potências desenvolvidas, e não países em desenvolvimento.",
         "D": "Explorar petróleo e minérios no Ártico aumenta o risco de poluição numa região frágil; não reduz a poluição de outras áreas.",
         "E": "A matriz energética mundial é dominada pelos combustíveis fósseis, e não pelas fontes renováveis."},
        "Compare o Ártico com a principal região produtora de petróleo do mundo. O que faz falta naquela região?",
        recs("82"),
        [cl(GEO, ORG, TH("Conflitos político-culturais pós-Guerra Fria"), "Disputa pelos recursos do Ártico"),
         cl(GEO, GPOP, TH("Fontes de energia"), "Reservas de petróleo e segurança energética")],
        prof("82",
             "relacionar o interesse pelas reservas do Ártico à busca de fontes de energia em regiões geopoliticamente mais estáveis.",
             "as alternativas B, C, D e E trazem afirmações contrárias a fatos conhecidos (clima, países envolvidos, poluição, matriz energética).",
             "a resposta não está no texto: exige que o aluno compare o Ártico com o Oriente Médio."),
        "Mostre um mapa do Ártico visto de cima e peça que os alunos identifiquem os países que o cercam e as novas rotas de navegação abertas com o degelo.",
        "O degelo do Ártico no verão tem aberto rotas de navegação que encurtam a viagem entre a Europa e a Ásia, o que aumenta a disputa entre os países da região.",
        recsp("82"),
        fontes("82")),
    "83": mc(
        "Dois gráficos mostram os dez países com as maiores reservas comprovadas de gás natural e de petróleo até janeiro de 2008. No gás: Rússia, Irã, Catar, Arábia Saudita, Emirados Árabes Unidos, Estados Unidos, Nigéria, Argélia, Venezuela (9º lugar) e Iraque. No petróleo: Arábia Saudita, Canadá, Irã, Iraque, Kuwait, Emirados Árabes Unidos, Venezuela (7º lugar), Rússia, Líbia e Nigéria.\n\nA pergunta: por que as reservas da Venezuela aparecem nas duas classificações?",
        "Estar entre os dez primeiros em petróleo e em gás natural ao mesmo tempo mostra que a Venezuela tem grandes reservas dos dois combustíveis fósseis, o que faz dela uma **grande potência energética mundial**. Resposta **E**.",
        {"A": "Fazer parte de um bloco econômico não tem relação com o tamanho das reservas de petróleo e gás de um país.",
         "B": "As reservas venezuelanas são exploradas há muito tempo: a Venezuela é uma grande exportadora de petróleo.",
         "C": "Qualquer exploração de petróleo e gás causa alterações ambientais.",
         "D": "Grande parte do petróleo venezuelano é exportada; e o uso interno não explica a presença nas duas listas."},
        "Aparecer nas duas listas de maiores reservas diz o que sobre a importância energética do país?",
        recs("83"),
        [cl(GEO, GPOP, TH("Fontes de energia"), "Reservas mundiais de petróleo e gás natural")],
        prof("83",
             "ler gráficos de reservas de petróleo e gás e concluir sobre a importância energética da Venezuela.",
             "a Venezuela aparece nas duas listas, e só a alternativa E relaciona isso ao peso energético do país.",
             "A cita um fato da política externa venezuelana sem relação com as reservas; B e D exigem saber que a Venezuela exporta petróleo há décadas."),
        "Peça que os alunos localizem num mapa os países dos dois gráficos e discutam em que regiões do mundo se concentram as reservas de petróleo e gás.",
        "Em dezembro de 2023, a Venezuela fez um referendo para reivindicar o Essequibo, região da vizinha Guiana onde foram descobertas grandes reservas de petróleo.",
        recsp("83"),
        fontes("83") + (F_ESSEQ,)),
    "84": mc(
        "Mapa do Brasil com: a linha do Tratado de Tordesilhas (1494), que passa perto de Belém e de Laguna; o território português segundo Tordesilhas (faixa a leste da linha); o território português com base no Tratado de Madri (1750), muito maior, a oeste da linha; e, no detalhe do Sul, a fronteira do Tratado de San Ildefonso (1777, datado de 1778 no mapa).\n\nA pergunta: de acordo com esses tratados, o que se conclui?",
        "O **Tratado de Madri (1750)** usou o princípio do *uti possidetis* (quem ocupa, possui) e **reconheceu a Portugal as terras já ocupadas a oeste da linha de Tordesilhas**, pela ação de bandeirantes, missionários e criadores de gado. No mapa, a área portuguesa de Madri vai muito além da linha. Resposta **C**.",
        {"A": "No mapa, a linha de Tordesilhas passa perto de Belém, e a foz do Amazonas fica a oeste dela, no lado espanhol.",
         "B": "O Tratado de Tordesilhas usava uma linha imaginária (um meridiano), e não os rios, como limite.",
         "D": "San Ildefonso fez Portugal perder terras no Sul em relação a Madri, mas o território português continuou muito maior do que o de Tordesilhas.",
         "E": "O Tratado de Madri definiu fronteiras entre Portugal e Espanha; não criou vice-reinos na América portuguesa."},
        "No mapa, a área portuguesa pelo Tratado de Madri fica só a leste da linha de Tordesilhas ou avança para o oeste?",
        recs("84"),
        [cl(HIS, ORG, TH("Formação territorial brasileira"), "Tratados de Tordesilhas, Madri e San Ildefonso")],
        prof("84",
             "comparar no mapa os limites de Tordesilhas e de Madri e reconhecer a expansão portuguesa para o oeste.",
             "o mapa mostra com clareza a área de Madri muito além da linha de Tordesilhas.",
             "D exige comparar San Ildefonso com Tordesilhas, e não com Madri; A exige localizar a foz do Amazonas em relação à linha."),
        "Peça que os alunos sobreponham o mapa dos tratados ao mapa atual do Brasil e identifiquem quais estados ficariam fora do território português por Tordesilhas.",
        "As fronteiras do Brasil com os vizinhos são hoje definidas por tratados e marcos, e a vigilância delas envolve o combate ao garimpo ilegal e ao tráfico.",
        recsp("84"),
        fontes("84")),
    "85": mc(
        "O clima é fundamental tanto para caracterizar as paisagens naturais quanto para entender a ocupação do espaço. As alternativas são cinco fotos: A) exploração vinícola no Chile; B) pequena agricultura numa região andina; C) parque de engorda de bovinos nos EUA; D) zonas irrigadas por aspersão na Arábia Saudita; E) parque eólico na Califórnia.\n\nA pergunta: considerando uma determinada restrição climática, que figura representa o uso de tecnologia voltada para a produção?",
        "A Arábia Saudita tem clima desértico, com pouquíssima chuva: a **aridez** é a restrição climática. Os grandes círculos verdes da foto D são plantações **irrigadas por aspersão** (pivô central), que retiram água do subsolo para produzir alimentos no deserto. É a tecnologia usada para superar a falta de chuva. Resposta **D**.",
        {"A": "A foto da vinícola não mostra uma tecnologia que supere uma restrição climática.",
         "B": "A foto mostra agricultura com técnicas tradicionais, feita à mão, e não o uso de tecnologia para superar o clima.",
         "C": "O confinamento de bovinos é uma técnica de produção, mas não está ligado a uma restrição climática.",
         "E": "O parque eólico aproveita o vento, um recurso do clima, para gerar energia; não vence uma restrição climática na produção."},
        "Qual foto mostra um lugar onde o clima seria um obstáculo para produzir, e uma técnica usada para vencê-lo?",
        recs("85"),
        [cl(GEO, PROD, TH("Produção e transformação dos espaços agrários"), "Irrigação em áreas áridas"),
         cl(GEO, NAT, TH("Situação geral da atmosfera"), "Restrições climáticas e técnicas agrícolas")],
        prof("85",
             "identificar a irrigação como tecnologia que supera a restrição climática da aridez.",
             "as legendas indicam os lugares, e a Arábia Saudita é conhecida pelo clima desértico.",
             "E também envolve clima e tecnologia, e o aluno precisa distinguir aproveitar um recurso do clima de superar uma restrição."),
        "Mostre imagens de satélite de plantações com pivô central no Brasil (no cerrado e no semiárido) e discuta de onde vem a água e quais os riscos do uso intenso.",
        "A irrigação com água subterrânea em regiões desérticas tem esgotado aquíferos que levam milhares de anos para se recompor.",
        recsp("85"),
        fontes("85")),
    "86": mc(
        "Duas charges. Na primeira, com o título \"Polo Sul 2100\", dois pinguins suam sob um sol forte, ao lado de um cacto e de ossos no chão, e um deles exclama \"Óxente!\". Na segunda, pai e filho indígenas estão numa área de floresta derrubada e queimada, só com tocos; o filho diz: \"Pai?!! Agora que consegui crescer entendo porque precisamos de cesta básica para sobreviver\".\n\nA pergunta: reunindo as informações das duas charges, o que se infere?",
        "A segunda charge mostra a **destruição da floresta** por desmatamento e queimadas; a primeira imagina o **Polo Sul em 2100** transformado num deserto quente. Juntas, elas sugerem que a destruição das florestas tropicais, que libera gás carbônico e contribui para o aquecimento global, é **uma das causas do aumento da temperatura em lugares distantes, como os polos**. Resposta **D**.",
        {"A": "O clima da Terra tem padrões (zonas climáticas, estações); as charges tratam da mudança desses padrões.",
         "B": "A charge do Polo Sul mostra as consequências lá de ações feitas em outras partes do planeta, e não intervenções humanas mais intensas nos polos.",
         "C": "As queimadas são uma das causas do aquecimento, mas não a única: a queima de combustíveis fósseis é a principal; acabar com elas não deteria o processo.",
         "E": "Os processos naturais também têm alcance global, como as correntes marítimas e a circulação da atmosfera."},
        "O que uma charge mostra acontecendo na floresta e a outra mostra acontecendo no polo? Como as duas se ligam?",
        recs("86"),
        [cl(GEO, NAT, TH("As questões ambientais"), "Desmatamento e aquecimento global")],
        prof("86",
             "relacionar as duas charges para reconhecer o desmatamento tropical como uma das causas do aquecimento global, com efeitos nos polos.",
             "as duas charges têm temas claros (floresta destruída e polo aquecido), e só D as relaciona.",
             "C também liga queimadas e aquecimento, mas exagera ao dizer que eliminar as queimadas deteria o processo."),
        "Peça que os alunos criem uma charge ligando uma ação local (desmatamento, uso do carro, queimada) a um efeito global do aquecimento.",
        "Segundo o serviço europeu Copernicus, 2024 foi o ano mais quente já registrado e o primeiro com temperatura média global acima de 1,5 °C em relação ao período pré-industrial.",
        recsp("86"),
        fontes("86") + (F_2024,)),
    "87": mc(
        "Mapa da América do Sul com regiões classificadas pelo grau de aridez: superárido, árido, semiárido, subúmido e demais áreas. As áreas áridas e superáridas aparecem numa faixa ao longo da costa do Pacífico e dos Andes e no sul do continente; o semiárido aparece no Nordeste do Brasil e numa faixa no interior da Argentina.\n\nA pergunta: em relação às regiões marcadas no mapa, o que se observa?",
        "No semiárido do Nordeste brasileiro, a **irrigação moderna**, com água do rio São Francisco, permitiu criar polos de **fruticultura** (como Petrolina e Juazeiro) que **exportam** uva e manga. Técnicas modernas integraram partes do semiárido ao **comércio internacional**. Resposta **B**.",
        {"A": "As áreas áridas e semiáridas existem por causas naturais (clima, correntes marítimas frias, relevo); a desertificação causada pelo ser humano agrava a situação em algumas delas, mas não as criou.",
         "C": "O semiárido é habitado há milhares de anos por povos indígenas, muito antes da Idade Moderna.",
         "D": "O mapa mostra áreas áridas também fora dos trópicos, no sul do continente; e a aridez não explica sozinha os indicadores sociais.",
         "E": "A vegetação muda entre as áreas (há desertos quase sem plantas e a caatinga, por exemplo) e tem valor econômico."},
        "Pense no vale do rio São Francisco. Que técnica permitiu produzir frutas para exportar no sertão?",
        recs("87"),
        [cl(GEO, NAT, TH("Situação geral da atmosfera"), "Aridez na América do Sul"),
         cl(GEO, PROD, TH("Produção e transformação dos espaços agrários"), "Fruticultura irrigada no semiárido")],
        prof("87",
             "relacionar as áreas secas da América do Sul ao uso de irrigação moderna no semiárido e à sua integração ao comércio internacional.",
             "as alternativas C, D e E trazem generalizações que o próprio mapa e conhecimentos gerais contestam.",
             "A soa plausível porque a desertificação existe, e o aluno precisa saber que as áreas áridas têm origem natural."),
        "Peça que os alunos comparem o mapa com um mapa de correntes marítimas e de relevo da América do Sul e expliquem por que o deserto do Atacama fica junto ao oceano.",
        "O polo de fruticultura irrigada de Petrolina (PE) e Juazeiro (BA), no vale do São Francisco, responde pela maior parte das exportações brasileiras de manga e uva.",
        recsp("87"),
        fontes("87") + (F_FRUTA,)),
    "88": mc(
        "À medida que a demanda por água aumenta, as reservas se tornam imprevisíveis. Modelos matemáticos sobre os efeitos das mudanças climáticas indicam que haverá escassez de água em muitas regiões do planeta, com mudanças nos padrões de chuva.\n\nA pergunta: por que são esperadas mudanças nos padrões de precipitação?",
        "A formação da chuva depende da **temperatura do ar**: ela controla a evaporação, a umidade e a subida do ar que forma as nuvens. As **atividades humanas** alteram a temperatura em **escala local** (ilhas de calor nas cidades, desmatamento) e **global** (aquecimento pelos gases de efeito estufa), e por isso mudam onde e quanto chove. Resposta **E**.",
        {"A": "O aquecimento aumenta a evaporação, e não reduz a formação de nuvens em todo o planeta; as áreas úmidas não serão eliminadas.",
         "B": "As chuvas frontais sempre dependeram da passagem da frente; a alternativa não explica uma mudança nos padrões de chuva.",
         "C": "O aquecimento não vai aumentar a aridez em todo o planeta: algumas regiões devem ficar mais secas e outras mais chuvosas.",
         "D": "A elevação do nível do mar não reduz as chuvas nos continentes."},
        "Do que depende a formação da chuva? E as atividades humanas mudam esse fator?",
        recs("88"),
        [cl(GEO, NAT, TH("Situação geral da atmosfera"), "Mudanças climáticas e padrões de chuva"),
         cl(GEO, NAT, TH("As questões ambientais"), "Escassez de água")],
        prof("88",
             "relacionar as mudanças nos padrões de chuva às alterações na temperatura do ar causadas por atividades humanas, em escala local e global.",
             "A, C e D trazem generalizações absolutas (\"eliminação\", \"todo o planeta\") ou relações sem fundamento.",
             "B usa um conceito correto (chuva frontal) que não responde à pergunta, o que exige atenção ao que está sendo perguntado."),
        "Peça que os alunos comparem a temperatura e a chuva em dias quentes de verão na área urbana e na área rural do município, e discutam o efeito das ilhas de calor.",
        "Entre 2014 e 2015, a Grande São Paulo viveu uma grave crise hídrica, e a Sabesp precisou usar o volume morto do sistema Cantareira.",
        recsp("88"),
        fontes("88") + (F_CANT,)),
    "89": mc(
        "Texto do crítico Mário Pedrosa: a objeção mais profunda à criação de uma cidade como Brasília é que o seu desenvolvimento nunca poderá ser natural, pois parte da ideia de que a atividade social e cultural não pode ser uma construção. Mas quem faz essa crítica esquece que o Brasil, como praticamente toda a América, é criação do homem ocidental.\n\nA pergunta: por que as ideias apontadas no texto estão em oposição?",
        "A **primeira ideia** (a objeção) diz que as cidades, e a vida social, devem nascer de forma **espontânea**, como organismos vivos. A **segunda** responde com um exemplo histórico: o **Brasil e a América foram criados** pela colonização europeia, ou seja, são construções. Por isso, há exemplos que mostram o contrário da objeção. Resposta **E**.",
        {"A": "O texto não reduz a cultura dos povos a exemplos esquemáticos; usa a história da América como argumento.",
         "B": "O texto não diz que as cidades têm papel fraco, nem apresenta a América como exemplo a evitar.",
         "C": "A segunda ideia não diz que a colonização da América foi utópica; diz apenas que a América foi uma criação.",
         "D": "A primeira ideia é contra a construção de cidades, e a segunda a defende: a alternativa inverte as duas posições."},
        "O que a primeira ideia diz sobre como as cidades devem surgir? E o que o exemplo da América mostra?",
        recs("89"),
        [cl(GEO, ORG, TH("Vida urbana"), "Cidades planejadas e espontâneas: o caso de Brasília")],
        prof("89",
             "identificar a oposição entre a ideia de cidade espontânea e o exemplo da América como construção.",
             "o texto tem estrutura clara de objeção e resposta (\"Esquecem-se, porém...\").",
             "C e D usam elementos do texto, mas distorcem ou invertem as posições, o que exige leitura atenta."),
        "Peça que os alunos comparem o mapa de Brasília com o de uma cidade de crescimento espontâneo (como o centro de Salvador ou de Ouro Preto) e listem as diferenças.",
        "Brasília, inaugurada em 1960, é Patrimônio Mundial da Unesco desde 1987, reconhecimento que protege o Plano Piloto de Lucio Costa.",
        recsp("89"),
        fontes("89") + (F_BSB,)),
    "90": mc(
        "As áreas de planalto do cerrado, como a chapada dos Guimarães e as serras de Tapirapuã e dos Parecis, em Mato Grosso, com altitudes de 400 a 800 m, são importantes para manter o nível de água da planície pantaneira (altitude média abaixo de 200 m), sobretudo na estiagem. Nas cheias, a inundação ocorre pela chuva nas cabeceiras, pelo afloramento do lençol freático e pela baixa declividade. Na estiagem, a biodiversidade depende das águas dos principais rios, cujo volume tem diminuído, principalmente nas cabeceiras.\n\nA pergunta: que medida é a mais eficaz para conservar a planície pantaneira e sua biodiversidade?",
        "O texto mostra que a água do Pantanal vem das **cabeceiras dos rios**, nos planaltos ao redor, e que o volume tem diminuído justamente lá. O desmatamento dessas áreas reduz a infiltração da chuva e provoca **erosão**, que leva sedimentos para os rios (assoreamento). Por isso, a medida mais eficaz é **controlar o desmatamento e a erosão nas nascentes**. Resposta **D**.",
        {"A": "Parques na planície não protegem as cabeceiras, que ficam nos planaltos e são a origem do problema descrito.",
         "B": "A pesca e a caça predatórias são problemas, mas o texto trata da diminuição da água, que tem outra causa.",
         "C": "Aumentar as pastagens exige desmatar e agrava a erosão; a vegetação nativa protege melhor o solo.",
         "E": "Barragens alteram o ciclo natural de cheias e secas, do qual dependem os ecossistemas pantaneiros."},
        "Segundo o texto, de onde vem a água que mantém o Pantanal? Onde o volume está diminuindo?",
        recs("90"),
        [cl(GEO, NAT, TH("Os grandes domínios da vegetação"), "Pantanal e cerrado: cabeceiras e ciclo das águas"),
         cl(GEO, NAT, TH("As questões ambientais"), "Desmatamento, erosão e assoreamento")],
        prof("90",
             "relacionar a conservação do Pantanal à proteção das nascentes nos planaltos do cerrado.",
             "o texto destaca as cabeceiras e a diminuição do volume de água nelas.",
             "A e E parecem medidas de proteção, e o aluno precisa perceber que não atingem a causa descrita no texto ou até a agravam."),
        "Mostre um mapa da bacia do Alto Paraguai, com o planalto e a planície, e peça que os alunos tracem o caminho da água das nascentes até o Pantanal.",
        "Em 2020, grandes incêndios queimaram cerca de 30% da área do Pantanal no Brasil, segundo estudo divulgado pela Agência Fapesp.",
        recsp("90"),
        fontes("90") + (F_PANT,)),
}

if __name__ == "__main__":
    salvar(PROVA, F)

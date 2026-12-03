#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 51 a 60 (a 55 já estava comentada)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D1_CD1"
GEO, HIS, FIL, SOC = "Geografia", "História", "Filosofia", "Sociologia"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2025/primeiro-dia/{s}/"
TM = "https://www.todamateria.com.br/prova-de-linguagens-e-ciencias-humanas-enem-2025-com-gabarito-explicado/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2025/1dia/enem2025_1dia.pdf"
S = {51: "letra-da-cancao-apresenta-permanencia-de-uma-situacao-da-vida-cotidiana-ao-destacar",
     52: "de-acordo-com-o-texto-denominacao-recebida-pela-pandemia-comeco-seculo-xx-foi-determinada-p",
     53: "percepcao-sobre-danca-e-cultura-corporal-apresenta-aspectos-relacionados-respectivamente",
     54: "critica-apresentada-no-texto-evidencia-uma-dinamica-socioespacial-marcada-pela",
     56: "qual-e-o-efeito-economico-problema-ambiental-apresentado-no-texto",
     57: "os-itinerarios-afetivos-e-socioespaciais-mencionados-no-texto-associam-se-vida-dos-personagens-por",
     58: "de-acordo-com-o-texto-participacao-no-processo-eleitoral-brasileiro-apos-reforma-de-1881-sofreu",
     59: "de-acordo-com-o-texto-dificuldade-na-producao-de-energia-e-causada-pela-alteracao-das",
     60: "o-texto-defende-uma-motivacao-capitalista-para-o-campo-dos-negocios-na-qual-o-lucro-se-mostra-assoc"}
ASS = {52: "https://plataformaassaad.com.br/questao-52-caderno-azul-enem-2025-dia-1/",
       53: "https://plataformaassaad.com.br/questao-53-caderno-azul-enem-2025-dia-1/",
       56: "https://plataformaassaad.com.br/questao-056-caderno-azul-enem-2025-1o-dia/",
       58: "https://plataformaassaad.com.br/questao-58-caderno-azul-enem-2025-1o-dia/"}

for n, s in S.items():
    novo(f"desc{n}", f"Comentário da questão {n} (prova azul)", DESC.format(s=s), "comentario")
for n, u in ASS.items():
    novo(f"ass{n}", f"Resolução comentada da questão {n} (caderno azul)", u, "comentario")
novo("tm_d1", "Prova de Linguagens e Ciências Humanas do ENEM 2025 com gabarito explicado (Toda Matéria)", TM, "comentario")
novo("obj_d1", "Resolução comentada do 1º dia do ENEM 2025 (Curso Objetivo, PDF)", OBJ, "comentario")
novo("sinal_fechado", "Sinal Fechado (canção)", "https://pt.wikipedia.org/wiki/Sinal_Fechado", "wikipedia")
novo("gripe_esp", "Gripe espanhola", "https://pt.wikipedia.org/wiki/Gripe_espanhola", "wikipedia")
novo("espanha_1gm", "Espanha na Primeira Guerra Mundial", "https://pt.wikipedia.org/wiki/Espanha_na_Primeira_Guerra_Mundial", "wikipedia")
novo("rio_reno", "Rio Reno", "https://pt.wikipedia.org/wiki/Rio_Reno", "wikipedia")
novo("sufragio_direto", "Sufrágio direto (inclui a Lei Saraiva)", "https://pt.wikipedia.org/wiki/Sufr%C3%A1gio_direto", "wikipedia")
novo("gab_saraiva", "Gabinete Saraiva I", "https://pt.wikipedia.org/wiki/Gabinete_Saraiva_I", "wikipedia")
novo("fraude_imperio", "Fraude eleitoral no Império do Brasil", "https://pt.wikipedia.org/wiki/Fraude_eleitoral_no_Imp%C3%A9rio_do_Brasil", "wikipedia")
novo("rio_voador", "Rio atmosférico (\"rios voadores\")", "https://pt.wikipedia.org/wiki/Rio_voador", "wikipedia")
novo("sentimentos_morais", "Teoria dos Sentimentos Morais (Adam Smith)", "https://pt.wikipedia.org/wiki/Teoria_dos_Sentimentos_Morais", "wikipedia")
novo("mao_invisivel", "Mão invisível", "https://pt.wikipedia.org/wiki/M%C3%A3o_invis%C3%ADvel", "wikipedia")


def inepch(h, nivel, nota):
    return f"**Dados do INEP:** habilidade {h} de Ciências Humanas; dificuldade {nivel} (nota equivalente {nota})."


F = {
    "51": mc(
        "A canção **Sinal fechado** (1969), de Paulinho da Viola, é um diálogo entre dois conhecidos que se encontram, cada um num carro, enquanto o **sinal de trânsito está fechado**. Eles trocam frases feitas (\"Olá, como vai?\", \"Quanto tempo...\"), pedem desculpas pela pressa (\"é a alma dos nossos negócios\"), prometem se ligar \"pra semana\" e se esquecem do que tinham a dizer. O sinal abre e eles se despedem: \"Prometo, não esqueço\".\n\nA pergunta: que situação do cotidiano, que continua até hoje, a canção destaca?",
        "O encontro dura só o tempo do sinal vermelho. As pessoas se gostam, mas a pressa da cidade não deixa espaço para conversar de verdade: as promessas de \"a gente se vê\" ficam vazias. A canção mostra a **efemeridade (a curta duração) dos vínculos de afeto** na vida urbana. Resposta **D**.",
        {"A": "A competição não diminui; a pressa (\"pegar meu lugar no futuro\") até sugere o contrário.",
         "B": "Os dois personagens **esquecem** o que tinham a dizer; a memória coletiva não é o tema.",
         "C": "O sinal fecha e abre normalmente; o problema não é o trânsito, é a falta de tempo para as pessoas.",
         "E": "O telefone é citado como forma de contato, não como meio ultrapassado."},
        "Repare no **cenário** (um sinal de trânsito) e no **tempo** que ele dá aos personagens. A forma da canção (frases curtas, interrompidas) imita a pressa.",
        [rec("sinal_fechado", "enunciado"), rec("desc51", "correta", "Descomplica"), rec("tm_d1", "B", "Toda Matéria")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Relações superficiais e pressa na vida urbana"),
         cl(GEO, ORG, "Vida urbana", "Ritmo da cidade e efemeridade dos encontros")],
        "**Objetivo:** interpretar uma canção como registro das relações sociais urbanas.\n\n**O que facilita:** os diálogos curtos e as promessas vazias são reconhecíveis.\n\n**O que dificulta:** C atrai quem lê \"sinal\" só como problema de trânsito.\n\n" + inepch("H20", "fácil", 556),
        "Toque a canção e peça que os alunos reescrevam o diálogo como se fosse hoje, por mensagens de celular. O que muda? O que continua igual?",
        "Pesquisas sobre solidão nas grandes cidades mostram que muita gente se sente sozinha mesmo cercada de pessoas, tema que conversa com a questão 34 desta prova.",
        recp("sinal_fechado"),
        (DESC.format(s=S[51]), TM)),
    "52": mc(
        "O texto explica que a pandemia de gripe do começo do século XX foi chamada de **gripe espanhola**, mas o vírus **não surgiu na Espanha**. Uma hipótese é que a Espanha era **neutra** na Primeira Guerra Mundial e por isso tinha **mais liberdade de imprensa** que os países em guerra.\n\nA pergunta: o que determinou o nome da pandemia?",
        "Os países em guerra **censuravam** as notícias, inclusive sobre a doença, para não abalar a população e as tropas. A Espanha, neutra, publicava livremente. Assim, as notícias da gripe pareciam vir de lá. O nome nasceu do **controle dos relatos vindos dos campos de batalha** (e da imprensa dos países em guerra). Resposta **C**.",
        {"A": "O texto não fala da medicina militar.",
         "B": "Não há relação com desertores nem com punições da Tríplice Aliança.",
         "D": "Não houve uso de armas biológicas; é uma doença natural.",
         "E": "Refugiados não são citados como explicação do nome."},
        "Ligue as pistas: **neutralidade** → **liberdade de imprensa** → o contrário nos outros países, ou seja, **censura**.",
        [rec("gripe_esp", "correta"), rec("espanha_1gm", "dica"), rec("desc52", "analise", "Descomplica"), rec("ass52", "A", "Plataforma Assaad")],
        [cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Primeira Guerra: censura de imprensa e o nome \"gripe espanhola\""),
         cl(HIS, HISC, "Historiografia e fontes históricas", "Como uma denominação histórica se fixa")],
        "**Objetivo:** relacionar um fato (o nome da pandemia) ao contexto da guerra.\n\n**O que facilita:** o texto dá a pista da liberdade de imprensa espanhola.\n\n**O que dificulta:** é preciso deduzir a censura nos outros países, que o texto só sugere.\n\n" + inepch("H21", "mediana", 648),
        "Compare com a covid-19: houve discussão sobre nomes de doenças ligados a países, e a OMS recomenda evitar isso para não gerar preconceito. Peça que os alunos pesquisem essa recomendação.",
        "A covid-19 trouxe de volta o interesse pela gripe espanhola, que no Brasil matou, entre outros, o presidente eleito Rodrigues Alves, em 1919.",
        recp("gripe_esp", "espanha_1gm"),
        (DESC.format(s=S[52]), ASS[52], "https://aprovatotal.com.br/questao-57-prova-amarela-primeiro-dia-enem-2025/")),
    "53": mc(
        "O Texto I diz que, a partir do século IV, com os imperadores cristãos, **o teatro e a dança foram condenados**: quem atuava no circo era impedido de se batizar, e o Concílio de Cartago (398) **excomungou** quem ia ao teatro em dias santos. O Texto II mostra a situação atual da **dança gospel**: ela tem papel de adoração e também de **mercado**, com festivais, aulas e cursos, e grande divulgação nas redes sociais.\n\nA pergunta: que aspectos aparecem, respectivamente, em cada texto?",
        "No Texto I, a dança é proibida por uma **regra religiosa imposta** (dogmatismo). No Texto II, ela é usada para **atrair e engajar os fiéis**, a ponto de criar um mercado. Resposta **E**.",
        {"A": "Há intolerância no Texto I, mas \"segregação social\" não descreve o Texto II.",
         "B": "Nenhum texto fala de eucaristia ou sacramentos como tema da dança.",
         "C": "Transe e progresso intelectual não aparecem.",
         "D": "Não se fala em penitência nem em juramento."},
        "\"Respectivamente\" = a primeira parte vale para o Texto I e a segunda para o Texto II. Teste cada parte separadamente.",
        [rec("desc53", "correta", "Descomplica"), rec("ass53", "analise", "Plataforma Assaad"), rec("tm_d1", "A", "Toda Matéria")],
        [cl(SOC, SOCC, "Cultura, identidade e alteridade", "Dança e religião: da condenação à dança gospel"),
         cl(HIS, HISC, "Grécia e Roma antigas", "Cristianização do Império Romano e condenação de espetáculos")],
        "**Objetivo:** comparar duas atitudes religiosas sobre a dança em tempos diferentes.\n\n**O que facilita:** \"excomungados\" e \"mercado específico\" são pistas fortes.\n\n**O que dificulta:** o vocabulário (\"pantomima\", \"litúrgico\") e o uso de \"respectivamente\".\n\n" + inepch("H4", "mediana", 615),
        "Peça que os alunos pesquisem como diferentes religiões presentes no Brasil (candomblé, igrejas evangélicas, catolicismo) lidam com a dança e o corpo nos rituais.",
        "A música e a dança gospel são um mercado em expansão no Brasil, com festivais e grande presença nas plataformas digitais.",
        recp("desc53"),
        (DESC.format(s=S[53]), ASS[53], TM)),
    "54": mc(
        "O texto, de um geógrafo, critica a ideia de que estaria havendo um \"**êxodo urbano**\" (pessoas deixando as cidades). Ele diz que isso é \"caricatural\": quem sai é a **parte mais reduzida da pirâmide social**, a elite. Ou compra uma **segunda casa** nas bordas das metrópoles, ou se muda para cidades do interior com **emprego estável e renda alta**, reproduzindo lá a vida de metrópole.\n\nA pergunta: que dinâmica socioespacial a crítica evidencia?",
        "O movimento não é de \"todos\": só quem tem dinheiro e emprego garantido (por exemplo, em trabalho remoto) pode sair. É uma migração **seletiva**, restrita a um grupo social. Resposta **E**.",
        {"A": "Quem se muda leva a vida urbana para o interior; não há valorização das tradições rurais.",
         "B": "O texto não fala de redução de plantações.",
         "C": "O comércio não é discutido.",
         "D": "Estradas não são mencionadas."},
        "Quando o texto fala em \"pequena fração da elite\", pense em **seletividade**: o fenômeno atinge só um grupo.",
        [rec("desc54", "correta", "Descomplica"), rec("tm_d1", "A", "Toda Matéria"), rec("obj_d1", "analise", "Curso Objetivo")],
        [cl(GEO, ORG, "Vida urbana", "Falso \"êxodo urbano\": migração seletiva da elite"),
         cl(GEO, "Geografia: conceitos e população (complemento)", "População e demografia", "Migrações e desigualdade de renda")],
        "**Objetivo:** reconhecer o caráter seletivo de um fluxo migratório.\n\n**O que facilita:** o texto repete que se trata de uma pequena parte da elite.\n\n**O que dificulta:** o vocabulário (\"franjas metropolitanas\", \"ilhas urbanas\").\n\n" + inepch("H8", "fácil", 544),
        "Pergunte à turma: quem conhece alguém que se mudou da cidade grande para o interior? Que trabalho essa pessoa faz? Discuta quem pode e quem não pode fazer essa escolha.",
        "Durante a pandemia de covid-19, o trabalho remoto fez parte da classe média alta buscar cidades menores. O texto, de 2021, analisa esse fenômeno.",
        recp("desc54"),
        (DESC.format(s=S[54]), TM)),
    "56": mc(
        "O texto, do *Estadão*, diz que o **Rio Reno** foi por séculos uma rota de navegação confiável na Europa, ajudando a formar grandes indústrias em suas margens. Mas o **nível da água tem diminuído**, o que impede a navegação do fim do verão ao outono. É um exemplo de como a crise climática atinge também os países ricos.\n\nA pergunta: qual é o efeito **econômico** desse problema ambiental?",
        "O transporte por rio é barato para cargas pesadas. Com o rio baixo, os barcos levam menos carga ou não navegam, e as empresas têm de usar **trens e caminhões**, mais caros. Resultado: o **transporte de mercadorias fica mais caro**. Resposta **C**.",
        {"A": "O texto não fala de mineração.",
         "B": "Rio mais baixo não intensifica a pesca.",
         "D": "A agricultura de subsistência não é tema; o Reno serve a indústrias.",
         "E": "\"Sucateamento\" é exagero; a indústria enfrenta custos maiores, mas o texto não diz que ela será destruída."},
        "Ligue a causa (rio baixo) ao uso do rio citado no texto (**navegação**). O efeito econômico vem daí: transporte.",
        [rec("rio_reno", "enunciado"), rec("desc56", "correta", "Descomplica"), rec("ass56", "E", "Plataforma Assaad")],
        [cl(GEO, DOM, "As questões ambientais contemporâneas", "Mudança climática e queda do nível do Reno"),
         cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Logística e custo do transporte fluvial")],
        "**Objetivo:** relacionar um problema ambiental a seu efeito econômico.\n\n**O que facilita:** o texto liga o rio à navegação e às fábricas.\n\n**O que dificulta:** E pode atrair quem exagera o efeito.\n\n" + inepch("H27", "fácil", 551),
        "Compare com o Brasil: em secas recentes na Amazônia, rios ficaram tão baixos que comunidades ficaram isoladas e o transporte de cargas foi afetado. Peça que os alunos comparem os dois casos.",
        "As secas severas na Amazônia em 2023 e 2024 deixaram rios em níveis muito baixos, afetando abastecimento e transporte, um paralelo direto com o caso do Reno.",
        recp("rio_reno", "desc56"),
        (DESC.format(s=S[56]), ASS[56], TM)),
    "57": mc(
        "O texto é de um artigo sobre memória e autobiografia. Virgínia, dos 10 aos 15 anos, acompanhava o pai aos domingos na **Feira de São Cristóvão** (Rio de Janeiro, conhecida pela cultura nordestina). A feira era seu elo com o mundo e com algo que ela ainda não sabia: a **Paraíba** seria, no futuro, sua casa. Dona Didi, a mãe, costurava em casa sob medida, cuidando dos quatro filhos.\n\nA pergunta: o que os itinerários afetivos e socioespaciais do texto apresentam?",
        "O texto liga **pessoas** (pai, mãe, filha) e **lugares** (a feira, a casa, a Paraíba) por meio da **memória**. As histórias da família se conectam e as lembranças estão presas aos lugares. Resposta **A**.",
        {"B": "A costura é feita em casa, de forma artesanal; não há direitos trabalhistas nem indústria.",
         "C": "Não há preconceito linguístico no texto.",
         "D": "Não há fábrica nem operários.",
         "E": "A Paraíba aparece como lugar de afeto e futuro lar, não de segregação."},
        "Palavras como \"elo\", \"íntimo\", \"casa\" e \"lembrança\" indicam o tema: **memória afetiva ligada a lugares**.",
        [rec("desc57", "correta", "Descomplica"), rec("tm_d1", "D", "Toda Matéria"), rec("obj_d1", "analise", "Curso Objetivo")],
        [cl(GEO, "Geografia: conceitos e população (complemento)", "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Lugar como espaço de afeto e memória"),
         cl(GEO, ORG, "Políticas de colonização, migração, imigração e emigração no Brasil nos séculos XIX e XX", "Migração nordestina e a Feira de São Cristóvão")],
        "**Objetivo:** reconhecer o conceito de lugar (espaço vivido) num relato de memória.\n\n**O que facilita:** o tom afetivo do texto.\n\n**O que dificulta:** quase nada; as erradas trazem temas ausentes (fábrica, preconceito).\n\n" + inepch("H26", "fácil", 538),
        "Peça que cada aluno escreva um parágrafo sobre um lugar da infância e o que ele significa. Use os textos para explicar a diferença entre **espaço** e **lugar** na Geografia.",
        "A Feira de São Cristóvão, no Rio, é um dos principais centros da cultura nordestina fora do Nordeste, resultado das migrações do século XX.",
        recp("desc57"),
        (DESC.format(s=S[57]), TM)),
    "58": mc(
        "O texto, do historiador José Murilo de Carvalho, compara dois momentos do Império: em 1872, havia mais de **1 milhão de votantes** (13% da população livre); em 1886, votaram pouco mais de **100 mil** (0,8% da população). Um corte de quase **90%** do eleitorado, enquanto a Europa ampliava o voto. E a República não mudou esse quadro.\n\nA pergunta: o que explica essa queda após a **reforma eleitoral de 1881**?",
        "A reforma de 1881 (a **Lei Saraiva**) criou a eleição direta, mas passou a **exigir que o eleitor soubesse ler e escrever**. Como a imensa maioria da população era analfabeta, quase todos perderam o direito de votar. Resposta **D**.",
        {"A": "As mulheres já não votavam antes de 1881; a restrição de gênero não explica a **queda** entre 1872 e 1886.",
         "B": "Imigrantes eram uma parcela pequena; não explicam um corte de 90%.",
         "C": "Comprovar domicílio não teria efeito tão grande.",
         "E": "A reforma tornou o voto **facultativo**, não obrigatório."},
        "Para explicar uma **mudança** (queda), procure o que **mudou** no período. Restrições que já existiam antes (como a de gênero) não explicam a variação.",
        [rec("sufragio_direto", "correta"), rec("gab_saraiva", "enunciado"), rec("desc58", "analise", "Descomplica"), rec("ass58", "A", "Plataforma Assaad")],
        [cl(HIS, ORG, "Grupos sociais em conflito no Brasil imperial e a construção da nação", "Lei Saraiva (1881): exclusão dos analfabetos do voto"),
         cl(HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Cidadania política restrita no Império e na Primeira República")],
        "**Objetivo:** explicar a redução do eleitorado pela reforma eleitoral de 1881.\n\n**O que facilita:** é um conteúdo clássico de História do Brasil.\n\n**O que dificulta:** A atrai quem pensa em exclusões em geral, sem notar que a pergunta é sobre a **variação**.\n\n" + inepch("H9", "fácil", 572),
        "Monte com a turma uma linha do tempo do direito de voto no Brasil: 1881 (analfabetos excluídos), 1932 (mulheres), 1985 (analfabetos de volta, com voto facultativo), 1988 (voto facultativo aos 16 anos).",
        "Os analfabetos só voltaram a votar em 1985. Ainda hoje, o analfabetismo atinge milhões de brasileiros adultos, sobretudo idosos e moradores do Nordeste.",
        recp("sufragio_direto", "gab_saraiva", "fraude_imperio"),
        (DESC.format(s=S[58]), ASS[58], TM)),
    "59": mc(
        "O texto, de um jornal da Bahia, diz que em agosto de 2021, por **falta de chuvas**, as hidrelétricas produziram só cerca de 50% da energia do país, e as fontes eólica, solar e térmica bateram recorde. Um professor da UFBA explica: a **Floresta Amazônica** é uma grande fornecedora de água para a atmosfera; \"se você diminui a floresta, diminui a quantidade de água que vai para a atmosfera\".\n\nA pergunta: a dificuldade na produção de energia é causada pela alteração de quê?",
        "A floresta amazônica devolve muita água ao ar pela transpiração das árvores; ventos levam essa umidade para outras regiões (os chamados \"**rios voadores**\"), onde vira chuva e enche os reservatórios das hidrelétricas. Desmatar a floresta é **alterar a paisagem num local estratégico** para o ciclo da água. Resposta **B**.",
        {"A": "Não se trata de mudar pesquisas meteorológicas.",
         "C": "A demanda industrial não é apontada como causa.",
         "D": "Acordos climáticos não são citados.",
         "E": "A geologia (rochas, relevo) não muda com o desmatamento."},
        "Traduza a fala do especialista: \"diminuir a floresta\" = **mudar a paisagem**. E a Amazônia é **estratégica** porque fornece água para o país.",
        [rec("rio_voador", "correta"), rec("desc59", "analise", "Descomplica"), rec("tm_d1", "E", "Toda Matéria")],
        [cl(GEO, DOM, "As questões ambientais contemporâneas", "Desmatamento da Amazônia, rios voadores e crise hídrica"),
         cl(GEO, "Geografia: conceitos e população (complemento)", "Fontes de energia e matriz energética", "Dependência das hidrelétricas e chuvas")],
        "**Objetivo:** relacionar desmatamento, ciclo da água e produção de energia.\n\n**O que facilita:** a fala do professor explica a relação.\n\n**O que dificulta:** a palavra \"paisagem\" na alternativa correta é genérica, e o aluno precisa traduzir \"diminuir a floresta\" para esse conceito.\n\n" + inepch("H26", "difícil", 657),
        "Desenhe no quadro o caminho da água: oceano → Amazônia → transpiração → ventos → chuva no Centro-Sul → reservatórios → energia. Depois peça que os alunos expliquem onde o desmatamento interrompe o ciclo.",
        "A crise hídrica de 2021 encareceu a conta de luz no Brasil, com bandeira tarifária especial. A expansão das energias solar e eólica ajudou a reduzir a dependência das chuvas.",
        recp("rio_voador"),
        (DESC.format(s=S[59]), TM)),
    "60": mc(
        "O texto, do economista Paul Collier, diz que **Adam Smith** via o açougueiro e o padeiro não só como pessoas buscando dinheiro, mas como **pessoas moralmente motivadas** dentro de uma sociedade. Para Smith, a base da moral era a **empatia e o julgamento**: a diferença entre o que queremos fazer e o que sentimos que **devemos** fazer.\n\nA pergunta: no capitalismo descrito, o lucro aparece associado a quê?",
        "O texto mostra um Smith diferente da caricatura do \"egoísmo puro\": quem faz negócios também tem **senso de dever** em relação aos outros. O lucro anda junto com a **percepção de responsabilidade ética**. Resposta **D**.",
        {"A": "Poder político não aparece no texto.",
         "B": "Satisfação subjetiva é \"o que queremos fazer\"; o texto destaca justamente o que \"**devemos** fazer\".",
         "C": "Monopólio não é citado; o texto fala de pequenos comerciantes.",
         "E": "Reconhecimento público não é mencionado."},
        "A última frase opõe **querer** e **dever**. A alternativa certa fica do lado do dever.",
        [rec("sentimentos_morais", "correta"), rec("mao_invisivel", "B"), rec("desc60", "analise", "Descomplica")],
        [cl(FIL, FILC, "Ética e moral", "Adam Smith: empatia, julgamento moral e mercado"),
         cl(FIL, FILC, "Filosofia moderna", "Teoria dos sentimentos morais")],
        "**Objetivo:** interpretar a relação entre moral e economia em Adam Smith.\n\n**O que facilita:** a frase final do texto.\n\n**O que dificulta:** a imagem popular de Smith como defensor do egoísmo puro, que leva a B.\n\n" + inepch("H23", "difícil", 672),
        "Apresente a frase famosa de Smith sobre o açougueiro e o padeiro (do livro *A riqueza das nações*) e contraste com o texto da questão. Discuta: Smith é contraditório ou foi mal lido?",
        "Discussões sobre responsabilidade social e ambiental das empresas retomam a pergunta do texto: lucro e ética podem andar juntos?",
        recp("sentimentos_morais", "mao_invisivel"),
        (DESC.format(s=S[60]), TM)),
}

salvar(PROVA, F)

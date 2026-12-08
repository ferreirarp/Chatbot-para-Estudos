#!/usr/bin/env python3
"""ENEM 2020, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 6 a 15."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_regular_D1_CD1"
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
LIT = "Estudo do texto literário"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
OUT = "relações entre literatura, outras artes e outros saberes"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
ARV = "Produção e recepção de textos artísticos"
PC = "Estudo das práticas corporais"
DIG = "Estudo dos gêneros digitais"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2020/primeiro-dia/{s}/"

SLUG = {
    6: "os-processos-de-interacao-comunicativa-preveem-presenca-ativa-de-multiplos",
    7: "frase-titulo-filme-reproduz-uma-variedade-linguistica-recorrente-na-fala-de",
    8: "na-pratica-artistica-mencionada-no-texto-o-corpo-assume-papel-de-destaque-ao-articular-diferentes",
    9: "leitura-texto-permite-ao-leitor-entrar-em-contato-com",
    10: "aspas-sinalizam-expressoes-metaforicas-empregadas-intencionalmente-pelo-autor-texto-para",
    11: "no-trecho-o-narrador-mobiliza-recursos-de-linguagem-que-geram-uma-expressividade-centrada-na",
    12: "ao-situar-composicao-no-panorama-cultural-brasileiro-o",
    13: "inter-relacao-entre-tecnologia-e-sociedade-tem-estimulado-criacao-de-aplicativos",
    14: "provocacao-desse-grupo-gera-um-debate-em-torno-de-obra-de-arte-peloa",
    15: "o-esporte-e-uma-manifestacao-cultural-na-qual-se-estabeleccem-situacoes-sociais",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
# páginas da Plataforma Assaad que a busca associou a cada questão
ASS = {7: "https://plataformaassaad.com.br/?p=11586", 8: "https://plataformaassaad.com.br/?p=11593",
       9: "https://plataformaassaad.com.br/?p=11598", 13: "https://plataformaassaad.com.br/?p=11989",
       14: "https://plataformaassaad.com.br/questao-14-caderno-azul-do-enem-2020/",
       15: "https://plataformaassaad.com.br/?p=11998"}
for k, u in ASS.items():
    novo(f"ass{k}", f"Questão {k}: resolução comentada (Plataforma Assaad)", u, "comentario")
AGATHA14 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/artes/arte-contemporanea/03-enem-2020-a-provocacao-desse-grupo-gera-um-debate-em-torno-da-obra-de-arte-pelo-a.php"
novo("agatha14", "Questão 14: resolução comentada (Projeto Agatha Edu)", AGATHA14, "comentario")
MARTA = "https://www.correiobraziliense.com.br/euestudante/enem/2021/01/4901341-jogadora-marta-responde-critica-de-bolsonaro--sobre-questao-do-enem.html"
novo("marta", "Jogadora Marta responde crítica de Bolsonaro sobre questão do Enem (Correio Braziliense)", MARTA, "artigo")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + ((ASS[k],) if k in ASS else ()) + tuple(extra)


F = {
    "6": mc(
        "Em *Itinerário de Pasárgada*, Manuel Bandeira conta como nasceu o poema \"Vou-me embora pra Pasárgada\": viu o nome Pasárgada aos dezesseis anos num autor grego; mais de vinte anos depois, num momento de desânimo, \"saltou\" o verso \"Vou-me embora pra Pasárgada!\"; tentou escrever o poema e fracassou; anos depois, ele \"saiu sem esforço\". E diz que no poema vê toda a sua vida.\n\nA pergunta: qual é a função da linguagem predominante no fragmento?",
        "O texto é um **poeta falando sobre o próprio poema**: de onde veio o nome, como surgiu o primeiro verso, a primeira tentativa que fracassou, a versão final. Quando o texto tem como assunto o próprio código ou o processo de criação de um texto, a função é a **metalinguística**. Resposta **C**.",
        {"A": "Há sentimentos (desânimo, tédio), mas eles servem para explicar como o poema nasceu. O foco não é expor emoções, e sim contar a criação do poema.",
         "B": "A origem do nome aparece, mas é só uma parte. O texto vai além de informar: comenta o processo de escrita.",
         "D": "A função poética se concentra na forma da própria mensagem (ritmo, sonoridade). Este fragmento é prosa explicativa, não um poema trabalhado esteticamente.",
         "E": "Bandeira não tenta convencer o leitor de nada; e a dificuldade de compor é só uma etapa do relato."},
        "Pergunta-chave das funções da linguagem: **o texto fala de quê?** Se fala da própria linguagem ou de como um texto foi feito, é metalinguagem.",
        [rec("desc6", "correta", "Descomplica")],
        [cl(LP, FUN, "Funções da linguagem", "Função metalinguística: o poeta comenta a criação do próprio poema"),
         cl(LP, LIT, REP, "Itinerário de Pasárgada: gênese de um poema de Manuel Bandeira")],
        "**Objetivo:** identificar a função da linguagem predominante num texto em que várias funções aparecem.\n\n**O que facilita:** o texto inteiro gira em torno do nascimento de um poema.\n\n**O que dificulta:** há marcas de emoção (A) e de informação (B); é preciso escolher a **predominante**.\n\n**Dados do INEP:** habilidade H19 de Linguagens; dificuldade difícil (nota equivalente 636).",
        "Leia o poema \"Vou-me embora pra Pasárgada\" e depois o trecho do *Itinerário*. Peça que a turma diga qual dos dois é poesia e qual é metalinguagem, e por quê.",
        "Escritores e músicos que explicam como criaram uma obra (em podcasts, entrevistas ou vídeos) usam a mesma função metalinguística.",
        recp("desc6"),
        fontes(6)),
    "7": mc(
        "O cartaz do filme de Anna Muylaert, com Regina Casé, tem o título **\"Que horas ela volta?\"**.\n\nA pergunta: a frase reproduz uma variedade linguística comum na fala de muitos brasileiros. Essa estrutura se caracteriza pelo quê?",
        "O verbo *voltar* pede a preposição **a** para indicar o momento: na norma-padrão, diz-se \"**A** que horas ela volta?\". Na fala do dia a dia, essa preposição costuma sumir. O título mostra o **apagamento de uma preposição**. Resposta **E**.",
        {"A": "A marcação temporal (\"que horas\") existe, mas ela também apareceria na forma padrão. O traço da variedade não é a marcação, e sim a falta da preposição.",
         "B": "O referente de \"ela\" é uma pessoa (no filme, a mãe); o pronome não é o traço típico da fala popular aqui.",
         "C": "A forma interrogativa também existe na norma-padrão (\"A que horas ela volta?\"); não caracteriza a variedade.",
         "D": "\"Voltar\" é verbo de ação, mas isso vale para as duas formas; não é o que diferencia a fala informal."},
        "Compare a frase com a versão \"de livro\". O que **muda** entre as duas é o traço da variedade linguística.",
        [rec("desc7", "correta", "Descomplica"), rec("ass7", "C", "Plataforma Assaad")],
        [cl(LP, ASP, REG, "Variação linguística: queda da preposição em \"Que horas ela volta?\""),
         cl(LP, GRA, "Concordância, regência e colocação", "Regência de voltar com expressão de tempo (a que horas)")],
        "**Objetivo:** reconhecer um traço de variedade linguística em frase de uso comum.\n\n**O que facilita:** a forma padrão (\"A que horas\") é conhecida de muitos alunos.\n\n**O que dificulta:** como a frase soa natural, o aluno pode não perceber que falta algo e escolher um traço que vale também para a forma padrão (A, C, D).\n\n**Dados do INEP:** habilidade H25 de Linguagens; dificuldade difícil (nota equivalente 624).",
        "Peça que os alunos escrevam cinco perguntas que fazem no dia a dia e verifiquem se alguma \"perdeu\" a preposição (\"Que dia você chega?\", \"Que horas começa?\").",
        "O filme (2015) discute a relação entre patroas e trabalhadoras domésticas; a PEC das Domésticas (2013) e a Lei Complementar 150/2015 ampliaram os direitos dessa categoria.",
        recp("desc7", "ass7"),
        fontes(7)),
    "8": mc(
        "O texto apresenta o **Slam do Corpo**, encontro de poesia para surdos e ouvintes criado em São Paulo em 2014 pelo grupo Corposinalizante. *Slam* é a \"poesia falada nos ritmos das palavras e da cidade\". Nos saraus, poemas em Libras e em português se encontram: três minutos, um microfone, sem figurino nem música. \"O que vale é modular a voz e o corpo\", num trabalho de tornar a palavra \"**visível**\" e emocionar a plateia.\n\nA pergunta: o corpo articula diferentes linguagens com qual intuito?",
        "No slam, o ritmo é essencial, e na Libras a poesia é feita com o corpo. O texto diz que o desafio é \"modular a voz e o corpo\" para tornar a palavra \"visível\". O corpo serve para **imprimir ritmo e visibilidade à expressão poética**. Resposta **A**.",
        {"B": "O espaço do slam (a roda, o microfone) já existe; o texto não diz que o corpo o redefine.",
         "C": "Os poemas são de autoria própria, mas isso é regra do evento, não a função do corpo.",
         "D": "Não se trata de traduzir: a poesia em Libras é criada na própria língua de sinais, e o evento junta as duas línguas.",
         "E": "O evento é para surdos **e** ouvintes; restringir às performances de surdos deixa de fora metade da proposta."},
        "Procure no texto o que o corpo **faz**: aqui, \"modular a voz e o corpo\" e \"tornar a palavra visível\".",
        [rec("desc8", "correta", "Descomplica"), rec("ass8", "C", "Plataforma Assaad")],
        [cl(EF, PC, "o corpo e a expressão artística e cultural", "Slam do Corpo: poesia em Libras e português"),
         cl(ART, ARV, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Poesia performática para surdos e ouvintes")],
        "**Objetivo:** reconhecer o papel do corpo numa prática artística que mistura linguagens.\n\n**O que facilita:** a expressão \"tornar a palavra visível\".\n\n**O que dificulta:** as alternativas C, D e E falam de Libras e surdos, assunto que salta aos olhos; a resposta pede o efeito na **poesia**. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H14 de Linguagens; dificuldade dificílima (nota equivalente 700).",
        "Mostre um vídeo de slam em Libras disponível nas redes do grupo e peça que a turma observe como o ritmo aparece no corpo, sem som.",
        "Os campeonatos de slam (como o Slam BR) cresceram no Brasil; a Libras é reconhecida como meio legal de comunicação desde a Lei 10.436/2002.",
        recp("desc8", "ass8"),
        fontes(8)),
    "9": mc(
        "O texto explica a origem de duas expressões populares. \"**Cabra da peste**\", repetida no Nordeste, remontaria ao século 16: \"cabra\" era como os navegadores portugueses chamavam os indígenas, e \"peste\" se ligaria à resistência (ou ao diabo); hoje designa alguém corajoso ou insolente. Já \"**nhe-nhe-nhém**\" (conversa interminável, resmungo) vem do tupi-guarani, em que *nhém* significa \"falar\".\n\nA pergunta: a leitura do texto permite entrar em contato com o quê?",
        "O texto recolhe expressões do português falado no Brasil e conta a origem e o uso de cada uma, como num catálogo. Isso é mostrar **registros do inventário do português brasileiro** (o conjunto de palavras e expressões que formam a língua). Resposta **A**.",
        {"B": "O texto não explica **por que** existem variedades no país; apenas conta a história de duas expressões.",
         "C": "\"Nhe-nhe-nhém\" vem do tupi e é usado no país inteiro; o texto não trata da fala nordestina como influência sobre a língua.",
         "D": "As expressões não são de um grupo social específico: são populares e circulam amplamente.",
         "E": "É a armadilha. O texto cita mudanças de sentido, mas o foco é apresentar as expressões e sua origem, não estudar a mudança da língua."},
        "Pergunte-se qual é o **gênero** do texto: ele explica a origem de palavras, como um pequeno dicionário. Isso é um registro do vocabulário.",
        [rec("desc9", "correta", "Descomplica"), rec("ass9", "E", "Plataforma Assaad")],
        [cl(LP, ASP, REG, "Seleção lexical: expressões populares e sua origem (tupi, português colonial)"),
         cl(LP, GRA, "Semântica e sentido das palavras", "Expressões idiomáticas: cabra da peste e nhe-nhe-nhém")],
        "**Objetivo:** reconhecer o que um texto de divulgação sobre expressões populares mostra a respeito da língua.\n\n**O que facilita:** o texto é curto e claro.\n\n**O que dificulta:** as alternativas usam termos técnicos de variação e mudança linguística que parecem certos à primeira vista. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H20 de Linguagens; dificuldade dificílima (nota equivalente 707).",
        "Peça que cada aluno traga uma expressão popular da família ou da região e pesquise sua origem. Monte com a turma um pequeno \"inventário\" da sala.",
        "Dicionários como o Houaiss e a Academia Brasileira de Letras incluem novas palavras e expressões a cada edição; o VOLP é atualizado periodicamente.",
        recp("desc9", "ass9"),
        fontes(9)),
    "10": mc(
        "A reportagem \"O ouro do século 21\" apresenta os 17 metais chamados **terras-raras** (cério, lutécio, neodímio...). Eles são chamados por muitos de \"**ouro do século 21**\", \"**elementos do futuro**\" ou \"**vitaminas da indústria**\" e estão em lâmpadas, telas, celulares, carros elétricos e turbinas eólicas. O Brasil tem a segunda maior reserva do mundo, parou de explorá-los em 2002 e pensa em retomar.\n\nA pergunta: as aspas marcam metáforas usadas pelo autor para quê?",
        "\"Ouro\" sugere riqueza, \"futuro\" sugere importância crescente e \"vitaminas\" sugere algo essencial para a indústria funcionar. As três metáforas servem para **atribuir maior valor aos metais**, objeto da reportagem. Resposta **C**.",
        {"A": "Não há ironia: o texto realmente defende a importância dos metais.",
         "B": "As expressões são apelidos usados \"por muitos\", não citações de especialistas identificados.",
         "D": "As metáforas não explicam o que são terras-raras; elas valorizam esses metais.",
         "E": "\"Vitaminas\" vem da biologia, mas \"ouro\" e \"futuro\" não são termos de outra ciência; o objetivo não é marcar empréstimo de vocabulário."},
        "Ao ver metáforas entre aspas, pergunte: **que qualidade** cada uma atribui ao objeto? Se todas elogiam, o objetivo é valorizar.",
        [rec("desc10", "correta", "Descomplica")],
        [cl(LP, GRA, "Semântica e sentido das palavras", "Metáforas entre aspas que valorizam as terras-raras"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Recursos de valorização do tema em reportagem")],
        "**Objetivo:** reconhecer o efeito de sentido de metáforas destacadas por aspas.\n\n**O que facilita:** as três expressões apontam na mesma direção (valor).\n\n**O que dificulta:** o uso de aspas é associado a citação (B) ou ironia (A), o que confunde.\n\n**Dados do INEP:** habilidade H23 de Linguagens; dificuldade difícil (nota equivalente 677).",
        "Liste com a turma os usos das aspas (citação, ironia, destaque, palavra estrangeira) e classifique os três exemplos do texto.",
        "As terras-raras são disputadas na transição energética (ímãs de motores elétricos e turbinas eólicas); a China domina o refino e o Brasil discute ampliar a exploração das suas reservas.",
        recp("desc10"),
        fontes(10)),
    "11": mc(
        "No trecho de *Canaã*, de Graça Aranha, a personagem Maria, com a \"imaginação perturbada\", sente a natureza agitar-se para sufocá-la: as sombras aumentam, nuvens rolam para o abismo, os seres parecem monstros, as montanhas sobem ameaçadoras, os caminhos viram serpentes, as árvores choram \"como carpideiras\", os pássaros gemem agouros. Ela quer fugir, mas o corpo cansado não obedece.\n\nA pergunta: os recursos de linguagem geram uma expressividade centrada na percepção de quê?",
        "A paisagem é descrita pelos olhos de Maria: o medo e a angústia dela fazem a natureza parecer monstruosa (personificação: árvores que choram, caminhos que viram serpentes). O estado emocional da personagem e a paisagem se misturam. É a **confluência entre o estado emocional da personagem e a configuração da paisagem**. Resposta **B**.",
        {"A": "A natureza parece opressiva, mas Maria não consegue fugir; o trecho não fala em desejo de libertação, e sim em medo e prostração.",
         "C": "O texto não compara o mundo natural com a fragilidade humana em geral; a natureza assustadora é a percepção de Maria.",
         "D": "Há imagens de morte (carpideiras, agouros), mas o trecho não reflete sobre o sentido da vida.",
         "E": "A instabilidade psicológica existe, mas a realidade não é hostil em si: é a mente de Maria que a vê assim. A alternativa separa o que o texto une."},
        "A frase de abertura (\"Na sua imaginação perturbada sentia...\") avisa que tudo o que vem depois é **visto pela personagem**.",
        [rec("desc11", "correta", "Descomplica")],
        [cl(LP, LIT, REP, "Canaã: paisagem que espelha o estado emocional da personagem"),
         cl(LP, GRA, "Semântica e sentido das palavras", "Personificação e comparação na descrição da natureza")],
        "**Objetivo:** reconhecer a relação entre recursos expressivos e a construção do ponto de vista num romance.\n\n**O que facilita:** a primeira frase marca que a natureza é vista pela \"imaginação perturbada\".\n\n**O que dificulta:** E parece certa por falar de instabilidade psicológica; o detalhe \"realidade hostil\" a derruba.\n\n**Dados do INEP:** habilidade H16 de Linguagens; dificuldade mediana (nota equivalente 611).\n\n**Fontes:** só encontramos a resolução da Descomplica para esta questão; o gabarito oficial confirma a letra B.",
        "Peça que os alunos descrevam o mesmo lugar (a escola à noite) duas vezes: com alegria e com medo. Compare como os verbos e adjetivos mudam.",
        "*Canaã* (1902) trata da imigração alemã no Espírito Santo; a imigração e a integração de estrangeiros seguem em debate no Brasil.",
        recp("desc11"),
        fontes(11)),
    "12": mc(
        "O Texto I é o início de \"Águas de março\", de Tom Jobim (\"É pau, é pedra, é o fim do caminho...\"). No Texto II, Arthur Nestrovski diz que \"nada vem do nada\": a canção tem duas fontes conhecidas, o poema \"O caçador de esmeraldas\", do parnasiano **Olavo Bilac** (\"Foi em março, ao findar da chuva...\"), e um **ponto de macumba** gravado por J. B. Carvalho (\"É pau, é pedra, é seixo miúdo...\"). Combinar as duas já seria bom, mas a canção vai além e recompõe o mundo.\n\nA pergunta: ao situar a composição no panorama cultural brasileiro, o Texto II destaca o quê?",
        "Nestrovski mostra que a canção conversa com uma fonte **erudita** (poesia parnasiana) e uma **popular e religiosa** (ponto de macumba). Ou seja, destaca o **diálogo que a letra estabelece com diferentes tradições da cultura nacional**. Resposta **A**.",
        {"B": "O texto não diz que Jobim transformou o erudito em popular; ele combina as duas fontes e cria algo novo.",
         "C": "O texto até elogia a criação, mas o foco é que \"nada vem do nada\": a canção se apoia em tradições anteriores.",
         "D": "O crítico não relativiza a originalidade; ele diz que a canção vai \"muito além\" das fontes.",
         "E": "Bilac e o ponto gravado com sucesso eram conhecidos; o texto não fala em resgatar obras esquecidas."},
        "Quando um texto aponta **as fontes** de uma obra, a questão costuma tratar de intertextualidade e diálogo entre tradições.",
        [rec("desc12", "correta", "Descomplica")],
        [cl(LP, LIT, OUT, "Águas de março: diálogo com Bilac e com um ponto de macumba"),
         cl(LP, FUN, "Intertextualidade", "Fontes erudita e popular de uma canção")],
        "**Objetivo:** reconhecer a relação intertextual apontada por um texto crítico.\n\n**O que facilita:** o texto nomeia claramente as duas fontes.\n\n**O que dificulta:** B e D usam palavras do campo (erudito, originalidade) que parecem plausíveis.\n\n**Dados do INEP:** habilidade H20 de Linguagens; dificuldade difícil (nota equivalente 663).",
        "Ouça \"Águas de março\" com a turma e leia os versos de Bilac e do ponto. Peça que os alunos marquem o que cada fonte \"emprestou\" à canção.",
        "\"Águas de março\" foi eleita em enquete da Folha de S.Paulo (2001) a maior canção brasileira; a valorização das religiões de matriz africana segue ligada ao combate à intolerância religiosa.",
        recp("desc12"),
        fontes(12)),
    "13": mc(
        "O texto da revista do IBGE conta que é difícil reunir amigos para jogar bola. Por isso surgiram **aplicativos** que reúnem times e reservam espaços: neles é possível organizar uma partida, se inscrever num jogo, alugar quadras e convidar jogadores. Há dois tipos de usuário: quem gerencia o próprio grupo e quem procura partidas perto de onde está (por exemplo, quem está de passagem na cidade).\n\nA pergunta: a relação entre tecnologia e sociedade aparece no desenvolvimento de aplicativos para quê?",
        "Todas as funções descritas (convidar amigos, ver quem confirmou, achar partidas por perto) servem para **juntar pessoas** que querem jogar. É a **formação de grupos em comunidades virtuais para a prática esportiva**. Resposta **E**.",
        {"A": "O aplicativo organiza peladas entre amigos e desconhecidos, não eventos de competição esportiva.",
         "B": "O usuário \"de passagem\" é um viajante, mas o aplicativo não agenda viagens.",
         "C": "O texto não fala em mapear interesses dos praticantes (coleta de dados).",
         "D": "O problema apontado é reunir pessoas, não a falta de espaços."},
        "Leia a frase de abertura: o problema é \"reunir os amigos\". A solução do aplicativo responde a esse problema.",
        [rec("desc13", "correta", "Descomplica"), rec("ass13", "C", "Plataforma Assaad")],
        [cl(LP, DIG, "a função social das novas tecnologias", "Aplicativos que reúnem grupos para jogar futebol"),
         cl(EF, PC, "possibilidades de vivência crítica e emancipada do lazer", "Futebol amador organizado por comunidades virtuais")],
        "**Objetivo:** reconhecer a função social de uma tecnologia descrita num texto informativo.\n\n**O que facilita:** o texto é direto e repete a ideia de reunir pessoas.\n\n**O que dificulta:** pouco; as alternativas erradas trazem elementos que o texto não menciona.\n\n**Dados do INEP:** habilidade H28 de Linguagens; dificuldade fácil (nota equivalente 529).",
        "Peça que a turma liste aplicativos que usa para combinar atividades em grupo (esporte, estudo, festas) e discuta o que mudou em relação a combinar pessoalmente.",
        "Aplicativos e grupos de mensagens para organizar peladas, corridas e treinos em grupo se popularizaram; o mesmo vale para reservas de quadras online.",
        recp("desc13", "ass13"),
        fontes(13)),
    "14": mc(
        "O Texto I é a obra *Mother and Child* (1993), de **Damien Hirst**: uma vaca e um bezerro cortados ao meio, conservados em formol dentro de caixas de vidro. O Texto II apresenta o grupo **Jovens Artistas Britânicos** (YBAs), surgido no fim dos anos 1980, com fotografias, instalações, pinturas e carcaças desmembradas. Eles chamaram a atenção por usar **materiais incomuns** (esterco de elefante, sangue, legumes), que expressavam os detritos da vida, o niilismo e um humor mordaz.\n\nA pergunta: a provocação desse grupo gera um debate em torno da obra de arte por quê?",
        "O que provoca o público é o **material** (animais reais, sangue, esterco) e as formas novas que ele assume (instalações, carcaças). A obra vira um objeto construído com coisas que ninguém esperava ver num museu. O debate nasce do **frutífero arsenal de materiais e formas que se relacionam com os objetos construídos**. Resposta **B**.",
        {"A": "O texto fala de \"atmosfera de niilismo\", o que atrai para esta alternativa; mas a provocação apontada vem dos materiais, e a alternativa generaliza para uma recusa de todos os valores da história moderna.",
         "C": "A recessão aparece só como marcador de tempo (\"no final do período da recessão\"), não como causa do debate.",
         "D": "O texto não discute a influência do grupo sobre estilos dos anos 1990.",
         "E": "O uso de detritos tinha sentido estético e filosófico, não de consciência ambiental ou de mercado sustentável."},
        "Em questões de arte contemporânea, olhe para o **material** da obra: muitas vezes é ele que provoca o debate.",
        [rec("desc14", "correta", "Descomplica"), rec("agatha14", "correta", "Projeto Agatha Edu"), rec("ass14", "C", "Plataforma Assaad")],
        [cl(ART, ARV, "Artes Visuais", "Damien Hirst e os Young British Artists: materiais incomuns"),
         cl(ART, ARV, "Conteúdos estruturantes das linguagens artísticas", "Instalação e materiais orgânicos na arte contemporânea")],
        "**Objetivo:** reconhecer o que torna provocadora a produção de um grupo de arte contemporânea.\n\n**O que facilita:** o texto destaca os \"materiais incomuns\".\n\n**O que dificulta:** a redação da alternativa B é pouco clara, e A usa o termo \"niilismo\" do texto. Pela nota do INEP, foi a questão mais difícil do 1º dia.\n\n**Dados do INEP:** habilidade H12 de Linguagens; dificuldade classificada como impossível (nota equivalente 797).",
        "Mostre imagens de obras de Hirst e de *Fonte*, de Duchamp. Pergunte: por que o material escolhido faz as pessoas perguntarem \"isso é arte?\".",
        "Obras de arte contemporânea com materiais inusitados (como a banana colada na parede de Maurizio Cattelan, vendida em leilão) continuam provocando o mesmo debate.",
        recp("desc14", "agatha14", "ass14"),
        fontes(14, AGATHA14)),
    "15": mc(
        "O texto diz que o esforço para competir em alto nível é o mesmo para homens e mulheres, mas as mulheres costumam ganhar menos. No tênis, os grandes torneios pagam prêmios iguais; no **futebol**, a desigualdade \"atinge seu ápice\". O infográfico \"Quanto vale o gol?\" compara: **Marta** (eleita cinco vezes a melhor do mundo) ganhava US$ 400 mil por ano e tinha 103 gols pela seleção (cerca de US$ 3,9 mil por gol); **Neymar** ganhava US$ 14,5 milhões e tinha 50 gols (US$ 290 mil por gol).\n\nA pergunta: considerando o texto, o futebol é uma modalidade que faz o quê?",
        "O texto mostra que, no Brasil, o futebol é visto como coisa de homem, e isso aparece no dinheiro: Neymar ganha cerca de 36 vezes mais que Marta (14,5 milhões ÷ 400 mil ≈ 36), mesmo com metade dos gols. O futebol **se caracteriza por uma identidade masculina no Brasil, conferindo maior remuneração aos jogadores**. Resposta **B**.",
        {"A": "O texto diz o oposto: o tênis é equânime e o futebol é o ápice da desigualdade.",
         "C": "O texto afirma que o suor é o mesmo para os dois, mas o pagamento não; a remuneração não é proporcional ao esforço.",
         "D": "Marta tem mais gols, mas ganha muito menos; não há remuneração mais alta para as jogadoras.",
         "E": "O próprio infográfico mostra a diferença de valorização; jogadores e jogadoras não têm a mesma visibilidade."},
        "Em textos com infográfico, faça uma conta rápida com os números (salário ÷ salário) para ver o tamanho da diferença.",
        [rec("desc15", "correta", "Descomplica"), rec("ass15", "E", "Plataforma Assaad"), rec("marta", "analise", "Correio Braziliense")],
        [cl(EF, PC, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Desigualdade salarial de gênero no futebol (Marta × Neymar)"),
         cl(EF, PC, "o esporte", "Futebol como prática cultural marcada pela identidade masculina")],
        "**Objetivo:** relacionar dados de um infográfico a relações sociais de gênero no esporte.\n\n**O que facilita:** os números são muito desiguais e o texto diz que a desigualdade \"atinge seu ápice\" no futebol.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n**Repercussão:** a questão foi criticada pelo então presidente Jair Bolsonaro, e Marta respondeu nas redes sociais, segundo o Correio Braziliense.\n\n**Dados do INEP:** habilidade H9 de Linguagens; dificuldade facílima (nota equivalente 456).",
        "Calcule com a turma quanto vale cada gol (salário ÷ gols) e quantas vezes o de Neymar é maior (290 ÷ 3,9 ≈ 74). Depois discuta por que isso acontece.",
        "A Copa do Mundo feminina de 2027 será no Brasil; a CBF passou a pagar diárias e premiações iguais às seleções masculina e feminina em 2020.",
        recp("desc15", "ass15", "marta"),
        fontes(15, MARTA)),
}

salvar(PROVA, F)

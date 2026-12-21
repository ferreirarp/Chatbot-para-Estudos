#!/usr/bin/env python3
"""Comentários das propostas de redação do ENEM 1998 a 2006 (9 propostas, todas regulares), no formato de
docs/redacao.md, seção 5.

Grava data/redacao/comentarios/<id>.json com revisado: false. Depois rode:
    python3 scripts/redacao/empacotar.py
Todas as URLs abaixo apareceram em resultados de busca (WebSearch, 18-19/12/2026).
As propostas foram liberadas pela sessão de correção em docs/status/correcao.md (18-19/12/2026).
"""
import json
from pathlib import Path

DEST = Path(__file__).resolve().parents[2] / "data" / "redacao" / "comentarios"

# Fontes (todas vistas em resultado de busca)
CF = ("BRASIL. Constituição da República Federativa do Brasil de 1988. Texto no portal do Tribunal Superior Eleitoral.",
      "https://www.tse.jus.br/legislacao/codigo-eleitoral/constituicao-federal")
FICHA = ("BRASIL. Lei Complementar nº 135, de 4 de junho de 2010 (Lei da Ficha Limpa). Presidência da República.",
         "https://planalto.gov.br/ccivil_03/leis/lcp/lcp135.htm")
DESARM = ("BRASIL. Lei nº 10.826, de 22 de dezembro de 2003 (Estatuto do Desarmamento), texto compilado. Presidência da República.",
          "https://www.planalto.gov.br/ccivil_03/leis/2003/l10.826compilado.htm")
MARCO = ("BRASIL. Lei nº 12.965, de 23 de abril de 2014 (Marco Civil da Internet). Presidência da República.",
         "https://planalto.gov.br/ccivil_03/_Ato2011-2014/2014/Lei/L12965.htm")
ECA = ("BRASIL. Lei nº 8.069, de 13 de julho de 1990 (Estatuto da Criança e do Adolescente). Presidência da República.",
       "https://www.planalto.gov.br/ccivil_03/leis/l8069.htm")
LIVRO = ("BRASIL. Lei nº 10.753, de 30 de outubro de 2003 (Política Nacional do Livro). Presidência da República.",
         "https://www.planalto.gov.br/ccivil_03/leis/2003/l10.753.htm")
PNMA = ("BRASIL. Lei nº 6.938, de 31 de agosto de 1981 (Política Nacional do Meio Ambiente). Presidência da República.",
        "https://www.planalto.gov.br/ccivil_03/leis/l6938.htm")
LDB = ("BRASIL. Lei nº 9.394, de 20 de dezembro de 1996 (Lei de Diretrizes e Bases da Educação Nacional). Presidência da República.",
       "https://www.planalto.gov.br/ccivil_03/leis/l9394.htm")
JUV = ("BRASIL. Lei nº 12.852, de 5 de agosto de 2013 (Estatuto da Juventude). Presidência da República.",
       "https://planalto.gov.br/ccivil_03/_Ato2011-2014/2013/Lei/L12852.htm")
LEITURA = ("BRASIL. Lei nº 13.696, de 12 de julho de 2018 (Política Nacional de Leitura e Escrita). Presidência da República.",
           "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13696.htm")

# Aviso comum às provas antigas (antes de 2009), repetido como no script de 2007-2014
CRITERIOS = ("Os critérios de correção do ENEM mudaram desde então; ao usar esta proposta em sala, corrija pela matriz atual "
             "(cinco competências, com proposta de intervenção completa) e avise os alunos de que a prova da época trazia outras instruções.")


def rep(ideia, fonte):
    return {"ideia": ideia, "fonte": fonte[0], "url": fonte[1]}


def com(id_, tema, palavras, tang, reps, interv, prof):
    return {"id": id_, "revisado": False,
            "estudante": {"entender_o_tema": tema, "palavras_chave": palavras, "tangenciamento": tang,
                          "repertorios": reps, "intervencao": interv},
            "professor": prof}


C = [
    com("1998_regular",
        "O tema “Viver e aprender” pede que você discuta a relação entre a **vida** e a **aprendizagem**: aprendemos a vida inteira, e não só na escola; e viver é, em boa parte, aprender com as experiências. O texto motivador é um trecho da canção “O que é, o que é?”, de Gonzaguinha, que fala de ser um eterno aprendiz. **Atenção à regra desta prova:** a proposta proíbe usar qualquer expressão da canção. Você precisa construir o texto com suas próprias palavras e dar um **título** (as instruções mandam dar título à redação).",
        ["viver", "aprender"],
        ["Copiar ou parafrasear de perto a letra da canção; a proposta proíbe se remeter a qualquer expressão dela.",
         "Falar só da escola e das notas, como se aprender fosse apenas estudar para provas.",
         "Escrever um relato pessoal ou uma narrativa; a prova pede texto dissertativo.",
         "Tratar só de “viver bem” ou de felicidade, sem ligar à aprendizagem."],
        [rep("A Constituição de 1988 diz que a educação visa ao pleno desenvolvimento da pessoa, ao seu preparo para o exercício da cidadania e à sua qualificação para o trabalho (art. 205). Aprender, nessa visão, serve para viver em todas as dimensões, e não só para a profissão.", CF),
         rep("A Lei de Diretrizes e Bases da Educação (Lei 9.394/1996) garante a educação de jovens e adultos a quem não estudou na idade própria (art. 37) e, na redação atual, a trata como instrumento para a educação e a aprendizagem ao longo da vida. A lei reconhece que nunca é tarde para aprender.", LDB)],
        "As secretarias municipais de educação e cultura (agente) devem ampliar a oferta de cursos gratuitos para todas as idades (ação), abrindo escolas e bibliotecas à noite e nos fins de semana para educação de jovens e adultos, oficinas e cursos livres, inclusive para pessoas idosas (meio), a fim de que aprender seja possível em qualquer fase da vida, e não só na infância e na juventude (finalidade). A oferta deve ser divulgada nos postos de saúde e centros comunitários, onde está o público que mais se afastou da escola (detalhamento).",
        ["A proposta de 1998 é muito aberta e proíbe usar expressões da canção: ótimo treino para o aluno criar o próprio recorte (aprender com os erros, educação ao longo da vida, aprender com os mais velhos, aprender fora da escola).",
         "O enunciado de 1998 não pedia proposta de intervenção de forma explícita, mas a competência V da matriz da época já tratava de propostas de intervenção solidária na realidade; o exemplo acima segue os cinco elementos cobrados hoje.",
         "Peça título, como exigia a prova; é um bom exercício de síntese do ponto de vista.",
         CRITERIOS]),
    com("1999_regular",
        "O tema pede que você discuta a relação entre **cidadania** e **participação social**: ser cidadão não é só ter direitos, é agir para melhorar a vida coletiva. A tirinha de Henfil (texto 1) mostra a Graúna, a quem dizem que ela é de uma geração “que já nasceu sem asas”, abrindo asas enormes: a juventude surpreende quem a julga acomodada. O texto 2 apresenta o **protagonismo juvenil** (o jovem que encontra sua própria forma de intervir na sociedade), e os depoimentos do texto 3 criticam o comodismo e dizem que cidadania é participar na escola e no bairro. A proposta pede, no fim, uma **proposta de ação social**.",
        ["cidadania", "participação social"],
        ["Definir cidadania só como votar e ter documentos, sem falar de participação.",
         "Escrever só sobre política partidária ou eleições.",
         "Reclamar da acomodação dos jovens sem propor ação; a prova pede uma proposta de ação social.",
         "Falar de voluntariado ou caridade sem ligar à ideia de cidadania."],
        [rep("A Constituição de 1988 diz que todo o poder emana do povo, que o exerce por meio de representantes eleitos ou diretamente (art. 1º, parágrafo único). A participação direta (plebiscito, referendo, iniciativa popular, conselhos) também é exercício de cidadania.", CF),
         rep("O Estatuto da Juventude (Lei 12.852/2013) reconhece aos jovens de 15 a 29 anos o direito à participação social e política e à representação juvenil (arts. 4º a 6º). O protagonismo juvenil do texto 2 virou direito previsto em lei.", JUV)],
        "As escolas, com apoio das secretarias de educação (agente), devem criar e fortalecer grêmios estudantis e projetos de intervenção no bairro (ação), em que os alunos identifiquem um problema local, como uma praça abandonada ou a falta de iluminação, e o levem às associações de moradores e à câmara de vereadores (meio), a fim de que o jovem aprenda, na prática, que participar transforma a comunidade (finalidade). Os projetos podem ser apresentados numa mostra anual aberta à comunidade (detalhamento).",
        ["A tirinha de Henfil pede leitura atenta: as asas enormes no quarto quadro desmentem a fala do cangaceiro; bom exercício de leitura de texto não verbal e de ironia.",
         "A prova de 1999 já pedia uma “proposta de ação social”: compare com a proposta de intervenção exigida hoje (agente, ação, meio, finalidade, detalhamento).",
         "O Estatuto da Juventude (2013) é posterior à prova; avise os alunos ao usá-lo.",
         CRITERIOS]),
    com("2000_regular",
        "O tema pede que você discuta **como enfrentar** o desafio de garantir os **direitos da criança e do adolescente** no Brasil. Repare que os direitos já existem na lei: o texto 2 é o art. 227 da Constituição, que manda família, sociedade e Estado assegurá-los com absoluta prioridade. O **desafio nacional** é a distância entre a lei e a realidade. A charge de Angeli (texto 1) mostra crianças de rua diante de vitrines do Dia das Mães, para quem “mãe” parece tão irreal quanto Papai Noel; o depoimento de A.J. (texto 3) mostra um menino de 13 anos vendendo balas a motoristas numa esquina; o texto 4 (Gilberto Dimenstein) resume a questão: entender por que um menino vai para a rua e não para a escola.",
        ["direitos", "criança", "adolescente", "desafio nacional", "como enfrentar"],
        ["Repetir que a criança tem direitos, sem discutir por que eles não são cumpridos nem como enfrentar o problema.",
         "Escrever só sobre um direito (por exemplo, só educação) sem ligá-lo ao conjunto de direitos do tema.",
         "Tratar crianças e adolescentes de rua como ameaça e propor só repressão ou internação; isso contraria os direitos que o tema defende.",
         "Culpar apenas a família, sem considerar o dever da sociedade e do Estado citado no texto 2."],
        [rep("O Estatuto da Criança e do Adolescente (Lei 8.069/1990) criou o Conselho Tutelar, órgão permanente e autônomo, não jurisdicional, encarregado pela sociedade de zelar pelo cumprimento dos direitos da criança e do adolescente (art. 131). É um instrumento concreto para transformar a lei em prática em cada município.", ECA),
         rep("A Lei de Diretrizes e Bases da Educação (Lei 9.394/1996) determina que o Estado garanta educação básica obrigatória e gratuita dos 4 aos 17 anos (art. 4º, I, na redação atual). Ajuda a responder à pergunta do texto 4: o lugar da criança é a escola, e o Estado tem o dever de garanti-lo.", LDB)],
        "Os municípios, com apoio financeiro dos governos estadual e federal (agente), devem fortalecer a rede de proteção à infância (ação), equipando os conselhos tutelares, ampliando as escolas em tempo integral e criando programas de busca ativa de crianças fora da escola ou em situação de rua, com acompanhamento das famílias por assistentes sociais (meio), a fim de garantir na prática os direitos previstos no art. 227 da Constituição e no ECA (finalidade). Cada município deve publicar todo ano quantas crianças foram localizadas e voltaram à escola (detalhamento).",
        ["O ponto do tema é a distância entre lei e realidade: os textos 2 (lei) e 3 (depoimento) funcionam juntos; peça que o aluno explore esse contraste.",
         "A charge exige leitura da ironia: a fala do menino compara “mãe” a Papai Noel e ao coelhinho da Páscoa, figuras que não existem; bom exercício de interpretação de texto não verbal.",
         "A redação atual do art. 4º da LDB (educação obrigatória dos 4 aos 17 anos) é posterior à prova; avise os alunos ao usá-la.",
         CRITERIOS]),
    com("2001_regular",
        "O tema pede que você discuta **como conciliar** dois interesses que entram em **conflito**: o **desenvolvimento** (econômico e social) e a **preservação ambiental**. A pergunta “como conciliar” já diz que a resposta não é escolher um lado: é mostrar caminhos para que os dois convivam. A tirinha (texto 1) mostra o sabiá da “Canção do exílio” chegando ao toco da palmeira cortada; o texto 2 traz números do desmatamento no mundo e na Amazônia; o texto 3 mostra que os países ricos consomem a maior parte dos recursos e lembra a frase atribuída a Gandhi sobre quantos planetas seriam precisos para todos viverem assim; o texto 4 (carta atribuída ao chefe Seattle) diz que o ser humano é um fio da teia da vida; o texto 5 critica um presidente que aceita poluir mais para evitar recessão.",
        ["desenvolvimento", "preservação ambiental", "conciliar", "interesses em conflito"],
        ["Escrever só sobre a importância da natureza, sem falar do desenvolvimento.",
         "Defender que o desenvolvimento deve parar para salvar o meio ambiente (ou o contrário); o tema pede conciliação, não a vitória de um lado.",
         "Falar só da Amazônia ou só de poluição, sem ligar ao conflito entre os dois interesses.",
         "Fazer um texto de denúncia com muitos números e nenhuma proposta de como conciliar."],
        [rep("A Constituição de 1988 garante a todos o direito ao meio ambiente ecologicamente equilibrado e impõe ao Poder Público e à coletividade o dever de defendê-lo e preservá-lo para as presentes e futuras gerações (art. 225). Também põe a defesa do meio ambiente entre os princípios da ordem econômica (art. 170, VI).", CF),
         rep("A Política Nacional do Meio Ambiente (Lei 6.938/1981) tem como objetivo a compatibilização do desenvolvimento econômico-social com a preservação da qualidade do meio ambiente e do equilíbrio ecológico (art. 4º, I). A conciliação pedida pelo tema já está escrita na lei há décadas.", PNMA)],
        "O governo federal, junto aos estados (agente), deve condicionar o crédito público e os incentivos fiscais a atividades econômicas que cumpram as normas ambientais (ação), exigindo licenciamento em dia, recuperação de áreas degradadas e uso de tecnologias menos poluentes, e oferecendo juros menores a quem produz sem desmatar (meio), a fim de tornar a preservação lucrativa e o desenvolvimento compatível com o equilíbrio ecológico (finalidade). Os resultados devem ser acompanhados por monitoramento por satélite e divulgados em relatórios públicos anuais (detalhamento).",
        ["Insista no verbo “conciliar”: redações que só condenam o desenvolvimento ou só defendem o crescimento fogem do tema.",
         "A tirinha dialoga com a “Canção do exílio” (Gonçalves Dias): bom momento para trabalhar intertextualidade e a ironia do “Essa ERA a palmeira”.",
         "O texto 3 abre a discussão sobre desigualdade no consumo entre países ricos e pobres; o texto 5, sobre o conflito entre economia e poluição. Ambos ajudam a fugir da visão de que o problema é só do Brasil.",
         CRITERIOS]),
    com("2002_regular",
        "O tema faz uma pergunta: **como** usar o **direito de votar** para promover as **transformações sociais** de que o Brasil precisa. Ele parte de uma ideia já aceita, a de que o voto é uma **conquista** (a foto do comício das Diretas Já, de 1984, e o texto 2 lembram que a sociedade lutou por ele), e pede que você vá além: o que fazer para que o voto produza mudanças reais. Os textos 3 e 4 (Marilena Chauí e Norberto Bobbio) mostram a política como forma de resolver conflitos sem violência e o voto como controle contra o abuso do poder; o texto 5 chama o jovem a votar com exigência e a cobrar os eleitos **depois** das eleições.",
        ["direito de votar", "conquista", "transformações sociais", "como"],
        ["Contar a história do voto no Brasil (Diretas Já, redemocratização) sem responder à pergunta “como”.",
         "Escrever só sobre corrupção dos políticos, sem falar do papel do eleitor.",
         "Discutir apenas se o voto deve ser obrigatório ou facultativo; isso pode ser um argumento, mas não é o tema.",
         "Defender que votar não adianta nada; o tema pede caminhos para que o voto transforme."],
        [rep("A Constituição de 1988 diz que a soberania popular é exercida pelo sufrágio universal e pelo voto direto e secreto, com valor igual para todos, e também por plebiscito, referendo e iniciativa popular (art. 14). O voto é obrigatório para maiores de 18 anos e facultativo para analfabetos, maiores de 70 e jovens de 16 e 17 anos.", CF),
         rep("A Lei da Ficha Limpa (Lei Complementar 135/2010) nasceu de um projeto de lei de iniciativa popular e tornou inelegíveis, entre outros, políticos condenados por órgão colegiado. Mostra que a participação do eleitor vai além do dia da eleição.", FICHA)],
        "A Justiça Eleitoral, em parceria com as escolas (agente), deve promover programas permanentes de educação política para jovens (ação), com aulas sobre o funcionamento dos Poderes, simulações de eleição e oficinas de consulta às propostas e ao histórico dos candidatos (meio), a fim de formar eleitores que escolham com informação e acompanhem o mandato depois da eleição (finalidade). Ao fim de cada eleição, as turmas podem acompanhar o cumprimento das promessas dos eleitos do próprio município (detalhamento).",
        ["O núcleo do tema é a pergunta “como”: as boas redações explicam mecanismos (voto informado, fiscalização dos eleitos, participação além do voto) em vez de só elogiar a democracia.",
         "O texto 5 dialoga com o voto facultativo aos 16 e 17 anos: bom gancho para turmas de ensino médio.",
         "A Ficha Limpa (2010) é posterior à prova; serve como exemplo atual de transformação nascida da participação popular.",
         CRITERIOS]),
    com("2003_regular",
        "O tema pede que você discuta **como mudar as regras do jogo** da **violência** na sociedade brasileira. A imagem do “jogo” vem do texto 3 (Jurandir Freire Costa): a violência gera padrões de resposta e faz parecer que só a força resolve conflitos; o desafio é parar um jogo que muitos continuam jogando. O quadro (texto 1) mostra que o país já gastava muito com segurança (R$ 102 bilhões em 2002, cinco vezes o orçamento do Ministério da Educação), e o texto 2 (Maria Rita Kehl) pergunta se é melhor investir em repressão ou em enfrentar a desigualdade social. O centro é o **“como mudar”**: a proposta exige saídas, e as instruções pedem que elas respeitem os direitos humanos.",
        ["violência", "sociedade brasileira", "mudar", "regras do jogo"],
        ["Fazer uma lista de crimes e estatísticas sem propor como mudar a situação.",
         "Escrever só sobre um tipo de violência (por exemplo, só violência doméstica ou só no trânsito) sem ligar à violência na sociedade.",
         "Defender apenas mais repressão (pena de morte, “bandido bom é bandido morto”); além de não discutir as causas, fere os direitos humanos que a própria prova exige respeitar.",
         "Tratar a violência como problema só da polícia, esquecendo a desigualdade e a cultura da força citadas nos textos."],
        [rep("A Constituição de 1988 define a segurança pública como dever do Estado, direito e responsabilidade de todos, exercida para a preservação da ordem pública e da incolumidade das pessoas e do patrimônio (art. 144). A expressão “responsabilidade de todos” ajuda a discutir o papel da sociedade, não só da polícia.", CF),
         rep("O Estatuto do Desarmamento (Lei 10.826/2003), aprovado no fim do mesmo ano da prova, restringiu a posse e o porte de armas de fogo e criou regras de registro no Sistema Nacional de Armas (Sinarm). É um exemplo de tentativa de “mudar as regras” reduzindo o uso da força entre civis.", DESARM)],
        "O governo federal, junto aos estados e municípios (agente), deve ampliar programas de prevenção da violência nas áreas com mais homicídios (ação), combinando policiamento comunitário com escolas em tempo integral, atividades de esporte e cultura e cursos profissionalizantes para jovens (meio), a fim de reduzir a desigualdade de oportunidades e quebrar o ciclo em que a força parece ser a única forma de resolver conflitos (finalidade). Parte dos recursos hoje gastos em segurança privada e repressão deve ser redirecionada a esses programas, com metas de redução de homicídios avaliadas a cada ano (detalhamento).",
        ["A metáfora do “jogo” (texto 3) é o ponto forte da proposta: peça aos alunos que identifiquem quais são as “regras” atuais (desigualdade, cultura da força, impunidade) antes de propor mudanças.",
         "O quadro do texto 1 permite trabalhar leitura de dados: comparar gasto com segurança e com educação é um argumento pronto para o texto 2.",
         "As instruções de 2003 já pediam propostas que respeitassem os direitos humanos; bom momento para discutir por que propostas como pena de morte ou tortura zeram essa exigência na correção atual.",
         CRITERIOS]),
    com("2004_regular",
        "O tema pede que você responda a uma pergunta com **duas metades**: como **garantir a liberdade de informação** e, ao mesmo tempo, **evitar abusos** nos meios de comunicação. As duas precisam aparecer. O quadrinho (texto 1) mostra pessoas satisfeitas diante de uma “televisão” que despeja lixo; o texto 2 (Eugênio Bucci) critica programas policiais que expõem pessoas pobres sem respeito; os textos 3 e 4 falam de quem fiscaliza a imprensa (autorregulação, observatórios); o texto 5 traz os dois incisos da Constituição que entram em tensão: a liberdade de expressão sem censura (art. 5º, IX) e a proteção da intimidade, da vida privada, da honra e da imagem (art. 5º, X).",
        ["liberdade de informação", "abusos", "meios de comunicação", "garantir", "evitar"],
        ["Defender só a liberdade, sem discutir os abusos (ou só os abusos, sem defender a liberdade).",
         "Propor censura prévia como solução; a Constituição proíbe, e isso anula a primeira metade do tema.",
         "Falar apenas da qualidade da programação da TV (novelas, reality shows), sem ligar a liberdade e abuso de informação.",
         "Escrever só sobre internet e redes sociais, sem relacionar com os meios de comunicação em geral."],
        [rep("A Constituição de 1988 diz que nenhuma lei conterá dispositivo que embarace a plena liberdade de informação jornalística, proíbe toda censura de natureza política, ideológica e artística (art. 220) e determina que a programação de rádio e TV respeite os valores éticos e sociais da pessoa e da família (art. 221, IV). Liberdade e responsabilidade estão no mesmo capítulo.", CF),
         rep("O Marco Civil da Internet (Lei 12.965/2014) estabelece que, para assegurar a liberdade de expressão e impedir a censura, o provedor de aplicações só responde por conteúdo de terceiros se não cumprir ordem judicial de remoção (art. 19). É um exemplo de solução que evita abusos sem censura prévia, passando pela Justiça.", MARCO)],
        "As empresas de comunicação, junto às entidades de jornalistas e com participação da sociedade civil (agente), devem criar conselhos de autorregulação com códigos de ética públicos (ação), que recebam queixas do público, publiquem correções e apliquem sanções como direito de resposta e retratação em destaque (meio), a fim de coibir a exposição abusiva de pessoas sem recorrer à censura prévia (finalidade). As escolas, por sua vez, devem incluir a leitura crítica da mídia no currículo, para formar um público que saiba identificar sensacionalismo (detalhamento).",
        ["Cobre dos alunos as duas metades do tema; redações que só criticam a TV costumam tangenciar.",
         "A tensão entre os incisos IX e X do art. 5º (texto 5) é ótima para ensinar a ponderar direitos fundamentais em vez de escolher um e ignorar o outro.",
         "Atualização: desinformação nas redes e o debate sobre responsabilidade das plataformas trazem o tema para hoje; o Marco Civil (2014) é posterior à prova.",
         CRITERIOS]),
    com("2005_regular",
        "O tema pede que você discuta o **trabalho infantil** na **realidade brasileira**: por que ele existe, quem é responsável e como enfrentá-lo. O mapa (texto 1) mostra cerca de 5,4 milhões de crianças e adolescentes de 5 a 17 anos trabalhando no país, com maior concentração no Nordeste. O texto 2 culpa o poder público, a família e a sociedade pela omissão; o texto 3 mostra o outro lado: famílias pobres que veem o trabalho como forma de proteger os filhos da criminalidade; o texto 4 traz o art. 4º do ECA, que põe como dever de todos garantir, com absoluta prioridade, os direitos da criança. O desafio é explicar essa contradição sem culpar só as famílias.",
        ["trabalho infantil", "realidade brasileira", "criança"],
        ["Falar de exploração de crianças em geral (abuso, violência) sem focar no trabalho.",
         "Escrever sobre trabalho infantil no mundo ou em outros países, sem tratar do Brasil.",
         "Defender que trabalhar cedo “forma caráter” e é bom para a criança; contraria os direitos garantidos no texto 4 e a proposta pede respeito aos direitos humanos.",
         "Culpar só os pais pobres, sem discutir a miséria e a falta de políticas públicas citadas nos textos 2 e 3."],
        [rep("A Constituição de 1988 proíbe qualquer trabalho a menores de 16 anos, salvo na condição de aprendiz, a partir de 14 anos, e proíbe trabalho noturno, perigoso ou insalubre a menores de 18 (art. 7º, XXXIII).", CF),
         rep("O Estatuto da Criança e do Adolescente (Lei 8.069/1990) determina que nenhuma criança ou adolescente será objeto de qualquer forma de negligência, discriminação, exploração, violência, crueldade e opressão (art. 5º). O trabalho infantil é uma forma de exploração que a lei já proíbe; o desafio está em fazer a lei valer.", ECA)],
        "O governo federal, em parceria com estados e municípios (agente), deve ampliar a transferência de renda às famílias com crianças em situação de trabalho (ação), condicionando o benefício à frequência escolar e oferecendo escola em tempo integral com atividades de esporte e cultura no contraturno (meio), a fim de que a família não dependa da renda da criança e o tempo livre não seja visto como risco (finalidade). Os auditores-fiscais do trabalho e os conselhos tutelares devem fiscalizar sobretudo a agricultura e o trabalho doméstico, onde o problema é menos visível (detalhamento).",
        ["O texto 3 é a chave para redações maduras: ajuda o aluno a entender por que famílias pobres recorrem ao trabalho infantil, sem transformar isso em justificativa.",
         "O mapa permite discutir desigualdade regional; peça que o aluno use o dado como argumento e não só como enfeite.",
         "Os números são de 2004 (IBGE, citado no texto 1); se os alunos quiserem dados atuais, oriente a buscar a fonte oficial em vez de inventar estatísticas.",
         CRITERIOS]),
    com("2006_regular",
        "O tema pede que você discuta o **poder de transformação da leitura**: como e por que ler muda as pessoas e a sociedade. Repare que “poder de transformação” pede mais do que dizer que ler é bom; é preciso mostrar **o que** a leitura transforma (o modo de ver o mundo, as oportunidades de estudo e trabalho, a participação na sociedade). O texto 1 diz que, depois de aprender a ler, passamos a ler o mundo sob a influência da palavra; o texto 3 (Moacyr Scliar) conta como os livros, na infância pobre, o levaram à universidade e à escrita; o texto 4 compara os livros a universos que nos fazem viajar no tempo e no espaço.",
        ["leitura", "poder", "transformação"],
        ["Escrever só que “ler é importante” ou “ler é bom”, sem mostrar o que a leitura transforma.",
         "Falar só do preço dos livros ou do mercado editorial, sem ligar à transformação.",
         "Contar a própria história de leitor sem transformá-la em argumento.",
         "Escrever sobre educação em geral ou sobre alfabetização, sem tratar da leitura e de seu poder."],
        [rep("A Política Nacional do Livro (Lei 10.753/2003) tem como primeira diretriz assegurar ao cidadão o pleno exercício do direito de acesso e uso do livro (art. 1º, I). A lei trata a leitura como direito, não como luxo.", LIVRO),
         rep("A Política Nacional de Leitura e Escrita (Lei 13.696/2018) foi criada como estratégia permanente para promover o livro, a leitura, a escrita, a literatura e as bibliotecas públicas. Mostra que o Estado reconhece a leitura como instrumento de transformação social.", LEITURA)],
        "O Ministério da Educação, junto às secretarias municipais (agente), deve garantir bibliotecas abertas e com acervo atualizado em todas as escolas públicas (ação), com mediadores de leitura, clubes de leitura e horários livres para empréstimo, inclusive para a comunidade do bairro (meio), a fim de que crianças de famílias sem livros em casa tenham o mesmo acesso que transformou a vida de leitores como Moacyr Scliar (finalidade). As escolas devem registrar os empréstimos e avaliar todo ano o hábito de leitura dos alunos para ajustar o acervo (detalhamento).",
        ["Tema aberto e de fácil tangenciamento por generalidade: cobre exemplos concretos do que a leitura transforma (indivíduo, cidadania, mobilidade social).",
         "O texto 1 permite discutir leitura em sentido amplo (“ler o mundo”, imagens, sons), o que dialoga com Paulo Freire; peça cuidado para não fugir da leitura de textos.",
         "A proposta de 2006 diz que os textos têm “caráter apenas motivador”: bom para treinar o aluno a não copiar trechos da coletânea.",
         "A Política Nacional de Leitura e Escrita (2018) é posterior à prova.",
         CRITERIOS]),
]

for c in C:
    (DEST / f"{c['id']}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"{len(C)} comentários gravados em {DEST}")

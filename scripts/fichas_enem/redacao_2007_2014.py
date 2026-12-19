#!/usr/bin/env python3
"""Comentários das propostas de redação do ENEM 2007 a 2014 (13 propostas), no formato de docs/redacao.md, seção 5.

Grava data/redacao/comentarios/<id>.json com revisado: false. Depois rode:
    python3 scripts/redacao/empacotar.py
Todas as URLs abaixo apareceram em resultados de busca desta sessão (WebSearch, 18-19/12/2026).
As propostas foram liberadas pela sessão de correção em docs/status/correcao.md (18/12/2026).
"""
import json
from pathlib import Path

DEST = Path(__file__).resolve().parents[2] / "data" / "redacao" / "comentarios"

# Fontes (todas vistas em resultado de busca)
CF = ("BRASIL. Constituição da República Federativa do Brasil de 1988. Texto no portal do Tribunal Superior Eleitoral.",
      "https://www.tse.jus.br/legislacao/codigo-eleitoral/constituicao-federal")
LBI = ("BRASIL. Lei nº 13.146, de 6 de julho de 2015 (Estatuto da Pessoa com Deficiência). Presidência da República.",
       "https://planalto.gov.br/ccivil_03/_Ato2015-2018/2015/Lei/L13146.htm")
FLOR = ("BRASIL. Lei nº 12.651, de 25 de maio de 2012 (Código Florestal), texto compilado. Presidência da República.",
        "https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/lei/l12651compilado.htm")
FICHA = ("BRASIL. Lei Complementar nº 135, de 4 de junho de 2010 (Lei da Ficha Limpa). Presidência da República.",
         "https://planalto.gov.br/ccivil_03/leis/lcp/lcp135.htm")
ANTI = ("BRASIL. Lei nº 12.846, de 1º de agosto de 2013 (Lei Anticorrupção). Presidência da República.",
        "https://planalto.gov.br/ccivil_03/_Ato2011-2014/2013/Lei/L12846.htm")
MPF = ("MINISTÉRIO PÚBLICO FEDERAL. Escravidão contemporânea (roteiro de atuação).",
       "https://www.mpf.mp.br/atuacao-tematica/ccr2/publicacoes/roteiro-atuacoes/docs-cartilhas/escravidao_contemporanea.pdf")
MIG = ("BRASIL. Lei nº 13.445, de 24 de maio de 2017 (Lei de Migração). Presidência da República.",
       "https://planalto.gov.br/ccivil_03/_ato2015-2018/2017/lei/l13445.htm")
CRISE = ("BRASIL. Lei nº 13.684, de 21 de junho de 2018 (assistência emergencial a migrantes em situação de vulnerabilidade). Presidência da República.",
         "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13684.htm")
REF = ("BRASIL. Lei nº 9.474, de 22 de julho de 1997 (Estatuto dos Refugiados). Presidência da República.",
       "https://planalto.gov.br/ccivil_03/leis/l9474.htm")
MARCO = ("BRASIL. Lei nº 12.965, de 23 de abril de 2014 (Marco Civil da Internet). Presidência da República.",
         "https://planalto.gov.br/ccivil_03/_Ato2011-2014/2014/Lei/L12965.htm")
LGPD = ("BRASIL. Lei nº 13.709, de 14 de agosto de 2018 (Lei Geral de Proteção de Dados), texto compilado. Presidência da República.",
        "https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/L13709compilado.htm")
JUV = ("BRASIL. Lei nº 12.852, de 5 de agosto de 2013 (Estatuto da Juventude). Presidência da República.",
       "https://planalto.gov.br/ccivil_03/_Ato2011-2014/2013/Lei/L12852.htm")
SECA = ("BRASIL. Lei nº 11.705, de 19 de junho de 2008 (Lei Seca). Presidência da República.",
        "https://www.planalto.gov.br/ccivil_03/_Ato2007-2010/2008/Lei/L11705.htm")
COOP = ("BRASIL. Lei nº 5.764, de 16 de dezembro de 1971 (Política Nacional de Cooperativismo). Presidência da República.",
        "https://planalto.gov.br/ccivil_03/leis/L5764.htm")
CONANDA = ("CONANDA. Resolução nº 163, de 13 de março de 2014. Cópia no portal do Ministério Público da Bahia.",
           "https://mpba.mp.br/sites/default/files/biblioteca/crianca-e-adolescente/publicidade-e-consumo-na-infancia/conanda/resolucao_163_conanda.pdf")
CDC37 = ("BRASIL. Lei nº 8.078, de 11 de setembro de 1990 (Código de Defesa do Consumidor), art. 37. Reprodução no portal LegJur.",
         "https://www.legjur.com/legislacao/art/LEI_00080781990-37")


def rep(ideia, fonte):
    return {"ideia": ideia, "fonte": fonte[0], "url": fonte[1]}


def com(id_, tema, palavras, tang, reps, interv, prof):
    return {"id": id_, "revisado": False,
            "estudante": {"entender_o_tema": tema, "palavras_chave": palavras, "tangenciamento": tang,
                          "repertorios": reps, "intervencao": interv},
            "professor": prof}


C = [
    com("2007_regular",
        "O tema pede que você discuta por que é **difícil** conviver com quem é diferente e como superar essa dificuldade. A palavra “desafio” é o centro: não basta elogiar a diversidade (a proposta já diz que todos a reconhecem); é preciso explicar o que atrapalha a convivência (preconceito, intolerância, medo do desconhecido, desigualdade) e como enfrentar isso. Os textos trazem uma figura, um poema sobre a ideia de que ninguém é igual a ninguém (texto II), uma canção que ironiza o discurso de que “somos todos iguais” enquanto povos se enfrentam (texto III) e a Declaração Universal sobre a Diversidade Cultural da UNESCO (texto IV), que trata a diversidade como patrimônio da humanidade.",
        ["desafio", "conviver", "diferença"],
        ["Só elogiar a diversidade, sem discutir por que a convivência é difícil.",
         "Escolher um único tipo de diferença e esquecer o tema geral (por exemplo, escrever só sobre futebol ou só sobre moda).",
         "Defender que todos são iguais e que, por isso, não há problema; o tema parte justamente do conflito.",
         "Contar uma história pessoal de preconceito sem transformá-la em argumento."],
        [rep("A Constituição de 1988 põe entre os objetivos da República “promover o bem de todos, sem preconceitos de origem, raça, sexo, cor, idade e quaisquer outras formas de discriminação” (art. 3º, IV). A lei já reconhece o direito à diferença; o desafio está na prática do convívio.", CF),
         rep("O Estatuto da Pessoa com Deficiência (Lei 13.146/2015), baseado na Convenção da ONU sobre os Direitos das Pessoas com Deficiência, trata a deficiência como resultado das barreiras que a sociedade impõe, e não só como característica da pessoa. É um bom exemplo de que conviver com a diferença exige mudar o ambiente, não a pessoa.", LBI)],
        "O Ministério da Educação, junto às secretarias estaduais e municipais (agente), deve incluir no currículo projetos permanentes sobre diversidade cultural e combate ao preconceito (ação), por meio de atividades que aproximem estudantes de diferentes origens, como trocas culturais, rodas de conversa com comunidades indígenas, quilombolas e de imigrantes e formação de professores para mediar conflitos (meio), a fim de transformar o contato com o diferente em convivência respeitosa desde a infância (finalidade). Esses projetos devem ser avaliados todo ano e ter casos reais de discriminação da própria escola como ponto de partida (detalhamento).",
        ["A proposta de 2007 é das mais abertas: cobre dos alunos um recorte claro (escolar, étnico-racial, religioso, regional ou de pessoas com deficiência) sem perder o tema geral de “conviver com a diferença”.",
         "O texto III ironiza o discurso de igualdade abstrata (“são todos iguais”) num contexto de conflitos entre povos: bom para discutir a diferença entre igualdade de direitos e apagamento das diferenças.",
         "Os critérios de correção do ENEM mudaram desde 2007; ao usar esta proposta em sala, corrija pela matriz atual (cinco competências, com proposta de intervenção completa) e avise os alunos de que a prova da época pedia outra coisa nas instruções."]),
    com("2008_regular",
        "**Atenção: nesta prova o tema não aparece escrito numa frase; o título acima é um resumo feito por nós a partir da proposta.** A prova apresenta um texto sobre a “máquina de chuva da Amazônia” (a floresta produz boa parte da própria chuva, e o desmatamento ameaça esse ciclo) e sugere três ações: (1) suspender todo o desmatamento até identificar áreas de exploração sustentável; (2) pagar proprietários para não desmatar, com dinheiro internacional; (3) aumentar a fiscalização e aplicar multas pesadas. Você precisa **escolher uma das três** e discutir as **possibilidades** (o que ela pode resolver) e as **limitações** (o que pode dar errado) da ação escolhida.",
        ["escolher uma ação", "possibilidades", "limitações", "Amazônia", "desmatamento"],
        ["Falar da Amazônia em geral, sem escolher uma das três ações.",
         "Discutir as três ações ao mesmo tempo, sem aprofundar nenhuma.",
         "Apresentar só as vantagens (ou só os problemas) da ação escolhida; a proposta pede os dois lados.",
         "Trocar o foco para o aquecimento global ou para a biodiversidade, sem ligar ao desmatamento e à ação escolhida."],
        [rep("O Código Florestal (Lei 12.651/2012) exige que os imóveis rurais situados em área de floresta na Amazônia Legal mantenham 80% da área como Reserva Legal. Serve para discutir a ação 3: a regra existe, e o desafio está em fiscalizar e punir quem a descumpre.", FLOR),
         rep("A Constituição de 1988 garante a todos o direito ao meio ambiente ecologicamente equilibrado e chama a Floresta Amazônica de patrimônio nacional, cuja utilização deve assegurar a preservação do meio ambiente (art. 225, caput e § 4º).", CF)],
        "Se escolher a ação 3: o Ibama e as secretarias estaduais de meio ambiente (agente) devem ampliar a fiscalização do desmatamento ilegal na Amazônia (ação), usando o monitoramento por satélite para localizar áreas desmatadas e contratando mais fiscais para chegar a elas (meio), a fim de tornar a punição certa e rápida, e não apenas pesada no papel (finalidade). As multas devem ser cobradas de fato e combinadas com o embargo das áreas desmatadas, que ficariam proibidas de vender produção (detalhamento).",
        ["Deixe claro aos alunos que o tema desta prova é um resumo nosso: a proposta original pede escolher uma das três ações e discutir possibilidades e limitações.",
         "Bom exercício de estrutura: um parágrafo para as possibilidades e outro para as limitações da mesma ação. A ação 2 permite discutir soberania e financiamento internacional (o Fundo Amazônia é um exemplo real); a ação 1, os efeitos econômicos e sociais de uma proibição total.",
         "A proposta de 2008 pede texto dissertativo “sem ferir os direitos humanos” e a discussão de uma ação escolhida; ao corrigir pela matriz atual, explique aos alunos a diferença entre essa estrutura e a proposta de intervenção cobrada hoje."]),
    com("2009_regular",
        "O tema pede que você discuta o papel de **cada pessoa** diante da ética do país: o que o cidadão comum faz (ou deixa de fazer) diante da corrupção e da falta de ética na vida pública. Os textos mostram a ironia de quem acha que ser honesto é solidão (texto I), a crítica à acomodação de quem só reclama em voz baixa (texto II) e o alerta de que dizer “são todos corruptos” serve de desculpa para não agir (texto III). O centro é a relação entre **indivíduo** e **ética coletiva**: não basta culpar os políticos; é preciso discutir a responsabilidade do cidadão.",
        ["indivíduo", "ética", "nacional", "responsabilidade"],
        ["Escrever só sobre a corrupção dos políticos, sem falar do papel do indivíduo.",
         "Fazer uma lista de escândalos sem discutir ética.",
         "Tratar ética de forma abstrata e filosófica, sem ligar à realidade brasileira.",
         "Concluir que “não há o que fazer porque todos são corruptos”, justamente a postura que o texto III critica."],
        [rep("A Lei da Ficha Limpa (Lei Complementar 135/2010) tornou inelegíveis por oito anos, entre outros casos, políticos condenados por órgão colegiado. Ela nasceu de um projeto de lei de iniciativa popular: exemplo de cidadãos agindo coletivamente pela ética na política.", FICHA),
         rep("A Lei Anticorrupção (Lei 12.846/2013) passou a responsabilizar as empresas por atos lesivos contra a administração pública. Mostra que a ética nacional não depende só dos políticos: quem corrompe também responde.", ANTI)],
        "Escolas públicas e privadas, orientadas pelo Ministério da Educação (agente), devem desenvolver projetos de educação para a cidadania e a ética (ação), com simulações de eleições, acompanhamento de gastos públicos pelos portais de transparência e debates sobre pequenas atitudes do cotidiano, como furar fila ou colar na prova (meio), a fim de mostrar ao jovem que a ética nacional começa nas escolhas individuais e que o cidadão tem instrumentos para fiscalizar o poder público (finalidade). Os projetos podem terminar com propostas da turma levadas à câmara de vereadores (detalhamento).",
        ["Insista no recorte: o tema é o indivíduo frente à ética, e não “a corrupção no Brasil”. Muitas redações reais escorregaram para a corrupção dos políticos.",
         "O texto III é ótimo para discutir falácia de generalização (“são todos corruptos”) e seu efeito de paralisia.",
         "A Ficha Limpa (2010), de iniciativa popular, é posterior à prova e serve como exemplo de ação coletiva bem-sucedida."]),
    com("2010_regular",
        "O tema pede que você discuta como o **trabalho** pode **construir** (ou destruir) a **dignidade** humana. Os dois textos mostram extremos: o trabalho escravo contemporâneo, que tira a liberdade e a dignidade (texto I), e as novas formas de trabalho, com tecnologia, trabalho em casa e menos estabilidade (texto II). O centro é a relação entre trabalho e dignidade: em que condições o trabalho dignifica? Quando ele degrada?",
        ["trabalho", "dignidade humana", "construção"],
        ["Escrever só sobre desemprego, sem ligar ao conceito de dignidade.",
         "Falar só da história da escravidão (até 1888), sem tratar do trabalho hoje.",
         "Descrever profissões do futuro sem discutir se elas garantem condições dignas.",
         "Tratar o trabalho só como fonte de dinheiro, esquecendo direitos, saúde, liberdade e reconhecimento."],
        [rep("A Constituição de 1988 põe a dignidade da pessoa humana e os valores sociais do trabalho entre os fundamentos da República (art. 1º, III e IV). Ou seja: o trabalho, para a lei, deve servir à dignidade.", CF),
         rep("O artigo 149 do Código Penal define como crime reduzir alguém a condição análoga à de escravo, inclusive por trabalho forçado, jornada exaustiva ou condições degradantes. O Ministério Público Federal publica roteiro de atuação sobre a escravidão contemporânea.", MPF)],
        "O Ministério do Trabalho e Emprego, em parceria com o Ministério Público do Trabalho (agente), deve ampliar as operações de fiscalização contra o trabalho em condições análogas às de escravo (ação), com mais equipes móveis, canais de denúncia anônima e divulgação da lista de empregadores flagrados (meio), a fim de garantir que nenhum trabalho no país seja feito à custa da liberdade e da dignidade do trabalhador (finalidade). Os trabalhadores resgatados devem receber qualificação profissional e apoio para não voltar ao mesmo ciclo de exploração (detalhamento).",
        ["Os dois textos permitem dois caminhos: o trabalho que degrada (escravidão contemporânea) e o trabalho que muda (tecnologia, informalidade). Uma boa redação articula os dois em torno da dignidade.",
         "Atualização: o trabalho por aplicativos e a discussão sobre direitos desses trabalhadores são exemplos atuais do texto II.",
         "Lembre que em 2010 já se pedia “proposta de ação social”; compare com a exigência atual da intervenção com agente, ação, meio, finalidade e detalhamento."]),
    com("2010_reaplicacao",
        "O tema pede que você discuta a **ajuda humanitária**: a ajuda a pessoas atingidas por catástrofes, guerras ou crises. Os textos mostram voluntários de uma universidade treinando para atender vítimas de enchentes em Palmares (PE) (texto I), o terremoto no Haiti, em que a internet foi o principal meio de comunicação (texto II), e uma campanha de doações para vítimas das chuvas no Rio de Janeiro (texto III). Você pode discutir quem deve ajudar (Estado, sociedade, organizações internacionais), como a ajuda chega e quais são seus limites (ajuda emergencial que não resolve as causas).",
        ["ajuda humanitária", "solidariedade", "vítimas", "catástrofes"],
        ["Falar só de caridade individual, sem discutir a organização da ajuda.",
         "Descrever as tragédias (Haiti, enchentes) sem discutir a ajuda.",
         "Tratar só de prevenção de desastres naturais, sem chegar à ajuda às vítimas.",
         "Escrever sobre política externa em geral, sem foco humanitário."],
        [rep("A Lei de Migração (Lei 13.445/2017) incluiu a acolhida humanitária entre os princípios da política migratória brasileira e prevê visto e residência por razões humanitárias. Antes dela, depois do terremoto de 2010, o Brasil já concedia vistos humanitários a haitianos por resolução do Conselho Nacional de Imigração.", MIG),
         rep("A Lei 13.684/2018 trata da assistência emergencial a pessoas em situação de vulnerabilidade causada por fluxo migratório provocado por crise humanitária. É a base legal de ações de acolhimento como as feitas para venezuelanos em Roraima.", CRISE)],
        "A Defesa Civil, junto com universidades e organizações da sociedade civil (agente), deve criar redes permanentes de voluntários treinados para emergências (ação), com cursos de primeiros socorros, cadastro de voluntários e centros de coleta organizados por necessidade real das vítimas (meio), a fim de que a ajuda chegue rápido e sem desperdício quando ocorrer uma tragédia (finalidade). Além da ajuda emergencial, parte dos recursos deve ir para a reconstrução e a prevenção, para que as mesmas comunidades não voltem a ser atingidas (detalhamento).",
        ["Bom tema para discutir os limites da ajuda emergencial: doações resolvem a urgência, mas não as causas (moradia em área de risco, pobreza).",
         "O texto II (internet no Haiti) permite discutir o papel das redes sociais na mobilização de ajuda.",
         "A Lei de Migração (2017) e a assistência a venezuelanos (Lei 13.684/2018) são exemplos posteriores à prova; avise os alunos de que servem de repertório atual."]),
    com("2011_regular",
        "O tema pede que você discuta a vida conectada (em rede) no século XXI e onde fica o **limite entre o que é público e o que é privado**. Os textos mostram o acesso à internet tratado como direito (texto I), a internet que “tem ouvidos e memória”, guardando o que fazemos (texto II), e a sensação de vigilância constante (texto III). O centro é o limite: o que expomos, o que empresas e governos sabem de nós, e como proteger a privacidade sem perder os benefícios da rede.",
        ["viver em rede", "público", "privado", "limites"],
        ["Falar só das vantagens ou só dos perigos da internet, sem discutir público e privado.",
         "Escrever sobre vício em redes sociais ou saúde mental, sem chegar à privacidade.",
         "Tratar só de crimes virtuais, sem a discussão sobre limites.",
         "Descrever a história da internet."],
        [rep("O Marco Civil da Internet (Lei 12.965/2014) define como princípios do uso da internet no Brasil a proteção da privacidade e dos dados pessoais e afirma que garantir a privacidade é condição para o pleno exercício do direito de acesso à internet.", MARCO),
         rep("A Lei Geral de Proteção de Dados (Lei 13.709/2018) estabelece regras para o tratamento de dados pessoais, incluindo os coletados pela internet, e dá ao cidadão direitos como saber quais dados uma empresa tem sobre ele.", LGPD)],
        "O Ministério da Educação, em parceria com a Autoridade Nacional de Proteção de Dados (agente), deve incluir a educação digital nas escolas (ação), com aulas e campanhas sobre configurações de privacidade, leitura de termos de uso e riscos de expor dados pessoais (meio), a fim de que os jovens usem a rede conscientes do que é público e do que deve continuar privado (finalidade). As escolas podem promover oficinas em que os próprios alunos revisem suas configurações nas redes sociais (detalhamento).",
        ["O tema pede o limite entre público e privado, não “a internet”. Cobre o uso das duas palavras ao longo do texto.",
         "Marco Civil (2014) e LGPD (2018) são posteriores à prova e mostram que a questão virou lei. Bom para discutir se a lei basta.",
         "Atualização: vazamentos de dados e exposição de crianças nas redes (sharenting) são exemplos atuais."]),
    com("2011_reaplicacao",
        "O tema pede que você discuta como a **cultura** pode provocar **mudança social**. Os textos mostram o Grupo Cultural AfroReggae, criado para transformar a vida de jovens de favelas com educação, arte e cultura (texto I), a frase de que um país muda pela cultura (texto II) e a trajetória de Betinho, que lutou contra a fome e pelos excluídos (texto III). O centro é a relação de causa: como a arte e a cultura transformam a sociedade, e quais os limites disso.",
        ["cultura", "mudança social", "inclusão"],
        ["Falar só de cultura (música, dança, festas) sem mostrar a mudança social que ela provoca.",
         "Falar só de desigualdade social, sem a cultura como meio de transformação.",
         "Confundir cultura com escolaridade ou com consumo de produtos culturais.",
         "Contar a história do AfroReggae ou de Betinho sem transformá-la em argumento."],
        [rep("A Constituição de 1988 determina que o Estado garanta a todos o pleno exercício dos direitos culturais e o acesso às fontes da cultura nacional, apoiando e incentivando as manifestações culturais (art. 215).", CF),
         rep("O Estatuto da Juventude (Lei 12.852/2013) inclui entre os direitos dos jovens o direito à cultura, o que fortalece projetos culturais como instrumento de inclusão de jovens de periferia.", JUV)],
        "As secretarias municipais de cultura, em parceria com ONGs culturais das periferias (agente), devem ampliar os pontos de cultura nas comunidades (ação), oferecendo oficinas gratuitas de música, teatro, dança e audiovisual em escolas e centros comunitários (meio), a fim de dar aos jovens alternativas de expressão, renda e pertencimento que reduzam a exclusão e a violência (finalidade). Os próprios jovens formados nas oficinas podem se tornar monitores, multiplicando o projeto (detalhamento).",
        ["Bom tema para trabalhar exemplos reais: AfroReggae e a campanha de Betinho (Ação da Cidadania contra a Fome) mostram a cultura e a mobilização como motores de mudança.",
         "Discuta os limites: cultura transforma, mas não substitui políticas públicas de emprego, saúde e educação.",
         "Proposta de 2011 já pedia “proposta de ação social que respeite os direitos humanos”."]),
    com("2012_regular",
        "O tema pede que você discuta a **imigração para o Brasil no século XXI**: quem chega, por quê, como é recebido e o que fazer. Os textos lembram a imigração histórica dos séculos XIX e XX (texto I) e mostram a chegada de haitianos pelo Acre depois do terremoto de 2010 (textos II e III) e a situação de bolivianos explorados em oficinas de costura (texto IV). O centro é o movimento **atual**: acolhimento, documentação, trabalho digno e combate ao preconceito.",
        ["movimento imigratório", "Brasil", "século XXI"],
        ["Escrever sobre emigração (brasileiros saindo do país) em vez de imigração.",
         "Falar só da imigração histórica (italianos, japoneses), sem chegar ao século XXI.",
         "Tratar a imigração apenas como “invasão” ou ameaça, desrespeitando os direitos humanos.",
         "Escrever sobre migração interna (nordestinos para o Sudeste) em vez de imigração."],
        [rep("A Lei de Migração (Lei 13.445/2017) substituiu o antigo Estatuto do Estrangeiro, tratou o migrante como sujeito de direitos e incluiu a acolhida humanitária entre os princípios da política migratória.", MIG),
         rep("A Lei 9.474/1997 implementou no Brasil o Estatuto dos Refugiados de 1951 e criou o Comitê Nacional para os Refugiados (Conare), que analisa os pedidos de refúgio.", REF)],
        "O governo federal, em parceria com estados, municípios e organizações de apoio a migrantes (agente), deve ampliar os centros de acolhimento e documentação de imigrantes (ação), oferecendo regularização rápida, aulas de português, validação de diplomas e encaminhamento ao emprego formal (meio), a fim de garantir trabalho digno e evitar a exploração em condições análogas à escravidão (finalidade). A fiscalização do trabalho deve priorizar setores com histórico de exploração de imigrantes, como as oficinas de costura (detalhamento).",
        ["Cuide do recorte temporal: século XXI. A imigração histórica entra só como contexto.",
         "O título do texto III (“invasão”) é bom para discutir o vocabulário da imprensa e o risco de xenofobia.",
         "Atualização: venezuelanos e afegãos chegaram depois da prova; a Lei de Migração (2017) mudou o tratamento legal do migrante."]),
    com("2012_reaplicacao",
        "O tema é uma pergunta: **o grupo fortalece o indivíduo?** Você precisa responder e defender sua resposta. Os textos mostram um sindicato de bancários que deu identidade e força à categoria (texto I), um jogador que atribui uma conquista ao grupo (texto II) e a Marcha das Vadias, em que mulheres se unem contra a violência e o machismo (texto III). Você pode argumentar que o grupo fortalece (união, voz coletiva, conquista de direitos) e discutir quando ele pode enfraquecer (pressão para se conformar, perda da autonomia).",
        ["grupo", "fortalece", "indivíduo"],
        ["Não responder à pergunta do tema.",
         "Falar só de amizade ou de família, sem a dimensão social do grupo.",
         "Escrever só sobre futebol, sindicatos ou feminismo, sem generalizar para a relação grupo-indivíduo.",
         "Defender que o indivíduo deve agir sempre sozinho, sem dialogar com os exemplos dos textos."],
        [rep("A Constituição de 1988 garante a liberdade de associação para fins lícitos (art. 5º, XVII) e a liberdade de reunião pacífica (art. 5º, XVI): direitos que permitem aos indivíduos se fortalecer em grupo.", CF),
         rep("O Estatuto da Juventude (Lei 12.852/2013) inclui entre os direitos dos jovens a participação social e política, estimulando sua organização em grupos, coletivos e conselhos.", JUV)],
        "As escolas, orientadas pelas secretarias de educação (agente), devem estimular a organização dos estudantes em grêmios e coletivos (ação), garantindo espaço, horário e apoio de professores para reuniões e projetos (meio), a fim de que os jovens aprendam a defender seus interesses de forma coletiva, sem perder a autonomia de pensamento (finalidade). Esses grupos devem ter regras democráticas de decisão, para que nenhuma voz individual seja silenciada (detalhamento).",
        ["Tema em forma de pergunta: exija uma tese clara já na introdução.",
         "Bom para discutir o lado negativo do grupo (pressão, efeito manada, intolerância), o que enriquece a argumentação.",
         "Os três textos tratam de grupos diferentes (trabalho, esporte, movimento social); peça que o aluno generalize."]),
    com("2013_regular",
        "O tema pede que você discuta os **efeitos** da **Lei Seca** no Brasil: o que mudou depois que a lei passou a punir quem dirige depois de beber. Os textos mostram a relação entre álcool e acidentes (texto I), uma campanha da Polícia Rodoviária Federal (texto II), números de redução de vítimas e de aprovação do bafômetro (texto III) e uma campanha criativa contra beber e dirigir (texto IV). O centro é **efeitos**: discutir resultados (positivos e limites) e o que ainda falta.",
        ["efeitos", "Lei Seca", "implantação", "Brasil"],
        ["Falar de alcoolismo em geral, sem a lei e seus efeitos.",
         "Falar de acidentes de trânsito em geral (excesso de velocidade, celular), sem o álcool.",
         "Explicar o que a lei diz sem discutir os efeitos dela.",
         "Defender a proibição total de bebidas alcoólicas, o que foge do tema."],
        [rep("A Lei 11.705/2008, conhecida como Lei Seca, alterou o Código de Trânsito Brasileiro para endurecer as punições a quem dirige sob efeito de álcool.", SECA),
         rep("A Constituição de 1988 trata a saúde como direito de todos e dever do Estado, garantido por políticas que visem à redução do risco de doença e de outros agravos (art. 196). A redução das mortes no trânsito é um desses agravos evitáveis.", CF)],
        "Os Detrans e as polícias rodoviárias, em parceria com as prefeituras (agente), devem ampliar as blitze da Lei Seca para todos os municípios, inclusive os do interior (ação), com mais bafômetros, operações em horários e locais de maior risco e divulgação dos resultados (meio), a fim de que a punição seja percebida como certa e o efeito da lei não se limite às grandes cidades (finalidade). As campanhas devem incluir alternativas práticas, como transporte público noturno e o hábito do “motorista da vez” (detalhamento).",
        ["O tema é “efeitos”: cobre dos alunos resultados concretos (os do texto III) e uma análise dos limites (fiscalização desigual, sensação de impunidade).",
         "A Lei 12.760/2012 (a “nova Lei Seca”) endureceu as regras e ampliou os meios de prova; vale apresentar como desdobramento.",
         "Cuidado com propostas que desrespeitam direitos humanos (por exemplo, punições físicas)."]),
    com("2013_reaplicacao",
        "O tema pede que você discuta o **cooperativismo como alternativa social**: como a organização em cooperativas (trabalhadores que se unem como donos do próprio negócio) pode gerar renda, inclusão e desenvolvimento. Os textos trazem o Ano Internacional das Cooperativas (2012) proclamado pela ONU (texto I), cartazes sobre cooperativas e doação de lixo reciclável (textos II e III) e o depoimento de um catador cooperado que vê seu trabalho como digno e importante para o planeta (texto IV). O centro é a palavra **alternativa**: alternativa a quê (desemprego, exploração, exclusão) e com que limites.",
        ["cooperativismo", "alternativa social", "inclusão", "trabalho"],
        ["Falar só de reciclagem e meio ambiente, sem o cooperativismo.",
         "Falar de empreendedorismo individual, que é o oposto da cooperação.",
         "Descrever o que é uma cooperativa sem discutir por que ela é alternativa social.",
         "Tratar cooperativa como empresa comum, sem a gestão coletiva e democrática."],
        [rep("A Lei 5.764/1971 define a Política Nacional de Cooperativismo e o regime jurídico das sociedades cooperativas no Brasil.", COOP),
         rep("A Constituição de 1988 determina que a lei apoiará e estimulará o cooperativismo e outras formas de associativismo (art. 174, § 2º).", CF)],
        "As prefeituras, em parceria com o Sebrae e com universidades (agente), devem apoiar a criação e o fortalecimento de cooperativas de trabalhadores, em especial de catadores de recicláveis (ação), oferecendo formação em gestão, galpões equipados e contratos de coleta seletiva com o município (meio), a fim de gerar renda estável e trabalho digno para pessoas excluídas do mercado formal (finalidade). A coleta seletiva municipal deve dar preferência à contratação dessas cooperativas (detalhamento).",
        ["Explique aos alunos o que é cooperativa (gestão democrática, um voto por associado, divisão dos resultados) antes da escrita; muitos confundem com ONG ou empresa.",
         "O depoimento do catador (texto IV) é bom para discutir dignidade no trabalho e invisibilidade social.",
         "A Política Nacional de Resíduos Sólidos (Lei 12.305/2010) prevê a integração dos catadores na coleta seletiva, ligação útil para a proposta de intervenção."]),
    com("2014_regular",
        "O tema pede que você discuta a **publicidade dirigida às crianças** no Brasil: se deve ser permitida, limitada ou proibida, e por quê. Os textos mostram a resolução de 2014 do Conanda, que considerou abusiva a publicidade infantil e gerou disputa entre ONGs e empresas (texto I), como outros países tratam o assunto, com proibições totais e parciais (texto II), e a defesa de preparar a criança para entender a publicidade (texto III). O centro é a expressão **“em questão”**: o tema é polêmico, e você precisa tomar posição.",
        ["publicidade infantil", "criança", "Brasil", "em questão"],
        ["Falar de consumismo em geral, sem foco na criança.",
         "Falar de obesidade infantil sem ligar à publicidade.",
         "Escrever sobre publicidade em geral ou sobre adolescentes.",
         "Não tomar posição sobre a questão (permitir, limitar ou proibir)."],
        [rep("A Resolução 163/2014 do Conanda considera abusivo direcionar à criança publicidade com intenção de persuadi-la ao consumo usando, por exemplo, linguagem infantil, efeitos especiais e excesso de cores, e também a publicidade dentro de creches e escolas.", CONANDA),
         rep("O Código de Defesa do Consumidor proíbe a publicidade abusiva e inclui entre os exemplos a que se aproveita da deficiência de julgamento e experiência da criança (art. 37, § 2º).", CDC37)],
        "O Congresso Nacional (agente) deve transformar em lei os limites à publicidade dirigida às crianças (ação), proibindo propagandas para menores de 12 anos em programas e canais infantis e dentro das escolas, com fiscalização dos Procons e multas proporcionais ao faturamento das empresas (meio), a fim de proteger a criança, que ainda não distingue informação de persuasão, do estímulo ao consumismo (finalidade). As escolas devem complementar a medida com educação para o consumo e leitura crítica da publicidade (detalhamento).",
        ["Tema polêmico: exija tese clara (proibir, restringir ou educar). As melhores redações articulam regulação e educação para o consumo.",
         "O debate sobre a força jurídica da Resolução 163 (se ela obriga ou só orienta) é bom para alunos avançados.",
         "Atualização: influenciadores digitais mirins e publicidade em vídeos para crianças trazem a questão para as redes sociais."]),
    com("2014_reaplicacao",
        "O tema pede que você interprete o que os **“rolezinhos”** representam como **fenômeno social**: encontros marcados pelas redes sociais por jovens da periferia em shoppings, no fim de 2013 e início de 2014. Os textos mostram a origem dos encontros entre fãs de funk (texto I), uma charge que ironiza a exigência de identidade e extrato bancário para entrar no shopping (texto II) e o funk ostentação, que celebra o consumo e o luxo (texto III). O centro é **“representa”**: o que o fenômeno revela sobre juventude, consumo, desigualdade, preconceito e uso do espaço urbano.",
        ["rolezinhos", "fenômeno social", "representa", "juventude"],
        ["Narrar os rolezinhos sem interpretar o que eles representam.",
         "Tratar os rolezinhos só como caso de polícia ou de arrastão, sem discutir exclusão e preconceito.",
         "Falar só de funk ou só de consumismo, sem ligar ao fenômeno.",
         "Falar de shoppings ou de segurança pública em geral."],
        [rep("A Constituição de 1988 garante a todos a livre locomoção em tempo de paz (art. 5º, XV), a reunião pacífica em locais abertos ao público (art. 5º, XVI) e a igualdade perante a lei, sem distinção de qualquer natureza (art. 5º, caput).", CF),
         rep("O Estatuto da Juventude (Lei 12.852/2013), sancionado meses antes dos rolezinhos, reconhece aos jovens de 15 a 29 anos direitos como o direito à cultura, ao lazer, à diversidade e ao território e à mobilidade.", JUV)],
        "As prefeituras, em parceria com coletivos de jovens da periferia (agente), devem criar e manter espaços públicos de lazer e cultura nos bairros periféricos (ação), como praças equipadas, centros culturais e eventos de música e dança organizados com os próprios jovens (meio), a fim de garantir o direito ao lazer e à cidade e reduzir a exclusão que leva esses jovens a buscar o shopping como único espaço de encontro (finalidade). Em paralelo, os órgãos de defesa do consumidor devem fiscalizar práticas discriminatórias na entrada de estabelecimentos (detalhamento).",
        ["O tema pede interpretação (“o que representa”): cobre leituras sociológicas, como direito à cidade, consumo como forma de pertencimento e preconceito de classe e de cor.",
         "A charge (texto II) ironiza a seleção de quem pode entrar no shopping: bom gancho para discutir discriminação no espaço privado de uso coletivo.",
         "Cuidado com redações que tratam os jovens só como ameaça: isso pode levar a propostas que desrespeitam os direitos humanos."]),
]

for c in C:
    (DEST / f"{c['id']}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"{len(C)} comentários gravados em {DEST}")

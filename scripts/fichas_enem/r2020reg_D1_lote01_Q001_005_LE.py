#!/usr/bin/env python3
"""ENEM 2020, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 1 a 5 (inglês e espanhol)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_regular_D1_CD1"
ING, ESP = "Língua Inglesa", "Língua Espanhola"
LE = "Língua estrangeira: leitura e gramática (complemento)"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
PSOC = "produção literária e processo social"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2020/primeiro-dia/{s}/"
AG = "https://agenciabrasil.ebc.com.br/educacao/noticia/2021-01/inep-corrige-duas-respostas-do-gabarito-oficial-do-enem"

SLUG = {
    "1i": "os-recursos-usados-nesse-poster-de-divulgacao-de-uma-campanha-levam-o-leitor-refletir-sobre",
    "2i": "nesse-poster-de-divulgacao-de-uma-campanha-que-aborda-diversidade-e-inclusao",
    "4i": "no-poema-de-robert-frost-palavras-fault-e-blame-revelam",
    "5i": "passagem-romance-da-escritora-nigeriana-traz-um-dialogo-entre-duas-mulheres-negras",
    "1e": "ruben-blades-e-um-compositor-panamenho-de-cancoes-socialmente-engajadas-o-titulo-pablo-pueblo",
    "3e": "nessa-resenha-critica-acerca-filme-relatos-salvajes-o-autor-evidencia-o",
    "4e": "ao-abandonar-expropriacao-de-territorios-mexicanos-pelos-estados-unidos",
    "5e": "no-texto-no-qual-e-narrada-visita-casa-de-uma-personagem-expressao",
}
URL = {k: DESC.format(s=s) for k, s in SLUG.items()}
# a página da questão 3 de inglês apareceu na busca sem a barra final
URL["3i"] = "https://descomplica.com.br/gabarito-enem/questoes/2020/primeiro-dia/o-escritor-nigeriano-chinua-achebe-traz-uma-reflexao-sobre-situacao-dos"
for k, u in URL.items():
    lingua = "inglês" if k.endswith("i") else "espanhol"
    novo(f"desc{k}", f"Resolução da questão {k[:-1]} de {lingua} (Descomplica)", u, "comentario")
# páginas da Plataforma Assaad que a busca associou a cada questão
ASS = {"1i": "https://plataformaassaad.com.br/?p=11295", "2i": "https://plataformaassaad.com.br/?p=11340",
       "3i": "https://plataformaassaad.com.br/questao-03-caderno-azul-do-enem-2020-dia-1-ingles/",
       "4i": "https://plataformaassaad.com.br/?p=11354", "5i": "https://plataformaassaad.com.br/?p=11369",
       "1e": "https://plataformaassaad.com.br/?p=11497", "2e": "https://plataformaassaad.com.br/?p=11505",
       "3e": "https://plataformaassaad.com.br/?p=11509", "5e": "https://plataformaassaad.com.br/?p=11539"}
for k, u in ASS.items():
    lingua = "inglês" if k.endswith("i") else "espanhol"
    novo(f"ass{k}", f"Questão {k[:-1]} de {lingua}: resolução comentada (Plataforma Assaad)", u, "comentario")
novo("agbr", "Inep corrige duas respostas do gabarito oficial do Enem (Agência Brasil, jan. 2021)", AG, "artigo")


def fontes(k, *extra):
    base = tuple(u for u in (URL.get(k), ASS.get(k)) if u)
    return base + tuple(extra)


F = {
    "1-ingles": mc(
        "O pôster mostra o rosto de uma mulher com a boca coberta por uma **caixa de busca** da internet. Ao digitar \"women shouldn't\" (mulheres não deveriam), aparecem sugestões automáticas: \"have rights\" (ter direitos), \"vote\" (votar), \"work\" (trabalhar), \"box\" (lutar boxe). Embaixo, a frase da campanha: \"women shouldn't suffer from discrimination anymore\" (mulheres não deveriam mais sofrer discriminação).\n\nA pergunta: os recursos do pôster levam o leitor a refletir sobre a necessidade de quê?",
        "As sugestões automáticas da busca refletem o que muita gente pesquisa: frases que negam direitos às mulheres. A caixa \"tapa a boca\" da mulher, como se esse preconceito a silenciasse. A frase final vira o jogo: o que as mulheres não deveriam é **sofrer discriminação**. O pôster critica **o tipo de tratamento dado à mulher**. Resposta **A**.",
        {"B": "Nada no pôster avalia como a mulher trabalha; \"work\" aparece como um direito negado, não como desempenho.",
         "C": "O pôster não fala de excesso de tarefas (dupla jornada); fala de preconceito.",
         "D": "É a armadilha da barra de busca. As \"pesquisas\" ali são buscas de internet preconceituosas, não estudos sobre direitos que mereçam análise.",
         "E": "Quem é criticado é quem escreve essas frases, não a mulher. Ela é a vítima do preconceito."},
        "Em cartazes de campanha, leia a **frase final** (o slogan): ela costuma dizer qual é a mensagem. Aqui: \"women shouldn't suffer from discrimination anymore\".",
        [rec("desc1i", "correta", "Descomplica"), rec("ass1i", "D", "Plataforma Assaad")],
        [cl(ING, LE, "Compreensão global do texto", "Pôster de campanha contra a discriminação da mulher (autocompletar da busca)"),
         cl(ING, ARG, "relação entre usos e propósitos comunicativos", "Linguagem verbal e não verbal a serviço da crítica social")],
        "**Objetivo:** reconhecer a finalidade de um pôster de campanha que combina imagem e texto.\n\n**O que facilita:** o slogan final é explícito (\"discrimination\").\n\n**O que dificulta:** a barra de busca pode levar o aluno a pensar em \"pesquisas\" no sentido de estudos (alternativa D).\n\n**Dados do INEP:** habilidade H7 de Linguagens; dificuldade fácil (nota equivalente 549).",
        "Mostre a turma como funciona o autocompletar de um buscador e discuta: por que as sugestões refletem o que outras pessoas pesquisam? O que isso revela sobre preconceitos de uma sociedade?",
        "Debates sobre vieses de algoritmos (buscadores e inteligência artificial que reproduzem preconceitos) seguem atuais e ajudam a ler a campanha.",
        recp("desc1i", "ass1i"),
        fontes("1i")),
    "2-ingles": mc(
        "O pôster da campanha (Office of Diversity & Inclusion da universidade CSU Chico) tem o título \"WE'RE A CULTURE, NOT A COSTUME\" (somos uma cultura, não uma fantasia). Quatro jovens de origens diferentes (negra, asiática, latina e indígena) seguram fotos de pessoas vestidas com **fantasias** que imitam sua cultura (sombreiro e poncho, roupa de \"índio\", quimono sensualizado). No meio: \"This is NOT Who We Are, and this is NOT OK\" (isso não é quem somos, e isso não está certo).\n\nA pergunta: a interação entre texto e imagem faz referência a qual ato?",
        "As fantasias reduzem culturas inteiras a uma caricatura de poucos traços (o mexicano de sombreiro, o indígena de penas). Os jovens dizem que **aquilo não os representa**. Transformar um povo em caricatura simplificada é **estereotipar**. Resposta **A**.",
        {"B": "A estereotipação pode levar à discriminação, mas o pôster não mostra hábitos sendo discriminados; mostra culturas sendo reduzidas a fantasia.",
         "C": "Não há menção a expulsar ou barrar imigrantes.",
         "D": "O pôster não fala de beleza, e sim de representação cultural.",
         "E": "\"Desvalorizar\" é genérico. O ato específico mostrado (fantasia que imita um povo) é o estereótipo."},
        "Associe a palavra-chave do pôster (*costume*, fantasia) ao conceito: fantasia de um povo = **estereótipo**.",
        [rec("desc2i", "correta", "Descomplica"), rec("ass2i", "B", "Plataforma Assaad")],
        [cl(ING, LE, "Aspectos culturais e interculturalidade", "Estereótipos culturais em fantasias (apropriação cultural)"),
         cl(ING, LE, "Compreensão global do texto", "Relação entre fotos e slogan em pôster de campanha")],
        "**Objetivo:** relacionar elementos verbais e não verbais para identificar o tema de uma campanha.\n\n**O que facilita:** o título \"culture, not a costume\" e as fotos de fantasias.\n\n**O que dificulta:** B e E também falam de preconceito; é preciso achar o ato **específico** (estereotipar).\n\n**Dados do INEP:** habilidade H8 de Linguagens; dificuldade fácil (nota equivalente 521).",
        "Antes do Carnaval, discuta com a turma fantasias que imitam povos (\"índio\", \"nega maluca\") e por que elas são criticadas. Ligue ao conceito de estereótipo.",
        "O debate sobre fantasias de carnaval e apropriação cultural volta todo ano no Brasil e nos Estados Unidos (Halloween).",
        recp("desc2i", "ass2i"),
        fontes("2i")),
    "3-ingles": mc(
        "No poema \"A Mother in a Refugee Camp\", o nigeriano Chinua Achebe descreve um campo de refugiados depois da guerra civil (Biafra): o ar pesado com **cheiro** de diarreia, crianças com costelas à mostra e barrigas inchadas. Uma mãe, diferente das outras que já desistiram, dá banho no filho, penteia o pouco cabelo cor de ferrugem que resta na cabeça dele e o reparte com cuidado. Antes, era um gesto banal de todo dia; agora, é \"como pôr flores num túmulo pequenino\".\n\nA pergunta: a reflexão é construída pela representação de uma mãe, explorando o quê?",
        "O poema é feito de **sensações**: o cheiro (*odors of diarrhea*), a visão dos corpos magros, o tato (esfregar o filho com as mãos, pentear o cabelo). São **impressões sensoriais experimentadas no ambiente** do campo, que fazem o leitor sentir a situação. Resposta **E**.",
        {"A": "O poema não fala de doações nem de orgulho por não pedir ajuda; o \"orgulho\" é a lembrança de ser mãe.",
         "B": "\"Madonna and Child\" (a Virgem com o Menino) é só uma comparação no primeiro verso; o poema não descreve uma obra de arte.",
         "C": "A criança está morrendo, mas o poema não fala de diagnóstico de doença nem de aceitação dele.",
         "D": "O túmulo é uma comparação (\"like putting flowers on a tiny grave\"): o filho ainda está vivo, nos braços dela, e não há visita a cemitério."},
        "Em poemas descritivos, marque as palavras ligadas aos **cinco sentidos** (cheiro, visão, toque). Elas mostram como o poeta constrói a cena.",
        [rec("desc3i", "correta", "Descomplica"), rec("ass3i", "D", "Plataforma Assaad")],
        [cl(ING, LIT, GEN, "Imagens sensoriais em poema sobre campo de refugiados"),
         cl(ING, LIT, PSOC, "Guerra de Biafra e refugiados na poesia de Chinua Achebe")],
        "**Objetivo:** reconhecer o recurso expressivo dominante de um poema.\n\n**O que facilita:** as imagens de cheiro e de corpo são fortes.\n\n**O que dificulta:** o vocabulário é difícil (*waddling*, *bottoms*, *skull*) e as comparações (Madonna, túmulo) atraem para B e D. Foi a questão mais difícil do bloco de inglês.\n\n**Dados do INEP:** habilidade H8 de Linguagens; dificuldade dificílima (nota equivalente 719).",
        "Leia o poema em voz alta e peça que os alunos sublinhem em cores diferentes o que se vê, o que se cheira e o que se toca. Depois discuta o verso final.",
        "A ONU (ACNUR) registra recordes de pessoas deslocadas por guerras nos últimos anos; o poema ajuda a dar rosto a esses números.",
        recp("desc3i", "ass3i"),
        fontes("3i")),
    "4-ingles": mc(
        "No poema \"A Minor Bird\", de Robert Frost, o eu lírico conta que já desejou que um pássaro fosse embora e parasse de cantar o dia todo perto de sua casa; chegou a bater palmas da porta para espantá-lo. Depois reconhece: \"**The fault** must partly have been in me\" (a culpa deve ter sido em parte minha) e \"The bird was not **to blame** for his key\" (o pássaro não tinha culpa pelo seu tom). E conclui que há algo errado em querer calar qualquer canção.\n\nA pergunta: o que as palavras *fault* e *blame* revelam?",
        "*Fault* e *blame* falam de culpa. O eu lírico tira a culpa do pássaro (cantar é da natureza dele) e assume parte dela. Ele passa da irritação à **sensibilização com relação à natureza do pássaro**. Resposta **D**.",
        {"A": "Ele não fala em cuidar do pássaro; a culpa é por ter querido silenciá-lo.",
         "B": "Ele quis espantar o pássaro (bater palmas), não matá-lo.",
         "C": "O incômodo era o **canto**, não o silêncio.",
         "E": "É a armadilha. A irritação aparece na primeira metade, mas *fault* e *blame* marcam a mudança: ele reconhece o erro."},
        "Quando o poema tem uma virada, a resposta costuma estar **depois** dela. Aqui, a virada vem com \"The fault must partly have been in me\".",
        [rec("desc4i", "correta", "Descomplica"), rec("ass4i", "E", "Plataforma Assaad")],
        [cl(ING, LE, "Vocabulário e expressões em contexto", "Fault e blame: culpa e mudança de atitude do eu lírico"),
         cl(ING, LIT, GEN, "Poema lírico de Robert Frost: conflito interno e reflexão")],
        "**Objetivo:** atribuir sentido a palavras no contexto de um poema.\n\n**O que facilita:** o poema é curto e o vocabulário de culpa é conhecido.\n\n**O que dificulta:** a primeira metade descreve irritação, o que atrai para E.\n\n**Dados do INEP:** habilidade H5 de Linguagens; dificuldade difícil (nota equivalente 634).",
        "Peça que a turma divida o poema em duas partes (antes e depois de \"The fault\") e dê um sentimento a cada uma.",
        "O poema conversa com debates atuais sobre convivência com animais urbanos e poluição sonora: quem incomoda quem?",
        recp("desc4i", "ass4i"),
        fontes("4i")),
    "5-ingles": mc(
        "No trecho de *Americanah*, de Chimamanda Ngozi Adichie, a cabeleireira Aisha sugere a Ifemelu uma cor de aplique mais escura e pergunta por que ela não usa **relaxante** (alisamento). Ifemelu responde: \"I like my hair the way God made it\" (gosto do meu cabelo do jeito que Deus o fez), penteia o próprio cabelo crespo e diz que não é difícil se for bem hidratado, no tom de quem tenta convencer outras mulheres negras a usar o cabelo natural. Aisha bufa: não entende quem prefere sofrer penteando o cabelo natural.\n\nA pergunta: o posicionamento da cliente é sustentado por argumentos que revelam o quê?",
        "Ifemelu recusa as sugestões de Aisha (a cor \"mais bonita\", o relaxante) e defende o cabelo natural, até tentando convencer outras mulheres. Ela se opõe ao padrão do cabelo alisado. Isso revela **uma atitude de resistência**. Resposta **C**.",
        {"A": "É o contrário: o padrão de beleza (cabelo alisado) é o que Aisha defende e Ifemelu recusa.",
         "B": "O texto não marca diferença de idade entre as duas; o conflito é de visão sobre o cabelo.",
         "D": "Nada no texto mostra imaturidade: Ifemelu argumenta com calma e convicção. (Essa alternativa constou por engano no gabarito divulgado e foi corrigida pelo Inep; veja a análise.)",
         "E": "Ifemelu não está mudando; ela já usa o cabelo natural há tempo e tenta convencer outras."},
        "Repare no verbo que descreve Ifemelu: ela tenta **convencer** outras mulheres. Quem defende uma posição contra o padrão está resistindo a ele.",
        [rec("desc5i", "correta", "Descomplica"), rec("ass5i", "A", "Plataforma Assaad"), rec("agbr", "analise", "Agência Brasil")],
        [cl(ING, LE, "Aspectos culturais e interculturalidade", "Cabelo crespo natural como resistência ao padrão de beleza"),
         cl(ING, LIT, PSOC, "Americanah: identidade e relações étnico-raciais")],
        "**Objetivo:** identificar a posição de uma personagem a partir dos argumentos que ela usa num diálogo.\n\n**O que facilita:** a frase \"I like my hair the way God made it\" e a palavra *proselytizer*.\n\n**O que dificulta:** o texto é longo; quem não entende *relaxer* pode se perder.\n\n**Polêmica do gabarito:** segundo a Agência Brasil, o gabarito divulgado em janeiro de 2021 trazia a letra D (\"imaturidade\") para essa questão; após críticas, o Inep corrigiu para C e atribuiu o erro a uma inconsistência no material. O gabarito oficial usado aqui é **C**.\n\n**Dados do INEP:** habilidade H6 de Linguagens; dificuldade mediana (nota equivalente 583).",
        "Use a polêmica do gabarito para discutir com a turma por que a alternativa D seria ofensiva e como a leitura atenta do texto a descarta.",
        "A valorização do cabelo crespo natural e a chamada transição capilar cresceram no Brasil na última década; a Lei 14.532/2023 equiparou a injúria racial ao racismo.",
        recp("desc5i", "ass5i", "agbr"),
        fontes("5i", AG)),
    "1-espanhol": mc(
        "A canção \"Pablo Pueblo\", do panamenho Rubén Blades, mostra um homem que volta cansado do trabalho, em silêncio, para o bairro de sempre (o poste da esquina, o lixo, o barulho da cantina). Na entrada escura, vê nas paredes os velhos **cartazes políticos** que prometiam futuros, e no rosto dele aparece \"a decepção da espera\".\n\nA pergunta: o título *Pablo Pueblo* (Pablo Povo), junto com a letra, revela uma crítica social ao fazer o quê?",
        "O título junta um nome próprio (Pablo, um indivíduo) com *pueblo* (o povo, o coletivo). A letra mostra esse sujeito diante das promessas políticas não cumpridas. A crítica está em **contrapor a individualidade de um sujeito a uma estrutura social marcada pela decepção com a política**. Resposta **A**.",
        {"B": "A letra mostra a decepção de Pablo; não descreve o problema se espalhando pela comunidade.",
         "C": "A letra não diminui o sofrimento individual; ao contrário, dá destaque a ele.",
         "D": "O silêncio vem do cansaço e da decepção, não de inquietações que ele \"nunca resolve\".",
         "E": "O tom da canção é melancólico; o título não é um apelido engraçado (jocoso)."},
        "Em títulos com jogo de palavras (Pablo/Pueblo), pense no que cada parte representa: um **indivíduo** e um **coletivo**.",
        [rec("desc1e", "correta", "Descomplica"), rec("ass1e", "E", "Plataforma Assaad")],
        [cl(ESP, LIT, PSOC, "Canção engajada de Rubén Blades: indivíduo e promessas políticas"),
         cl(ESP, LE, "Compreensão global do texto", "Efeito de sentido do título Pablo Pueblo")],
        "**Objetivo:** relacionar título e conteúdo de uma canção para reconhecer a crítica social.\n\n**O que facilita:** a estrofe final (\"papeletas que prometían futuros en lides politiqueras\").\n\n**O que dificulta:** B também fala de coletivo; é preciso notar que a letra foca o indivíduo diante da política.\n\n**Dados do INEP:** habilidade H7 de Linguagens; dificuldade mediana (nota equivalente 598).",
        "Toque a canção (salsa dos anos 1970) e peça que os alunos listem os elementos do bairro. Depois discuta: por que o compositor escolheu um nome comum como Pablo?",
        "Rubén Blades, além de cantor, foi candidato à presidência do Panamá (1994) e ministro do Turismo; a desconfiança nas promessas eleitorais segue tema de pesquisas de opinião na América Latina.",
        recp("desc1e", "ass1e"),
        fontes("1e")),
    "2-espanhol": mc(
        "Em \"Los propietarios de la libertad\", o uruguaio Mario Benedetti lembra que, quando Sartre falou em **compromisso** e outros autores em responsabilidade dos intelectuais, os intelectuais latino-americanos assumiram posições claras. Aí começou a \"má imprensa\": os \"pontífices da propaganda\" exaltaram a palavra **liberdade** e atacaram o compromisso. Com ironia, ele diz que, para eles, compromisso é \"a atitude de certos intelectuais cuja carga ideológica prejudica notoriamente sua arte\" e pergunta como eles se atrevem a entrar nas \"províncias do espírito\", que seriam propriedade exclusiva dos \"proprietários da liberdade\".\n\nA pergunta: o autor leva o leitor a perceber o quê?",
        "O texto é **irônico**: Benedetti repete o que dizem os adversários para criticá-los. Ele defende que intelectuais engajados levem suas posições para a obra, e mostra que os \"donos da liberdade\" condenam isso. O que o leitor percebe é que **o compromisso ideológico de alguns intelectuais está refletido em suas obras**. Resposta **C**.",
        {"A": "É a armadilha: a frase \"carga ideológica perjudica su arte\" é a opinião dos adversários, citada com ironia, não a do autor.",
         "B": "O texto fala de ciclos de palavras e atitudes, mas não diz que costumes sociais governam a linguagem.",
         "D": "O autor critica o uso que a propaganda faz da palavra liberdade; não diz que a complexidade do conceito impede o compromisso.",
         "E": "O texto diz o oposto: os intelectuais latino-americanos \"comprendieron dónde estaba el enemigo\" e tomaram posição."},
        "Desconfie de frases que o autor coloca na boca dos outros. Pergunte: **quem diz isso no texto?** O autor ou alguém que ele critica?",
        [rec("ass2e", "correta", "Plataforma Assaad")],
        [cl(ESP, ARG, "formas de apresentação de diferentes pontos de vista", "Ironia de Benedetti contra os 'proprietários da liberdade'"),
         cl(ESP, LIT, PSOC, "Compromisso do intelectual latino-americano e sua obra")],
        "**Objetivo:** reconhecer a posição do autor num texto argumentativo irônico.\n\n**O que facilita:** o título irônico e a pergunta final.\n\n**O que dificulta:** a ironia: o aluno que lê a frase sobre a \"carga ideológica\" ao pé da letra marca A.\n\n**Dados do INEP:** habilidade H7 de Linguagens; dificuldade difícil (nota equivalente 679).\n\n**Fontes:** não encontramos página da Descomplica para esta questão; usamos a resolução da Plataforma Assaad e conferimos a resposta pelo gabarito oficial.",
        "Treine ironia: leia em voz alta o último parágrafo com dois tons (sério e irônico) e pergunte qual combina com o título.",
        "O debate sobre artistas que se posicionam politicamente (e as críticas a eles) aparece em toda eleição no Brasil.",
        recp("ass2e"),
        fontes("2e")),
    "3-espanhol": mc(
        "Na resenha \"La violencia como bella arte\", sobre o filme argentino *Relatos Salvajes* (Damián Szifrón), o crítico diz que o filme mostra uma sociedade doente de indiferença e anestesiada pela raiva. O que mais dói, diverte e comove é a **sensação de reconhecimento**: cada personagem, \"apesar do sotaque argentino, **somos nós**\"; cada insulto já saiu ou sairá da nossa boca. A violência é também uma questão de atitude, um gesto simples, e está \"por todas partes, está dentro\".\n\nA pergunta: o que o autor evidencia?",
        "O centro da resenha é a frase \"somos nosotros\": o espectador se reconhece nos personagens e nos gestos violentos do dia a dia. O autor evidencia o **autorreconhecimento diante dos diversos tipos de comportamento humano frente à violência**. Resposta **E**.",
        {"A": "O riso aparece no fim (\"romper a reír... de simple desesperación\"), mas como reação ao filme, não como fuga da sociedade.",
         "B": "A sociedade do filme é descrita como indolente e anestesiada, mas o foco da resenha é o espectador se reconhecer nela.",
         "C": "O filme faz o contrário: põe a violência diante do espectador.",
         "D": "O sotaque é citado para dizer que, **apesar** dele, os personagens somos nós; não é o foco."},
        "Em resenhas, procure a frase em que o crítico diz **por que** a obra o tocou. Aqui: \"lo que más duele... es la sensación de reconocimiento\".",
        [rec("desc3e", "correta", "Descomplica"), rec("ass3e", "A", "Plataforma Assaad")],
        [cl(ESP, LE, "Compreensão global do texto", "Resenha de Relatos Salvajes: reconhecimento do espectador"),
         cl(ESP, ARG, "função sociocomunicativa do gênero", "Resenha crítica de cinema")],
        "**Objetivo:** identificar a tese central de uma resenha crítica.\n\n**O que facilita:** a expressão \"sensación de reconocimiento\" e o \"somos nosotros\".\n\n**O que dificulta:** o texto tem vocabulário difícil (*putrefacto*, *indolencia*, *damnificados*) e B retoma palavras dele.\n\n**Dados do INEP:** habilidade H6 de Linguagens; dificuldade difícil (nota equivalente 632).",
        "Mostre o trailer do filme e peça que cada aluno conte uma situação cotidiana em que perdeu a paciência. Relacione com o \"somos nosotros\" da resenha.",
        "Brigas de trânsito e ataques de fúria filmados por celular viralizam com frequência e lembram as histórias do filme.",
        recp("desc3e", "ass3e"),
        fontes("3e")),
    "4-espanhol": mc(
        "No poema de R. Sánchez, o eu lírico lembra que suas terras eram Novo México, Colorado, Califórnia, Arizona, Texas; que sua cultura era o *atole*, o *chaquehue* e o \"bom dia\", e seu idioma cantava pelos cânions. E conclui: \"hoje já não sou mexicano nem hispano, nem tampouco americano\", mas \"uma sombra do passado e um esforço para o futuro\".\n\nA pergunta: ao abordar a perda de territórios mexicanos para os Estados Unidos, o eu lírico revela o quê?",
        "Depois que essas terras passaram para os Estados Unidos, o eu lírico perdeu a referência: não se sente mexicano, nem hispano, nem americano. Ele vive entre o passado e o futuro. Isso é um **sentimento de conflito de identidades**. Resposta **E**.",
        {"A": "Ele fala com carinho da língua dos antepassados (\"mi idioma cantaba\"); não a rejeita.",
         "B": "Ele diz que **não** é americano; não há desejo de pertencer aos Estados Unidos.",
         "C": "As tradições aparecem no passado (\"era\"); o poema mostra perda, não certeza de manutenção.",
         "D": "Não há proposta de um mundo unificado; o eu lírico fala da própria divisão."},
        "Versos com \"ni... ni... ni tampoco\" negam várias identidades ao mesmo tempo: sinal de **conflito de identidade**.",
        [rec("desc4e", "correta", "Descomplica")],
        [cl(ESP, LIT, PSOC, "Identidade chicana após a perda de territórios mexicanos para os EUA"),
         cl(ESP, LE, "Aspectos culturais e interculturalidade", "Cultura mexicana no sudoeste dos Estados Unidos")],
        "**Objetivo:** reconhecer o sentimento do eu lírico num poema ligado a um contexto histórico.\n\n**O que facilita:** os versos \"ya no soy mejicano ni hispano ni tampoco americano\".\n\n**O que dificulta:** o vocabulário regional (*atole*, *chaquehue*) pode assustar, mas não é necessário para responder.\n\n**Dados do INEP:** habilidade H8 de Linguagens; dificuldade mediana (nota equivalente 574).",
        "Mostre num mapa os territórios que o México perdeu para os Estados Unidos em 1848 (Tratado de Guadalupe Hidalgo) e leia o poema depois.",
        "A imigração mexicana e a fronteira com os Estados Unidos seguem no centro da política norte-americana.",
        recp("desc4e"),
        fontes("4e")),
    "5-espanhol": mc(
        "No trecho de *El héroe de la familia*, de H. Sánchez, o tio Camarillo chega cansado à casa de Elisenda Morales. Os dois se sentam no corredor, ela apaga parte da luz, e o narrador conta: foi a primeira vez em muito tempo que deixaram de lado o assunto dos aluguéis \"para **entrar con pies de plomo** en el espinoso terreno de las confidencias\" (o terreno espinhoso das confidências).\n\nA pergunta: a que se refere a expressão \"entrar con pies de plomo\"?",
        "Andar com \"pés de chumbo\" é andar devagar, pisando com cuidado. A expressão vem junto de \"terreno espinhoso das confidências\" (assuntos pessoais, delicados). Ela indica **cuidado para tratar de assuntos íntimos**. Resposta **E**.",
        {"A": "\"Pés de chumbo\" indica cautela, não determinação.",
         "B": "Não há insensibilidade: os dois entram no assunto com delicadeza.",
         "C": "As questões financeiras (as rendas) foram justamente **deixadas de lado** naquela noite.",
         "D": "O texto não fala em resolver problemas de família; fala em confidências."},
        "Expressões idiomáticas se entendem pelo **contexto**: veja a palavra que vem depois (\"confidencias\").",
        [rec("desc5e", "correta", "Descomplica"), rec("ass5e", "C", "Plataforma Assaad")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Entrar con pies de plomo: agir com cautela"),
         cl(ESP, LIT, GEN, "Narrativa: construção de clima de intimidade entre personagens")],
        "**Objetivo:** atribuir sentido a uma expressão idiomática pelo contexto.\n\n**O que facilita:** a expressão tem equivalente parecido em português (\"pisar em ovos\").\n\n**O que dificulta:** a menção às rendas pode puxar para C.\n\n**Dados do INEP:** habilidade H5 de Linguagens; dificuldade mediana (nota equivalente 575).",
        "Faça uma lista de expressões com partes do corpo em espanhol e português (pies de plomo / pisar em ovos) e peça que os alunos expliquem cada uma.",
        "Sem gancho de atualidade direto; vale relacionar com o cuidado ao tratar de temas pessoais nas redes sociais.",
        recp("desc5e", "ass5e"),
        fontes("5e")),
}

salvar(PROVA, F)

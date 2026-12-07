#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 1 a 5 (inglês e espanhol)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D1_CD1"
ING, ESP = "Língua Inglesa", "Língua Espanhola"
LE = "Língua estrangeira: leitura e gramática (complemento)"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2023/enem-dia-1-prova-azul-05-11-2023-dia-1-azul/questao-{n}-{l}-dia-1-azul-enem-2023"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/1dia/enem2023_1dia.pdf"
ASS = "https://plataformaassaad.com.br/questao-0{n}-caderno-azul-do-enem-2023-{l}/"

novo("obj", "Resolução comentada do 1º dia do ENEM 2023 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    "1i": "esse-cartaz-de-campanha-sugere-que",
    "2i": "nesse-poema-expressao-no-man-island-ressalta-oa",
    "3i": "ao-retratar-trajetoria-de-refugiados-o-poema-recorre-imagem-de-viagem-maritima-para-destacar-o",
    "4i": "nesse-poema-de-tato-laviera-o-eu-lirico-destaca-uma",
    "5i": "ao-retratar-o-ambiente-de-trabalho-em-um-escritorio-esse-cartum-tem-por-objetivo",
    "1e": "o-filme-como-estrellas-en-la-tierra-aborda-o-tema-da-dislexia-relacionando-o-cartaz-filme-com",
    "3e": "nesse-poema-o-eu-poetico-enaltece",
    "4e": "nesse-texto-expressao-cortina-de-humo-revela-que-o-manipulador",
    "5e": "letra-da-cancao-que-quede-claro-da-banda-cubana-orishas-revela-oa",
}
for k, s in SLUG.items():
    lingua = "inglês" if k.endswith("i") else "espanhol"
    novo(f"desc{k}", f"Resolução da questão {k[:-1]} de {lingua} (Descomplica)", DESC.format(s=s), "comentario")
for n in range(1, 6):
    for l, lingua in (("ingles", "inglês"), ("espanhol", "espanhol")):
        novo(f"pol{n}{l[0]}", f"Questão {n} de {lingua}, caderno azul: gabarito e resolução (Poliedro)", POL.format(n=n, l=l), "comentario")
for n, l in ((1, "ingles"), (2, "ingles"), (3, "ingles"), (5, "ingles"), (1, "espanhol")):
    lingua = "inglês" if l == "ingles" else "espanhol"
    novo(f"ass{n}{l[0]}", f"Questão {n} de {lingua}: resolução comentada (Plataforma Assaad)", ASS.format(n=n, l=l), "comentario")
novo("g1_4i", "Correção em vídeo da questão sobre o poema Spanglish (g1)", "https://g1.globo.com/educacao/enem/video/enem-2023-correcao-da-questao-de-ingles-sobre-poema-tato-laviera-spanglish-12088933.ghtml", "video")
novo("g1_1e", "Correção em vídeo da questão sobre o filme Como estrellas en la tierra (g1)", "https://g1.globo.com/educacao/enem/video/enem-2023-correcao-da-questao-de-espanhol-sobre-filme-como-estrellas-en-la-tierra-12088938.ghtml", "video")
novo("desperdicio", "Desperdício de alimentos", "https://pt.wikipedia.org/wiki/Desperd%C3%ADcio_de_alimentos", "wikipedia")
novo("dia_desperdicio", "Dia Internacional de Conscientização sobre Perda e Desperdício de Alimentos", "https://pt.wikipedia.org/wiki/Dia_Internacional_de_Conscientiza%C3%A7%C3%A3o_sobre_Perda_e_Desperd%C3%ADcio_de_Alimentos", "wikipedia")
novo("donne", "John Donne", "https://pt.wikipedia.org/wiki/John_Donne", "wikipedia")
novo("refugiado", "Refugiado", "https://pt.wikipedia.org/wiki/Refugiado", "wikipedia")
novo("spanglish", "Spanglish", "https://pt.wikipedia.org/wiki/Spanglish", "wikipedia")
novo("dislexia", "Dislexia", "https://pt.wikipedia.org/wiki/Dislexia", "wikipedia")
novo("orishas", "Orishas (grupo cubano de hip-hop)", "https://pt.wikipedia.org/wiki/Orishas", "wikipedia")


def fontes(*extra):
    return tuple(extra) + (OBJ,)


F = {
    "1-ingles": mc(
        "O cartaz mostra uma montanha de frutas e legumes jogados num aterro, com um trator ao fundo. O título é **\"Food for thought\"** e o texto diz: o norte-americano médio joga fora 300 libras de comida por ano, o que faz da comida o **maior componente dos aterros** do país. E termina com um pedido: coma as sobras e guarde os perecíveis na geladeira, porque **a Terra conta com isso**.\n\nA pergunta: o que o cartaz sugere?",
        "O cartaz liga duas coisas: **jogar comida fora** e **encher aterros**. O pedido final (\"the Earth is counting on it\") mostra que o problema é ambiental: o desperdício de alimentos **degrada o meio ambiente**. Resposta **B**.\n\nO título é um jogo de palavras: *food for thought* é uma expressão que significa \"algo para refletir\", e aqui a comida (*food*) é literalmente o assunto.",
        {"A": "O cartaz cita os aterros (*landfills*) como **problema**, não pede que sejam ampliados. A proposta é reduzir o lixo, não abrir espaço para mais lixo.",
         "C": "Mercados e doações não aparecem no texto. O pedido é dirigido a cada pessoa: comer as sobras e guardar bem os alimentos.",
         "D": "A alternativa joga com o título (*thought* = pensamento), mas o cartaz não fala de fome nem de nutrição: fala de comida que vai para o lixo.",
         "E": "O texto manda guardar os perecíveis na geladeira, ou seja, supõe que as casas **têm** geladeira. Não fala de falta do aparelho."},
        "Em cartaz de campanha, procure o **pedido final** (o que o leitor deve fazer) e o **motivo** dado. Aqui: coma as sobras (pedido) porque a Terra depende disso (motivo ambiental).",
        [rec("desperdicio", "correta"), rec("ass1i", "D", "Plataforma Assaad"), rec("desc1i", "analise", "Descomplica")],
        [cl(ING, LE, "Compreensão global do texto", "Cartaz de campanha contra o desperdício de alimentos"),
         cl(ING, ARG, "função sociocomunicativa do gênero", "Cartaz de campanha: dado estatístico + apelo ao leitor")],
        "**Objetivo:** reconhecer a mensagem central de um cartaz de campanha que combina imagem, dado numérico e apelo.\n\n**O que facilita:** a imagem do aterro cheio de comida e o vocabulário transparente (*food*, *contributor*, *Earth*).\n\n**O que dificulta:** o título *Food for thought* pode levar à alternativa D para quem traduz palavra por palavra (\"comida para o pensamento\").\n\n**Dados do INEP:** habilidade H6 de Linguagens; dificuldade fácil (nota equivalente 523).",
        "Peça que a turma reescreva o cartaz para a realidade da escola (o que sobra do lanche ou da merenda). Aproveite para explicar a expressão *food for thought* e outras expressões em que comida vira metáfora (*piece of cake*, *spill the beans*).",
        "Desde 2020 a ONU marca em 29 de setembro o Dia Internacional de Conscientização sobre Perda e Desperdício de Alimentos. O tema liga fome, clima (comida apodrecendo em aterros gera gases de efeito estufa) e consumo consciente.",
        recp("desperdicio", "dia_desperdicio", "obj"),
        fontes(ASS.format(n=1, l="ingles"), DESC.format(s=SLUG["1i"]), POL.format(n=1, l="ingles"))),
    "2-ingles": mc(
        "O trecho é de John Donne, poeta inglês do século XVII: \"Nenhum homem é uma ilha, inteiro em si mesmo; todo homem é um pedaço do continente, uma parte do todo. [...] A morte de qualquer homem me diminui, porque eu estou envolvido na humanidade.\"\n\nA pergunta: o que a expressão *No man is an island* ressalta?",
        "Uma ilha é um pedaço de terra **separado** de tudo. Dizer que ninguém é uma ilha é dizer que ninguém vive isolado: cada pessoa é \"um pedaço do continente\". O fecho confirma: a morte de qualquer um me diminui porque **eu faço parte da humanidade**. A expressão ressalta a **ideia de conexão** entre as pessoas. Resposta **B**.",
        {"A": "A morte aparece no poema, mas como prova da ligação entre as pessoas (\"me diminui\"), não como algo temido.",
         "C": "É o contrário: a ilha seria a imagem da solidão, e o poema **nega** que alguém seja uma ilha.",
         "D": "Não há devastação no texto. A imagem geográfica (ilha, continente) serve para falar de pertencimento, não de destruição.",
         "E": "É a armadilha da questão. Sentir a morte do outro parece empatia, mas o poema não diz que **devemos** ter empatia: afirma que **estamos** ligados, que fazemos parte do mesmo todo. A conexão é a ideia de base; a empatia seria uma consequência dela."},
        "Desconfie da alternativa que traz um sentimento \"bonito\" (empatia) quando o texto descreve um **fato** (estar ligado). Pergunte: o poema pede algo ou afirma algo?",
        [rec("donne", "correta"), rec("ass2i", "E", "Plataforma Assaad"), rec("desc2i", "analise", "Descomplica")],
        [cl(ING, LIT, GEN, "Metáfora da ilha e do continente em John Donne"),
         cl(ING, LE, "Vocabulário e expressões em contexto", "Sentido da expressão No man is an island")],
        "**Objetivo:** interpretar uma metáfora num texto literário em inglês.\n\n**O que facilita:** o texto é curto e a imagem ilha × continente é clara.\n\n**O que dificulta:** a alternativa E (empatia) é próxima do sentido do poema; quem não separa \"estar ligado\" de \"dever sentir pelo outro\" erra. Isso ajuda a explicar a nota alta.\n\n**Dados do INEP:** habilidade H5 de Linguagens; dificuldade difícil (nota equivalente 638).",
        "Leia o trecho em voz alta e peça que os alunos desenhem a imagem: uma ilha isolada e um continente com várias partes. Depois discuta onde a expressão aparece hoje (títulos de música, filmes, publicidade) e se o sentido se mantém.",
        "A frase *No man is an island* virou expressão comum em inglês. Ela costuma reaparecer em debates sobre saúde coletiva e solidariedade, como na pandemia de covid-19, quando a proteção de cada um dependia da dos outros.",
        recp("donne", "obj"),
        fontes(ASS.format(n=2, l="ingles"), DESC.format(s=SLUG["2i"]), POL.format(n=2, l="ingles"))),
    "3-ingles": mc(
        "O poema \"Things We Carry on the Sea\", de Wang Ping, é uma longa lista que começa sempre com *We carry* (nós carregamos). Os refugiados carregam lágrimas, terra da casa em saquinhos, lembranças de guerras, secas e enchentes, ilhas que afundam, diplomas que talvez não valham nada na outra margem, o trabalho dos antepassados, as línguas maternas. Tudo isso **em botes de borracha**, \"de margem em margem\".\n\nA pergunta: o que a imagem da viagem marítima destaca?",
        "Cada verso traz uma bagagem diferente: afetiva (lágrimas, saudade), material (terra, diplomas), histórica (guerras, trabalho dos ancestrais), ambiental (ilhas afundando, mar subindo) e cultural (línguas). O barco leva **muitas histórias ao mesmo tempo**. A viagem destaca a **existência de experiências plurais**. Resposta **D**.",
        {"A": "O poema não trata do encontro com outra cultura nem de choques nesse encontro. Fala do que os refugiados trazem.",
         "B": "A história aparece como **experiência vivida** (guerras, trabalho dos ancestrais), não como matéria escolar.",
         "C": "O mar que sobe e as ilhas que afundam são citados, mas como **uma** das muitas razões da fuga. Escolher C é tomar um verso pelo poema inteiro.",
         "E": "O poema cita diplomas justamente para dizer que eles podem \"não significar nada na outra margem\". Não há defesa de capacitação."},
        "Em poemas-lista, não escolha a alternativa que repete **um** item da lista. Procure a que resume **o que a lista inteira tem em comum**.",
        [rec("refugiado", "correta"), rec("ass3i", "C", "Plataforma Assaad"), rec("desc3i", "analise", "Descomplica")],
        [cl(ING, LIT, GEN, "Poema-lista sobre refugiados: anáfora de We carry"),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Diversidade de experiências de migrantes e refugiados")],
        "**Objetivo:** reconhecer o efeito de sentido de uma imagem que organiza o poema inteiro.\n\n**O que facilita:** a repetição de *We carry* deixa clara a ideia de bagagem múltipla.\n\n**O que dificulta:** o texto é longo e tem vocabulário menos comum (*carnage*, *drift*, *laundromats*); os versos sobre o mar e o lixo industrial puxam para C.\n\n**Dados do INEP:** habilidade H8 de Linguagens; dificuldade mediana (nota equivalente 599).",
        "Peça que cada aluno escreva um verso começando por \"Eu carrego...\" sobre a própria família (de onde vieram, o que trouxeram). Juntos, os versos formam um poema coletivo que mostra, na prática, a ideia de experiências plurais.",
        "O número de pessoas deslocadas à força no mundo bateu recordes na última década, segundo a agência da ONU para refugiados (ACNUR). O Brasil recebe refugiados e migrantes de vários países, como Venezuela, Haiti e Síria.",
        recp("refugiado", "obj"),
        fontes(ASS.format(n=3, l="ingles"), DESC.format(s=SLUG["3i"]), POL.format(n=3, l="ingles"))),
    "4-ingles": mc(
        "No poema \"Spanglish\", de Tato Laviera, os versos misturam inglês e espanhol: *pues estoy creando Spanglish*, *continentally abrazándose*, *in colloquial combate*, *sobre territorio bi-lingual*. O eu lírico fala de duas línguas dominantes que se abraçam, de novelas mexicanas misturadas com rock no rádio, de hip-hop, salsa e pop espanhol, e termina: *spanglish is literally perfect*.\n\nA pergunta: o que o eu lírico destaca?",
        "O poema **faz** o que diz: mistura as duas línguas no próprio texto. E fala também de mistura cultural (novelas mexicanas + rock, hip-hop + salsa, sala de aula em inglês). As duas línguas e as duas culturas se **encontram e se fundem** no Spanglish. É uma **convergência linguístico-cultural**. Resposta **A**.",
        {"B": "O poema não trata de um traço do passado ou da história de um povo; fala de uma mistura viva, do presente.",
         "C": "Não se trata de um estilo literário ou de uma escola literária, e sim de um modo de falar e viver entre duas culturas.",
         "D": "\"Nasal mispronouncements\" (pronúncias erradas) e \"combate\" poderiam sugerir conflito, mas o poema celebra a mistura: \"spanglish is literally perfect\". Não há denúncia de discriminação.",
         "E": "Os gêneros musicais aparecem como exemplos de mistura cultural. Ninguém proíbe ou censura música no texto."},
        "Quando um poema mistura línguas, a própria forma é pista do tema. Leia o último verso: ele costuma trazer a avaliação do eu lírico (aqui, \"perfeito\").",
        [rec("spanglish", "correta"), rec("g1_4i", "analise", "g1"), rec("desc4i", "D", "Descomplica")],
        [cl(ING, LIT, GEN, "Poema bilíngue: mistura de inglês e espanhol"),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Spanglish como convergência linguística e cultural")],
        "**Objetivo:** relacionar a forma do poema (mistura de línguas) ao tema da identidade bicultural.\n\n**O que facilita:** quem sabe um pouco de espanhol reconhece a mistura logo no primeiro verso.\n\n**O que dificulta:** termos como *combate* e *mispronouncements* podem puxar para D.\n\n**Dados do INEP:** habilidade H8 de Linguagens; dificuldade fácil (nota equivalente 542).",
        "Liste com a turma palavras do inglês que o português brasileiro usa no dia a dia (*delivery*, *live*, *crush*) e discuta: isso é \"erro\" ou mistura natural entre línguas em contato? Compare com o portunhol nas fronteiras do Brasil.",
        "O Spanglish é falado por milhões de hispânicos nos Estados Unidos e aparece em músicas de grande sucesso. No Brasil, o portunhol das cidades de fronteira é um fenômeno parecido de contato entre línguas.",
        recp("spanglish", "obj"),
        fontes(DESC.format(s=SLUG["4i"]), POL.format(n=4, l="ingles"))),
    "5-ingles": mc(
        "O cartum mostra um escritório cheio de funcionários. Todos são **homens brancos, de terno e gravata, com o mesmo corte de cabelo**. Um deles diz a outro: \"Ah, você vai adorar trabalhar aqui. Ninguém trata você de forma diferente por causa da sua idade, raça ou gênero.\"\n\nA pergunta: qual o objetivo do cartum?",
        "A fala promete um lugar sem discriminação, mas a imagem desmente: **não há** pessoas de outras idades, raças ou gêneros para serem tratadas \"de forma diferente\". O humor está nessa **ironia** entre o que se diz e o que se vê. O cartum destaca a **falta de diversidade**. Resposta **B**.",
        {"A": "Todos usam terno, mas a roupa é só mais um sinal de que todos são iguais. A fala fala de idade, raça e gênero, não de vestimenta.",
         "C": "Há pessoas conversando, mas o cartum não discute **como** elas interagem. O foco é **quem** está ali.",
         "D": "Ler a fala ao pé da letra leva a D, mas o cartum é irônico: ele critica, não elogia.",
         "E": "Não há nada sobre trabalho em equipe ou ajuda mútua na imagem ou na fala."},
        "Em cartum, compare **fala** e **imagem**. Quando uma contradiz a outra, há ironia, e a crítica está justamente nessa contradição.",
        [rec("ass5i", "correta", "Plataforma Assaad"), rec("desc5i", "D", "Descomplica"), rec("obj", "analise", "Curso Objetivo")],
        [cl(ING, ARG, "função sociocomunicativa do gênero", "Cartum: ironia entre fala e imagem"),
         cl(ING, LE, "Compreensão global do texto", "Crítica à falta de diversidade no ambiente de trabalho")],
        "**Objetivo:** reconhecer a ironia como recurso crítico num cartum.\n\n**O que facilita:** a imagem é muito clara (todos iguais) e o vocabulário da fala é simples.\n\n**O que dificulta:** quem lê só a fala pode marcar D (elogio).\n\n**Dados do INEP:** habilidade H7 de Linguagens; dificuldade fácil (nota equivalente 513).",
        "Mostre o cartum sem a legenda e peça que a turma descreva as pessoas. Depois mostre a legenda. A diferença entre as duas leituras ajuda a explicar o que é ironia.",
        "Empresas e órgãos públicos têm criado programas de diversidade e inclusão, e o tema aparece em debates sobre cotas, equidade salarial entre homens e mulheres e representatividade em cargos de chefia.",
        recp("ass5i", "obj"),
        fontes(ASS.format(n=5, l="ingles"), DESC.format(s=SLUG["5i"]), POL.format(n=5, l="ingles"))),
    "1-espanhol": mc(
        "Dois textos sobre o filme indiano *Como estrellas en la tierra*:\n- **Texto I** (cartaz): a criança pergunta \"O que está acontecendo comigo? Por que é tão difícil estudar? Por que não consigo aprender como os outros?\". Na imagem, um adulto e um menino se olham sorrindo.\n- **Texto II** (sinopse): Ishaan, de 8 anos, vê maravilhas que os adultos não notam e vai mal na escola. É mandado para um internato, onde as coisas pioram, **até que** um novo professor de arte se interessa por ele \"**e tudo muda**\".\n\nA pergunta: relacionando os dois textos, o que se constata?",
        "O cartaz mostra a angústia do menino (as perguntas) e, ao mesmo tempo, um adulto que olha para ele de perto, sorrindo. A sinopse conta a virada: nada dá certo **até que** o professor se interessa por Ishaan, e **tudo muda**. Os dois textos apontam para o mesmo ponto: um **olhar diferenciado para o outro gera mudanças**. Resposta **A**.",
        {"B": "As perguntas do cartaz mostram **angústia** e confusão, não um tom de questionamento crítico. E o que os textos destacam é a mudança causada pelo professor.",
         "C": "O internato \"para disciplinar\" é justamente o que **não** funciona. A mudança vem do interesse do professor, não da disciplina.",
         "D": "A sinopse diz que ficar longe dos pais é **mais uma dificuldade** para Ishaan, e não que o contato com eles prejudica.",
         "E": "A sinopse compara os interesses das crianças e dos adultos, mas não mostra a passagem de uma fase para a outra."},
        "Quando a questão pede para **relacionar** dois textos, procure o ponto que aparece nos **dois**. Palavras de virada, como *hasta que* (até que), costumam marcar a ideia central de uma sinopse.",
        [rec("dislexia", "correta"), rec("ass1e", "analise", "Plataforma Assaad"), rec("g1_1e", "C", "g1"), rec("desc1e", "D", "Descomplica")],
        [cl(ESP, LE, "Compreensão global do texto", "Cartaz e sinopse do filme Como estrellas en la tierra"),
         cl(ESP, ARG, "função sociocomunicativa do gênero", "Relação entre cartaz de filme e sinopse")],
        "**Objetivo:** relacionar informações de dois gêneros (cartaz e sinopse) sobre o mesmo filme.\n\n**O que facilita:** a expressão *todo cambia* no fim da sinopse aponta para a mudança.\n\n**O que dificulta:** a palavra *disciplinen* na sinopse pode levar a C para quem lê rápido.\n\n**Dados do INEP:** habilidade H6 de Linguagens; dificuldade fácil (nota equivalente 548).",
        "Exiba um trecho do filme (título original *Taare Zameen Par*, 2007) e peça que os alunos listem atitudes do professor que ajudam o menino. Discuta o que a escola pode fazer por estudantes com dislexia.",
        "No Brasil, a Lei nº 14.254/2021 garante acompanhamento integral, na educação básica, a estudantes com dislexia, TDAH ou outro transtorno de aprendizagem.",
        recp("dislexia", "obj"),
        fontes(ASS.format(n=1, l="espanhol"), DESC.format(s=SLUG["1e"]), POL.format(n=1, l="espanhol"))),
    "2-espanhol": mc(
        "No poema da escritora costarriquenha Shirley Campbell Barr, o eu lírico, uma mulher negra, se recusa a negar sua voz, seu sangue, sua pele, seu rosto, sua língua e sua história. Os versos repetem: *me niego **rotundamente***, *rotundamente grande*, *rotundamente hermosa*, *rotundamente negra*, e também *me niego **categóricamente***, *absolutamente*, *valientemente negra*.\n\nA pergunta: que recurso o poema usa para **enfatizar** as características e atitudes que reforçam a identidade da mulher negra?",
        "A ênfase vem dos **advérbios** terminados em *-mente*. *Rotundamente* aparece **oito vezes** e intensifica tanto as recusas (\"me niego rotundamente\") quanto as qualidades (\"rotundamente hermosa\", \"rotundamente negra\"). *Categóricamente* tem o mesmo papel. São eles que dizem **com que força** o eu lírico afirma quem é. Resposta **A**.",
        {"B": "*Me niego* e *me acepto* são os verbos das atitudes, mas sozinhos não dão ênfase. Compare: \"me niego a callar\" e \"me niego **rotundamente** a callar\". A força está no advérbio.",
         "C": "*Grande* e *hermosa* descrevem a mulher, mas quem as reforça é o advérbio que vem antes: *rotundamente* grande, *rotundamente* hermosa.",
         "D": "*Sangre* e *piel* nomeiam partes da identidade, mas não intensificam nada.",
         "E": "*Mi* e *mis* só indicam que a voz é da primeira pessoa. Aparecem em qualquer texto em primeira pessoa e não criam ênfase."},
        "Quando a pergunta fala em **enfatizar**, procure a palavra que diz **com que intensidade** algo acontece. Em espanhol e em português, advérbios em *-mente* fazem muito esse papel.",
        [rec("pol2e", "correta", "Poliedro"), rec("obj", "B", "Curso Objetivo")],
        [cl(ESP, LE, "Gramática em contexto", "Advérbios em -mente como recurso de ênfase"),
         cl(ESP, LIT, GEN, "Poema de afirmação da identidade da mulher negra")],
        "**Objetivo:** reconhecer a função expressiva de uma classe gramatical (o advérbio) num poema.\n\n**O que facilita:** a repetição de *rotundamente* salta aos olhos.\n\n**O que dificulta:** todas as alternativas trazem palavras que de fato estão no poema e se ligam à identidade. O aluno precisa distinguir **o que descreve** (adjetivos, substantivos) de **o que intensifica** (advérbios). Também é preciso reconhecer a classe gramatical em espanhol. Isso explica o alto índice de erro.\n\n**Dados do INEP:** habilidade H7 de Linguagens; dificuldade dificílima (nota equivalente 715).",
        "Leia o poema duas vezes: uma inteira e outra **sem os advérbios**. Pergunte à turma o que se perdeu. Depois peça que cada aluno escreva três versos sobre si mesmo usando advérbios em *-mente* para dar força.",
        "O poema \"Rotundamente negra\" é muito lido em encontros e campanhas sobre a identidade de mulheres negras na América Latina. No Brasil, o 25 de julho é o Dia Nacional de Tereza de Benguela e da Mulher Negra.",
        recp("pol2e", "obj"),
        fontes(POL.format(n=2, l="espanhol"))),
    "3-espanhol": mc(
        "O poema \"'Caramelos' en sus suelos\" passeia pela comida da Espanha: tortilla de patatas, tapas, gazpacho, vinhos, sangria, jamón, doces dos conventos. Num trecho, o eu poético exclama: \"**¡Son más que 'recetas'!, ¡será 'alegoría'!, ¡será 'identidad'!**\" e diz que os pratos são \"mar, rios, serras, vales\".\n\nA pergunta: o que o eu poético enaltece?",
        "O poema não para na lista de pratos. Ele diz que eles são **mais que receitas**: são **identidade**, ligados aos lugares (mar, serras, vales) e à história (os conventos). A comida aparece como **representação da identidade cultural** do povo espanhol. Resposta **E**.",
        {"A": "O povo \"te amistan\" (faz amizade com você), mas isso é citado de passagem, no segundo verso. O resto do poema é sobre comida.",
         "B": "Mar, rios e serras aparecem, mas como **origem** dos pratos, não como paisagens admiradas por si mesmas.",
         "C": "É a armadilha: o poema cita muitos pratos, mas afirma que eles são \"más que recetas\". A variedade serve para mostrar a identidade, não é o ponto final.",
         "D": "Olfato e paladar aparecem em dois versos, mas a relação entre os sentidos não é o tema."},
        "Quando um texto tem uma frase do tipo \"é mais que X, é Y\", o Y costuma ser a ideia central. Aqui: mais que receitas, **identidade**.",
        [rec("pol3e", "correta", "Poliedro"), rec("desc3e", "C", "Descomplica"), rec("obj", "analise", "Curso Objetivo")],
        [cl(ESP, LIT, GEN, "Poema que exalta a gastronomia espanhola"),
         cl(ESP, LE, "Aspectos culturais e interculturalidade", "Gastronomia como identidade cultural")],
        "**Objetivo:** identificar a ideia central de um poema que enumera elementos culturais.\n\n**O que facilita:** o verso \"¡será identidad!\" praticamente entrega a resposta.\n\n**O que dificulta:** a pontuação carregada (aspas, exclamações, interrogações) e a lista de pratos podem levar à alternativa C.\n\n**Dados do INEP:** habilidade H8 de Linguagens; dificuldade fácil (nota equivalente 556).",
        "Peça que os alunos escolham um prato típico da sua região e escrevam por que ele é \"mais que uma receita\": que história, lugar ou memória ele carrega. Compare com o reconhecimento de modos de fazer alimentos como patrimônio imaterial no Brasil (ex.: ofício das baianas de acarajé).",
        "Vários saberes culinários são reconhecidos como patrimônio cultural: a dieta mediterrânea é patrimônio imaterial da UNESCO, e no Brasil o IPHAN registra modos de fazer como o do queijo artesanal de Minas.",
        recp("pol3e", "obj"),
        fontes(DESC.format(s=SLUG["3e"]), POL.format(n=3, l="espanhol"))),
    "4-espanhol": mc(
        "O texto, da revista *Forbes* do México, fala de manipulação: manipular é plantar na mente das pessoas ideias que sirvam ao manipulador. Aprendemos isso ainda bebês (com choro e birra). O manipulador precisa de cidadãos indefesos e desinformados, não admite questionamentos e precisa estar sempre presente no debate. O texto termina: \"O ridículo vale a pena se com isso se consegue uma **cortina de humo**.\"\n\nA pergunta: o que a expressão *cortina de humo* revela sobre o manipulador?",
        "*Cortina de humo* é \"cortina de fumaça\": algo que se coloca na frente para **esconder** o que está atrás e **desviar a atenção**. Se o manipulador aceita até passar ridículo para criar uma cortina de fumaça, ele quer **mascarar a verdade**. Resposta **B**.",
        {"A": "O amadurecimento aparece no 2º parágrafo, sobre bebês e adultos, mas não tem relação com a expressão final.",
         "C": "É verdade no texto (\"no admite cuestionamientos\"), mas a pergunta é sobre o sentido de *cortina de humo*, e essa expressão fala de esconder, não de recusar perguntas.",
         "D": "O texto diz que o manipulador **depende** de cidadãos indefesos, mas isso não é o que a cortina de fumaça indica.",
         "E": "Também está no texto (\"presencia controladora\"), mas é outra ideia. Cuidado com alternativas verdadeiras que **não respondem à pergunta**."},
        "Quando a pergunta é sobre **uma expressão**, várias alternativas podem estar certas em relação ao texto, mas só uma traduz **aquela expressão**. Volte à frase em que ela aparece.",
        [rec("desc4e", "correta", "Descomplica"), rec("obj", "C", "Curso Objetivo"), rec("pol4e", "analise", "Poliedro")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Expressão idiomática cortina de humo"),
         cl(ESP, ARG, "formas de apresentação de diferentes pontos de vista", "Texto opinativo sobre manipulação")],
        "**Objetivo:** reconhecer o sentido de uma expressão idiomática no contexto.\n\n**O que facilita:** a expressão existe em português (\"cortina de fumaça\") com o mesmo sentido.\n\n**O que dificulta:** C, D e E trazem informações verdadeiras do texto, mas que não correspondem à expressão. Quem não volta à pergunta escolhe uma delas.\n\n**Dados do INEP:** habilidade H5 de Linguagens; dificuldade mediana (nota equivalente 593).",
        "Peça exemplos de \"cortinas de fumaça\" no noticiário ou na vida escolar (um assunto polêmico usado para desviar atenção de outro). Relacione com a educação midiática: como perceber quando um debate está sendo usado para esconder outro?",
        "O termo \"cortina de fumaça\" aparece com frequência na cobertura política, quando se acusa um governo ou uma empresa de criar polêmicas para desviar a atenção de problemas. Reconhecer esse recurso faz parte da leitura crítica de notícias.",
        recp("desc4e", "obj"),
        fontes(DESC.format(s=SLUG["4e"]), POL.format(n=4, l="espanhol"))),
    "5-espanhol": mc(
        "A canção \"Que quede claro\", do grupo cubano Orishas, pergunta como tantas bocas, olhos e mentes se fecham diante de \"um ato xenofóbico sem precedentes\" e cobra presidentes e autoridades. Depois conta a história: no **metrô de Barcelona**, \"a injustiça e a xenofobia se juntaram\": um homem agrediu com chutes no rosto uma jovem imigrante (\"um anjo de cor diferente\"), riu dela, e \"ainda anda solto\".\n\nA pergunta: o que a letra revela?",
        "A letra **denuncia** o racismo e a xenofobia e **cobra** quem se cala (\"¿Quién pagará el daño?\", \"aún anda suelto\"). O tom é de **indignação** diante do desrespeito a quem é diferente pela cor e pela origem. Resposta **A**.",
        {"B": "O fato ocorre numa grande cidade, mas a letra não fala da violência urbana em geral: fala de um ataque **motivado por racismo e xenofobia**.",
         "C": "O nome do grupo vem de divindades afro-cubanas (orixás), mas a canção não trata de religião ou misticismo.",
         "D": "O sonho da imigrante aparece (\"persiguiendo un sueño\"), mas quem o destrói é o agressor e a omissão das autoridades, não o \"descuido da população\".",
         "E": "O metrô é só o lugar onde aconteceu. O tema não é segurança no transporte, e sim preconceito."},
        "Em letras de protesto, separe o **cenário** (onde aconteceu) do **tema** (o que se denuncia). Palavras como *xenofóbico*, *racismo* e *injusticia* mostram o tema.",
        [rec("orishas", "C"), rec("desc5e", "correta", "Descomplica"), rec("obj", "analise", "Curso Objetivo")],
        [cl(ESP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Canção de protesto contra a xenofobia e o racismo"),
         cl(ESP, LE, "Compreensão global do texto", "Indignação diante de um ataque xenófobo")],
        "**Objetivo:** identificar o posicionamento do enunciador numa letra de canção.\n\n**O que facilita:** palavras transparentes (*xenofóbico*, *racismo*, *injusticia*).\n\n**O que dificulta:** quase nada; os distratores se apoiam em detalhes do cenário (cidade grande, metrô).\n\n**Dados do INEP:** habilidade H6 de Linguagens; dificuldade facílima (nota equivalente 498).",
        "Ouça a canção com a turma e peça que identifiquem os versos de **narração** (o que aconteceu) e os de **cobrança** (perguntas às autoridades). Relacione com casos de racismo noticiados no Brasil e discuta o que a lei brasileira prevê (o racismo é crime inafiançável e imprescritível pela Constituição).",
        "Episódios de xenofobia contra imigrantes seguem no noticiário europeu e brasileiro. No Brasil, a injúria racial foi equiparada ao crime de racismo pela Lei nº 14.532/2023.",
        recp("orishas", "obj"),
        fontes(DESC.format(s=SLUG["5e"]), POL.format(n=5, l="espanhol"))),
}

salvar(PROVA, F)

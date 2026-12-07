#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 1 a 5 (inglês e espanhol)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D1_CD1"
ING, ESP = "Língua Inglesa", "Língua Espanhola"
LE = "Língua estrangeira: leitura e gramática (complemento)"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
PSOC = "produção literária e processo social"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/1dia/enem2022_1dia.pdf"

novo("obj", "Resolução comentada do 1º dia do ENEM 2022 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    "1i": "ao-relatar-suas-vivencias-o-autor-destaca-oa",
    "2i": "o-texto-aborda-relacoes-interpessoais-com-o-objetivo-de",
    "3i": "nessa-tirinha-o-comportamento-da-mulher-expressa",
    "4i": "o-termo-downsides-introduz-ideia-de-que-o-instagram-e-responsavel-por",
    "5i": "nesse-poema-o-eu-lirico-evidencia-um-sentimento-de",
    "1e": "esse-cartaz-tem-funcao-social-de",
    "2e": "no-texto-autor-faz-uma-critica-aoa",
    "3e": "nesse-texto-o-autor-demonstra-como-diferentes-expressoes-existentes-em-espanhol-para-se-referir",
    "4e": "no-texto-expressao-un-manana-sin-sol-e-usada-para-concluir-uma-critica-aoa",
    "5e": "no-texto-palavras-crianza-e-tribu-sao-usadas-para",
}
for k, s in SLUG.items():
    lingua = "inglês" if k.endswith("i") else "espanhol"
    novo(f"desc{k}", f"Resolução da questão {k[:-1]} de {lingua} (Descomplica)", DESC.format(s=s), "comentario")
novo("ass1i", "Questão 1 de inglês: resolução comentada (Plataforma Assaad)", "https://plataformaassaad.com.br/questao-01-caderno-azul-do-enem-2022-ingles/", "comentario")
novo("ass4e", "Questão 4 de espanhol: resolução comentada (Plataforma Assaad)", "https://plataformaassaad.com.br/questao-04-caderno-azul-do-enem-2022-espanhol/", "comentario")
novo("peq_havana", "Pequena Havana (bairro cubano de Miami)", "https://pt.wikipedia.org/wiki/Pequena_Havana", "wikipedia")
novo("exilado_cubano", "Exilado cubano", "https://pt.wikipedia.org/wiki/Exilado_cubano", "wikipedia")
novo("orgulho", "Orgulho e Preconceito (romance de Jane Austen)", "https://pt.wikipedia.org/wiki/Orgulho_e_Preconceito", "wikipedia")
novo("midia_saude", "Uso de mídia digital e saúde mental", "https://pt.wikipedia.org/wiki/Uso_de_m%C3%ADdia_digital_e_sa%C3%BAde_mental", "wikipedia")
novo("fomo", "Síndrome de FOMO", "https://pt.wikipedia.org/wiki/S%C3%ADndrome_de_FOMO", "wikipedia")
novo("poeta_laureado", "Poeta laureado (Carol Ann Duffy ocupou o cargo de 2009 a 2019)", "https://pt.wikipedia.org/wiki/Poeta_laureado", "wikipedia")
novo("zapotecas", "Línguas zapotecas", "https://pt.wikipedia.org/wiki/L%C3%ADnguas_zapotecas", "wikipedia")
novo("ling_mex", "Línguas indígenas do México", "https://pt.wikipedia.org/wiki/L%C3%ADnguas_ind%C3%ADgenas_do_M%C3%A9xico", "wikipedia")
novo("grande_irmao", "Grande Irmão (personagem de 1984, de George Orwell)", "https://pt.wikipedia.org/wiki/Grande_Irm%C3%A3o", "wikipedia")
novo("livro1984", "1984 (livro de George Orwell)", "https://pt.wikipedia.org/wiki/1984_(livro)", "wikipedia")
novo("galeano_livros", "Livros de Eduardo Galeano (categoria da Wikipédia)", "https://pt.wikipedia.org/wiki/Categoria:Livros_de_Eduardo_Galeano", "wikipedia")
novo("nuevo_cancionero", "Nuevo Cancionero (movimento de que Mercedes Sosa fez parte)", "https://pt.wikipedia.org/wiki/Nuevo_Cancionero", "wikipedia")
novo("musica_arg", "Música da Argentina", "https://pt.wikipedia.org/wiki/M%C3%BAsica_da_Argentina", "wikipedia")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + tuple(extra) + (OBJ,)


F = {
    "1-ingles": mc(
        "O poeta Richard Blanco conta, com humor, que foi \"feito em Cuba, montado na Espanha e importado para os Estados Unidos\": a mãe chegou grávida a Madri como exilada, ele nasceu lá e a família logo se mudou para Nova York e depois para Miami. Ele diz que, nos anos 1970, a comunidade cubana de Miami era **fechada em si mesma**, unida pelo trauma do exílio, e que **quase todo mundo era cubano** (professores, colegas, mecânico, motorista de ônibus). Por isso ele **não se sentia minoria**; os alunos zoados eram os de sardas e sobrenomes como Dawson e O'Neil.\n\nA pergunta: o que o autor destaca ao relatar suas vivências?",
        "O foco do relato é **como os cubanos viviam nos Estados Unidos**: uma comunidade numerosa e unida, a ponto de o menino cubano ser \"a maioria\" e os sobrenomes de origem inglesa e irlandesa parecerem estranhos. Isso é o **cenário da integração de cubanos nos Estados Unidos**. Resposta **D**.",
        {"A": "Ele diz que foi educado em Miami, mas não avalia a escola. Os professores aparecem só como exemplo de que todos eram cubanos.",
         "B": "O texto não fala de prestígio ou admiração dos norte-americanos pela cultura cubana; fala de uma comunidade fechada, que vivia entre si.",
         "C": "Não há menção a trabalho ou qualificação profissional. O mecânico e o motorista entram só como exemplos de cubanos no dia a dia.",
         "E": "A família aparece no começo (a mãe grávida, as mudanças), mas o texto trata da comunidade cubana inteira, não do laço familiar. E \"comunidades estadunidenses\" não descreve a Miami cubana do relato."},
        "Em relatos pessoais, pergunte: **sobre o que** o autor fala a maior parte do tempo? Aqui, quase tudo descreve a comunidade cubana de Miami.",
        [rec("peq_havana", "correta"), rec("ass1i", "analise", "Plataforma Assaad"), rec("desc1i", "D", "Descomplica")],
        [cl(ING, LE, "Compreensão global do texto", "Relato autobiográfico de imigrante cubano em Miami"),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Comunidade cubana exilada nos Estados Unidos")],
        "**Objetivo:** identificar o tema central de um relato autobiográfico.\n\n**O que facilita:** a frase \"practically everyone was Cuban\" e a inversão final (quem sofria era o garoto de sobrenome inglês).\n\n**O que dificulta:** a palavra *educated* pode atrair para A; a menção à família, para E.\n\n**Dados do INEP:** habilidade H8 de Linguagens; dificuldade fácil (nota equivalente 538).",
        "Mostre a frase \"made in Cuba, assembled in Spain, and imported to the United States\" e pergunte por que o autor usa palavras de fábrica para falar de si. Depois peça que os alunos escrevam uma \"etiqueta\" parecida para a própria família (de onde vieram os avós, onde nasceram, onde moram).",
        "Richard Blanco leu um poema na posse de Barack Obama em 2013. A presença cubana em Miami segue forte e influencia a política da Flórida; os protestos de 2021 em Cuba tiveram grande repercussão na cidade.",
        recp("peq_havana", "exilado_cubano", "obj"),
        fontes("1i", "https://plataformaassaad.com.br/questao-01-caderno-azul-do-enem-2022-ingles/")),
    "2-ingles": mc(
        "O texto compara duas épocas. **Há 200 anos**, no mundo de Jane Austen, os homens solteiros exibiam grandes propriedades e as moças deviam falar línguas, cantar e tocar piano; ser bonito ajudava. **Hoje**, nos aplicativos de namoro, as pessoas escolhem com cuidado as fotos e a biografia, e procuram no outro sinais de popularidade, bom emprego, carro bonito. O autor conclui que os apps mostram atitudes **classistas** e expectativas **financeiras e estéticas** que ainda temos.\n\nA pergunta: com que objetivo o texto aborda as relações interpessoais?",
        "O texto abre com a pergunta \"o que mudou, ou não mudou?\" e põe lado a lado o mercado amoroso do século XIX e o dos aplicativos. A conclusão é que as exigências (dinheiro, status, aparência) continuam parecidas. O objetivo é **comparar a expectativa de parceiros amorosos em épocas distintas**. Resposta **C**.",
        {"A": "Homens e mulheres aparecem com papéis diferentes na época de Austen, mas o texto não discute papéis de gênero no casamento atual.",
         "B": "Falar línguas e tocar piano era exigência para as moças de antes, mas o texto não fala de escolaridade como critério hoje. A ênfase é dinheiro, status e aparência.",
         "D": "É a armadilha. Os aplicativos são o **exemplo** de hoje, não o assunto: o texto não discute como usá-los, e sim o que eles revelam das nossas expectativas, em comparação com o passado.",
         "E": "A aparência é citada, mas o autor **critica** essas expectativas (\"classistas\"); não as valoriza."},
        "Quando o texto põe duas épocas lado a lado (\"two hundred years ago\" × \"today\"), a palavra-chave da resposta costuma ser **comparar**.",
        [rec("orgulho", "enunciado"), rec("desc2i", "correta", "Descomplica")],
        [cl(ING, LE, "Compreensão global do texto", "Expectativas amorosas no tempo de Jane Austen e nos aplicativos de namoro"),
         cl(ING, ARG, "formas de apresentação de diferentes pontos de vista", "Comparação entre épocas para sustentar uma crítica")],
        "**Objetivo:** reconhecer a finalidade de um texto de opinião que usa comparação histórica.\n\n**O que facilita:** os marcadores de tempo (\"Two hundred years ago\", \"today\") e a pergunta \"how much has — or hasn't — changed?\".\n\n**O que dificulta:** a alternativa D usa o elemento mais visível do texto (os apps) e atrai quem confunde exemplo com objetivo.\n\n**Dados do INEP:** habilidade H7 de Linguagens; dificuldade mediana (nota equivalente 585).",
        "Peça que a turma liste o que, segundo o texto, se esperava de um pretendente em 1800 e o que se espera hoje num perfil de aplicativo. Depois discutam: as exigências mudaram de forma ou de conteúdo?",
        "Aplicativos de relacionamento são alvo de estudos sobre algoritmos que reforçam padrões de beleza e de classe. O debate se liga ao de redes sociais e autoimagem.",
        recp("orgulho", "obj"),
        fontes("2i")),
    "3-ingles": mc(
        "Na tirinha de Tom Gauld, um homem sombrio de cartola leva a noiva para um castelo e avisa: ela **nunca mais sairá dali**; além do castelo há um muro sem portão, uma floresta escura cheia de lobos, pássaros malignos e espíritos; e ao pôr do sol ele vira **uma fera sedenta de sangue**. A cada ameaça, a mulher responde empolgada com a **biblioteca**: \"Wow! Your library is amazing!\", \"So many books! I can't believe my luck!\" e, no fim, \"OK. I'll stay here and read. See you in the morning.\"\n\nA pergunta: o que o comportamento da mulher expressa?",
        "O humor está no contraste: o marido descreve um cenário de terror, e ela só presta atenção nos livros. Ela fica feliz de ficar presa porque terá uma biblioteca enorme. O comportamento dela expressa **gosto pela prática da leitura**. Resposta **B**.",
        {"A": "Ela diz \"I can't believe my luck!\" (não acredito na minha sorte), ou seja, se sente **sortuda**. É o contrário de revolta.",
         "C": "Ela não demonstra medo nenhum, nem quando o marido diz que vira fera: responde \"te vejo de manhã\".",
         "D": "O cenário é de terror, mas nada indica que os livros sejam de terror. O entusiasmo é pelos livros em geral (\"so many books\").",
         "E": "Ela não rejeita o castelo; ao contrário, se alegra por ele ter uma biblioteca e aceita ficar."},
        "Em tirinhas, o humor costuma vir de um **contraste**. Compare a fala de cada personagem quadro a quadro: o que ele diz × o que ela responde.",
        [rec("desc3i", "correta", "Descomplica")],
        [cl(ING, LE, "Compreensão global do texto", "Humor por contraste em tirinha de Tom Gauld"),
         cl(ING, LE, "Vocabulário e expressões em contexto", "Expressões de entusiasmo: wow, amazing, I can't believe my luck")],
        "**Objetivo:** interpretar o comportamento de uma personagem a partir das falas de uma tirinha.\n\n**O que facilita:** as exclamações de alegria se repetem nos quatro quadros e a imagem mostra a mulher sempre com livros.\n\n**O que dificulta:** o vocabulário do marido (*ravenous*, *malignant*, *bloodlust*) é difícil, e o clima de terror pode puxar para C ou D.\n\n**Dados do INEP:** habilidade H6 de Linguagens; dificuldade fácil (nota equivalente 540).",
        "Leia a tirinha em dupla: um aluno faz as falas do marido com voz de vilão, outro as da noiva. Depois peça que reescrevam o último quadro trocando a paixão dela (por música, games, futebol) e vejam se o humor continua.",
        "A tirinha brinca com o enredo de contos góticos, como o do Barba Azul e o de A Bela e a Fera, em que a heroína também se encanta com a biblioteca do castelo.",
        recp("obj"),
        fontes("3i")),
    "4-ingles": mc(
        "O texto \"A Teen's View of Social Media\" descreve o Instagram (fotos, vídeos, página inicial, aba explorar, notificações de curtidas). Depois vem: \"It has some **downsides** though.\" E explica: a plataforma faz muita gente se sentir **insegura ou para baixo**, porque mostra só os melhores momentos da vida dos outros; isso faz a pessoa achar que a própria vida vai mal e **contribui para o aumento da ansiedade e da depressão** em muitos adolescentes.\n\nA pergunta: o termo *downsides* introduz a ideia de que o Instagram é responsável por quê?",
        "*Downside* quer dizer **desvantagem, lado ruim**. Depois dessa palavra, o texto lista os problemas: insegurança, comparação e o crescimento da **ansiedade** e da depressão entre adolescentes. Resposta **D**.",
        {"A": "Os recursos de foto e vídeo são descritos no primeiro parágrafo, **antes** de *downsides*; são as funções do app, não seus problemas.",
         "B": "O texto diz o contrário: o Instagram mostra os destaques da vida e **raramente** mostra o lado negativo.",
         "C": "O texto fala de um **desejo** de aceitação medido em curtidas, mas como algo negativo; não diz que o app estimula a aceitação entre seguidores.",
         "E": "A aba explorar mostra posts do mundo todo, mas isso está na descrição das funções, não nas desvantagens."},
        "Palavras como *downside*, *drawback* e *disadvantage* anunciam problemas; *upside* e *advantage*, benefícios. A resposta está logo **depois** da palavra-sinal.",
        [rec("midia_saude", "correta"), rec("desc4i", "D", "Descomplica")],
        [cl(ING, LE, "Vocabulário e expressões em contexto", "Sentido de downsides (desvantagens)"),
         cl(ING, DIG, "a função social das novas tecnologias", "Redes sociais, comparação e ansiedade na adolescência")],
        "**Objetivo:** reconhecer a função de uma palavra que introduz uma nova parte do texto.\n\n**O que facilita:** os cognatos *anxiety* e *depression*.\n\n**O que dificulta:** quem não conhece *downside* pode escolher uma função do app descrita no primeiro parágrafo (A ou E).\n\n**Dados do INEP:** habilidade H5 de Linguagens; dificuldade fácil (nota equivalente 554).",
        "Peça que os alunos montem uma tabela *upsides* × *downsides* do aplicativo que mais usam. Discuta a ideia de \"highlights\": o que costumamos postar e o que fica de fora.",
        "Desde 2021, documentos internos vazados da Meta e ações judiciais nos EUA discutem o impacto do Instagram na saúde mental de adolescentes. No Brasil, o tema aparece nas discussões sobre uso de celular nas escolas.",
        recp("midia_saude", "fomo", "obj"),
        fontes("4i")),
    "5-ingles": mc(
        "No poema de Carol Ann Duffy, o eu lírico diz que agora **cuida do celular como de um pássaro ferido**. Eles trocam mensagens (\"text, text, text\"), ele relê a primeira, a segunda, a terceira, procura os beijinhos (\"xx\") e se sente **absurdo**. Os códigos chegam \"com um acorde quebrado\"; ele tenta imaginar as mãos da pessoa, mas a imagem está **borrada**. E termina: \"nada que meus polegares apertem **jamais será ouvido**\".\n\nA pergunta: que sentimento o eu lírico evidencia?",
        "Todas as imagens são de falha e distância: pássaro **ferido**, sentir-se **absurdo**, acorde **quebrado**, imagem **borrada**, mensagens que **nunca serão ouvidas**. A troca de mensagens de texto não basta para ele sentir a outra pessoa perto. É **insatisfação com uma forma de comunicação**. Resposta **E**.",
        {"A": "É o oposto: as palavras do poema (*injured*, *absurd*, *broken*, *blurred*) mostram frustração, não contentamento.",
         "B": "Ele \"cuida\" do celular, mas a imagem do pássaro ferido mostra fragilidade e tristeza, não capricho no envio. O foco é o que falta na comunicação.",
         "C": "Ele não se preocupa em escrever bem; ele relê as mensagens que **recebe** e sente que nada substitui a presença.",
         "D": "Não há queixa contra a outra pessoa. A falha está no meio (o texto digitado), não no comportamento de alguém."},
        "Em poemas, junte os adjetivos e as imagens que se repetem. Se quase todos são negativos e ligados ao celular, o sentimento é negativo **em relação ao meio de comunicação**.",
        [rec("poeta_laureado", "enunciado"), rec("desc5i", "correta", "Descomplica")],
        [cl(ING, LIT, GEN, "Poema lírico sobre mensagens de texto e distância afetiva"),
         cl(ING, LE, "Vocabulário e expressões em contexto", "Imagens de falha: injured bird, broken chord, blurred")],
        "**Objetivo:** identificar o sentimento do eu lírico a partir das imagens do poema.\n\n**O que facilita:** o campo semântico negativo é forte e repetido.\n\n**O que dificulta:** metáforas como \"injured bird\" e \"broken chord\" exigem ir além da tradução literal; B e D são parcialmente plausíveis para quem lê só o começo.\n\n**Dados do INEP:** habilidade H6 de Linguagens; dificuldade mediana (nota equivalente 562).",
        "Peça que os alunos sublinhem no poema as palavras de \"dor\" e as de \"tecnologia\" e vejam como elas se misturam. Depois proponha reescrever o poema como uma sequência de mensagens de celular, com emojis, e discutir o que se ganha e o que se perde.",
        "Carol Ann Duffy foi a primeira mulher a ocupar o posto de poeta laureada do Reino Unido (2009-2019). O tema do poema, afeto mediado por telas, ganhou peso durante o isolamento da pandemia.",
        recp("poeta_laureado", "obj"),
        fontes("5i")),
    "1-espanhol": mc(
        "O cartaz do INALI (Instituto Nacional de Línguas Indígenas do México) traz um **provérbio zapoteco** escrito na língua original, sem tradução, o desenho de um caracol e a pergunta \"¿Te gustó?\". Embaixo, o texto em espanhol diz: as **línguas originárias** do país guardam grande parte da riqueza cultural, são parte viva do México, e **se forem faladas, reconhecidas e respeitadas**, protegemos o patrimônio nacional.\n\nA pergunta: qual é a função social do cartaz?",
        "A mensagem principal está no texto final: falar, reconhecer e respeitar as línguas indígenas é **proteger o patrimônio** e a riqueza cultural do país. O cartaz é uma campanha pela **preservação das línguas originárias**, garantindo a **diversidade linguística** do México. Resposta **E**.",
        {"A": "O desenho do caracol ilustra o cartaz, mas o texto fala das **línguas**, não da arte visual indígena.",
         "B": "O provérbio zapoteco é um exemplo da língua, não um projeto de resgatar literatura popular. A campanha vale para todas as línguas originárias.",
         "C": "A pergunta \"¿Te gustó?\" convida o leitor a apreciar a língua; não questiona o que o povo sabe sobre ela.",
         "D": "O cartaz é de órgãos do governo (SEP e INALI), mas não fala do papel deles; pede a ação de todos (\"todos las respetamos\")."},
        "Em cartazes de campanha, a função social costuma estar no texto que diz **o que fazer** e **por quê**. Aqui: falar e respeitar as línguas para proteger o patrimônio.",
        [rec("zapotecas", "enunciado"), rec("ling_mex", "correta"), rec("desc1e", "E", "Descomplica")],
        [cl(ESP, LE, "Aspectos culturais e interculturalidade", "Línguas originárias do México e diversidade linguística"),
         cl(ESP, ARG, "função sociocomunicativa do gênero", "Cartaz de campanha institucional")],
        "**Objetivo:** reconhecer a função social de um cartaz de campanha.\n\n**O que facilita:** o texto em espanhol é curto, claro e cheio de palavras transparentes (*lenguas*, *patrimonio*, *riqueza cultural*).\n\n**O que dificulta:** o provérbio em zapoteco pode assustar; quem não sabe que é outra língua pode se perder.\n\n**Dados do INEP:** habilidade H7 de Linguagens; dificuldade facílima (nota equivalente 462).",
        "Pergunte à turma quantas línguas indígenas são faladas no Brasil e compare com o México. Mostre que o cartaz deixa o provérbio sem tradução de propósito: o leitor sente na pele o que é não entender uma língua do próprio país.",
        "A ONU proclamou 2022-2032 a Década Internacional das Línguas Indígenas. O Brasil também tem dezenas de línguas indígenas vivas, várias ameaçadas.",
        recp("zapotecas", "ling_mex", "obj"),
        fontes("1e")),
    "2-espanhol": mc(
        "Na crônica \"Pequeño hermano\", o autor diz que o **celular** é o aparelho mais poderoso que entrou em nossas vidas: \"o celular somos nós mesmos\". Ele conta que deixou tudo desativado, mas depois de uma viagem e algumas fotos o aparelho avisou, com som: \"**você tem uma lembrança nova**\". Indignado, ele pergunta à \"máquina demoníaca\" como ela ousa dizer **o que são ou não são as suas lembranças** e chama isso de intromissão. E torce para que a obsolescência programada mate o \"pequeno irmão\" antes, e que possamos ter \"as lembranças que nos der na telha\".\n\nA pergunta: o que o autor critica?",
        "O alvo da crítica é o celular decidir algo que deveria ser do usuário: **quais momentos são lembranças**. O autor chama isso de intromissão e descaro e defende o direito de escolher as próprias memórias. É a **ingerência do celular sobre as escolhas dos usuários**. Resposta **D**.\n\nO título brinca com o \"Grande Irmão\" do livro *1984*, de George Orwell, o chefe que vigia todos: o celular seria um \"pequeno irmão\" que também vigia e decide por nós.",
        {"A": "O autor não critica o que as pessoas sabem de tecnologia; ele mesmo diz que desativou tudo.",
         "B": "Ninguém mexe no celular dele. A intromissão vem do próprio aparelho.",
         "C": "Os aparelhos obsoletos (fax, agendas) aparecem só para mostrar que o celular é mais poderoso. E a obsolescência é vista como esperança, não como crítica.",
         "E": "Ele sabe configurar os alertas (estavam desativados). A queixa é que o aparelho avisou mesmo assim e, pior, decidiu o que era lembrança."},
        "Procure no texto as perguntas indignadas: \"¿Cómo te atreves a decirme...?\". Elas mostram exatamente **do que** o autor reclama.",
        [rec("grande_irmao", "correta"), rec("desc2e", "D", "Descomplica")],
        [cl(ESP, LE, "Compreensão global do texto", "Crônica sobre o celular que decide as lembranças do usuário"),
         cl(ESP, DIG, "a função social das novas tecnologias", "Algoritmos que interferem nas escolhas pessoais")],
        "**Objetivo:** identificar o alvo da crítica numa crônica de opinião.\n\n**O que facilita:** as perguntas retóricas deixam a indignação clara.\n\n**O que dificulta:** palavras como *ingerencia* (interferência) e a ironia do título exigem leitura atenta; C e E usam termos que aparecem no texto (*obsoleto*, *alertas*).\n\n**Dados do INEP:** habilidade H6 de Linguagens; dificuldade mediana (nota equivalente 599).",
        "Peça que os alunos abram a galeria do celular e vejam as \"memórias\" que o aparelho sugere. Discuta: quem escolheu essas fotos? Ligue com o *1984* de Orwell e com a ideia de algoritmo.",
        "O debate sobre algoritmos que decidem o que vemos (redes sociais, galerias de fotos, recomendações) se intensificou com o uso de inteligência artificial nos celulares.",
        recp("grande_irmao", "livro1984", "obj"),
        fontes("2e")),
    "3-espanhol": mc(
        "No texto de Eduardo Galeano, os nomes do amigo mudam de lugar para lugar. Nos subúrbios de Havana, o amigo é \"mi tierra\" ou \"mi sangre\". Em Caracas, é \"mi pana\" (de *panadería*, fonte do bom pão \"para as fomes da alma\") ou \"mi llave\" (chave). E Mario Benedetti explica a chave: quando vivia em Buenos Aires, **nos tempos do terror**, carregava no chaveiro **cinco chaves de casas de cinco amigos**, \"as chaves que o salvaram\".\n\nA pergunta: em função de quê variam as expressões para \"amigo\"?",
        "Cada nome mostra **o que o amigo faz** naquele lugar: é terra e sangue (pertencimento), é pão (alimento da alma), é chave (abrigo, salvação na ditadura argentina). O nome muda conforme o **papel da amizade em diferentes contextos**. Resposta **C**.",
        {"A": "Os subúrbios de Havana são só um dos lugares citados; o texto não trata de características dos subúrbios.",
         "B": "O texto não mede a força da ligação espiritual. A \"fome da alma\" é uma das funções do amigo, não o critério que explica todos os nomes.",
         "D": "O pão de *pana* é metáfora de alimento para a alma, não refeição em volta da mesa.",
         "E": "Não há graus de intimidade (amigo mais próximo ou menos próximo). Todos os nomes indicam amizade forte; o que muda é a função."},
        "Quando o texto explica de onde vem cada nome (\"pana, por panadería\"; \"llave, por llave\"), pergunte: o que essa origem diz sobre **para que serve** o amigo?",
        [rec("galeano_livros", "enunciado"), rec("desc3e", "correta", "Descomplica")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Variação regional das palavras para amigo (pana, llave)"),
         cl(ESP, LIT, PSOC, "Galeano, Benedetti e a ditadura argentina: amizade como abrigo")],
        "**Objetivo:** relacionar a variação de vocabulário ao contexto de uso.\n\n**O que facilita:** o texto é curto e explica as palavras.\n\n**O que dificulta:** foi a questão mais difícil do bloco de espanhol. É preciso ligar \"tiempos del terror\" à ditadura e perceber que o critério é a função do amigo; E (intimidade) é tentadora.\n\n**Dados do INEP:** habilidade H8 de Linguagens; dificuldade dificílima (nota equivalente 714).",
        "Pergunte como os alunos chamam um amigo (parça, mano, brother, chegado) e de onde vem cada palavra. Depois conte brevemente o que foi a ditadura argentina (1976-1983) para explicar por que uma chave podia salvar uma vida.",
        "Gírias para amigo mudam de região para região também no Brasil. Os 40 anos do fim da ditadura argentina, em 2023, trouxeram de volta o tema dos perseguidos que se escondiam em casas de amigos.",
        recp("galeano_livros", "obj"),
        fontes("3e")),
    "4-espanhol": mc(
        "Na canção \"Los niños de nuestro olvido\", cantada por Mercedes Sosa, o eu lírico mostra cenas de **crianças abandonadas**: uma que \"inventa um lar\" cheirando cola, outra que desvia de balas, outra que dorme encolhida na rua enquanto a piedade \"arma longe um presépio e brinca de Natal\", crianças que pedem esmola num bar e lavam para-brisas \"por um peso, por um pão\". Termina: se as flores do futuro crescem com tanta dor, **amanhã será um amanhã sem sol**.\n\nA pergunta: \"un mañana sin sol\" conclui uma crítica a quê?",
        "O título já acusa: são as crianças do **nosso esquecimento**. A sociedade vê o sofrimento e segue sua rotina (\"brinca de Natal\" longe dali). As crianças são \"as flores do futuro\"; se crescem na dor, o futuro será escuro. A crítica é ao **descaso diante da problemática de crianças em situação de rua**. Resposta **A**.",
        {"B": "As balas aparecem em um verso, mas a violência é uma das situações vividas pelas crianças; o foco é o abandono delas.",
         "C": "A canção mostra crianças pedindo esmola para denunciar a situação, não para criticar quem as estimula.",
         "D": "Lavar para-brisas é trabalho infantil de rua, citado como sintoma do abandono, não como tendência do mercado de trabalho.",
         "E": "Saúde não é tema da canção."},
        "Leia o **título** com atenção: \"de nuestro olvido\" já diz quem é criticado (nós, a sociedade que esquece). A metáfora final só fecha a ideia.",
        [rec("ass4e", "correta", "Plataforma Assaad"), rec("nuevo_cancionero", "enunciado"), rec("desc4e", "analise", "Descomplica")],
        [cl(ESP, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Canção de denúncia sobre crianças em situação de rua"),
         cl(ESP, LE, "Vocabulário e expressões em contexto", "Metáfora un mañana sin sol")],
        "**Objetivo:** interpretar uma metáfora que fecha a crítica social de uma canção.\n\n**O que facilita:** as cenas são concretas e o título é explícito.\n\n**O que dificulta:** cada distrator pega um verso isolado (balas, esmola, para-brisas).\n\n**Dados do INEP:** habilidade H5 de Linguagens; dificuldade facílima (nota equivalente 488).",
        "Ouça a canção com a turma. Peça que identifiquem, verso a verso, o que cada criança está fazendo e onde está o \"nós\" da canção (o adulto que esquece). Relacione com o Estatuto da Criança e do Adolescente.",
        "O número de crianças e adolescentes em situação de rua no Brasil é acompanhado pelo Cadastro Único e por levantamentos do Ministério dos Direitos Humanos; o tema reaparece em campanhas contra o trabalho infantil (12 de junho).",
        recp("nuevo_cancionero", "musica_arg", "obj"),
        fontes("4e", "https://plataformaassaad.com.br/questao-04-caderno-azul-do-enem-2022-espanhol/")),
    "5-espanhol": mc(
        "O cartaz \"Maternidades en tiempos de pandemia\", do coletivo feminista MURIG, diz que maternar nunca foi fácil e que o fechamento de escolas e creches na covid-19 aumentou o trabalho. Diz que a maternidade é **romantizada** e que se dá por certo que as mulheres \"nasceram para assumir a **crianza**\" (a criação dos filhos) mesmo com pouca ajuda do Estado e da sociedade. E conclui, em destaque: \"Para maternar **se necesita una tribu**, la crianza **no debería vivirse en soledad**\", com o desenho de um grupo grande de pessoas.\n\nA pergunta: para que são usadas as palavras *crianza* e *tribu*?",
        "*Crianza* é a criação dos filhos; *tribu* é um grupo, uma comunidade. A frase final diz que criar filhos exige uma \"tribo\" e não deve ser feito sozinha. As palavras evidenciam **a importância de uma rede de apoio para as mães na criação dos filhos**. Resposta **A**.",
        {"B": "O cartaz diz que \"nem todas vivem as mesmas condições\", mas não compara o trabalho de mães de classes diferentes.",
         "C": "O fechamento de escolas é citado no primeiro quadro como causa do aumento do trabalho, mas *crianza* e *tribu* aparecem na conclusão, que fala de apoio.",
         "D": "O cartaz **critica** a romantização (\"La maternidad está romantizada\"); não a confirma.",
         "E": "Não se fala de proteger os filhos do isolamento. O problema apontado é a solidão da mãe."},
        "A palavra *tribu* lembra o provérbio \"é preciso uma aldeia para criar uma criança\". Quando a pergunta cita palavras, procure a frase em que elas aparecem juntas.",
        [rec("desc5e", "correta", "Descomplica")],
        [cl(ESP, LE, "Vocabulário e expressões em contexto", "Sentido de crianza e tribu"),
         cl(ESP, ARG, "relação entre usos e propósitos comunicativos", "Cartaz feminista sobre maternidade e rede de apoio na pandemia")],
        "**Objetivo:** reconhecer o efeito de sentido de palavras-chave num cartaz de ativismo.\n\n**O que facilita:** a frase final em destaque e a imagem do grupo de pessoas.\n\n**O que dificulta:** *crianza* é falso amigo para quem pensa em \"criança\" (em espanhol, criança é *niño*); D usa a palavra *romantización*, presente no texto, mas com sentido invertido.\n\n**Dados do INEP:** habilidade H5 de Linguagens; dificuldade facílima (nota equivalente 487).",
        "Explique o falso cognato *crianza* (criação) × criança (*niño*). Proponha que a turma faça um cartaz parecido sobre quem forma a \"tribo\" que ajuda a criar as crianças na comunidade deles.",
        "Pesquisas sobre a pandemia mostraram que as mulheres acumularam mais trabalho doméstico e de cuidado. O debate sobre economia do cuidado chegou ao tema da redação do ENEM 2023.",
        recp("obj"),
        fontes("5e")),
}

salvar(PROVA, F)

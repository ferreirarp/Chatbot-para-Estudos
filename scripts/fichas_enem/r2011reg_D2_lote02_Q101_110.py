#!/usr/bin/env python3
"""ENEM 2011, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 101 a 110 (Linguagens)."""
from base import cl, mc, salvar
from r2011reg_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Páginas do Descomplica abertas no firecrawl em 27/12/2026 (endereços da lista docs/status/listas/descomplica_2011_D2.txt).
# Em todas as 10, a frase "A resposta correta da questão N ... é a alternativa X" traz o número certo da questão
# e a letra do gabarito oficial.
registrar("101", "onde-esta-honestidade-voce-tem-palacete-reluzente-tem-joias-e-criados-vontade-sem-ter-nenhuma/")
registrar("102", "quem-e-pobre-pouco-se-apega-e-um-giro-o-giro-no-vago-dos-gerais-que-nem-os-passaros-de-rios-e/")
registrar("103", "discussao-sobre-o-fim-livro-de-papel-com-chegada-da-midia-eletronica-lembra-discussao/")
registrar("104", "nao-tem-traducao-la-no-morro-se-eu-fizer-uma-falseta-risoleta-desiste-logo-frances-e/")
registrar("105", "danca-e-um-importante-componente-cultural-da-humanidade-o-folclore-brasileiro-e-rico-em-dancas/")
registrar("106", "cultivar-um-estilo-de-vida-saudavel-e-extremamente-importante-para-diminuir-o-risco-de-infarto-mas/")
registrar("107", "utilizadas-desde-antiguidade-colunas-elementos-verticais-de-sustentacao-foram-sofrendo/")
registrar("108", "conceitos-e-importancia-das-lutas-antes-de-se-tornarem-esporte-lutas-ou-artes-marciais/")
registrar("109", "o-tema-da-velhice-foi-objeto-de-estudo-de-brilhantes-filosofos-ao-longo-dos-tempos-um-dos-melhores/")
registrar("110", "nessa-estranha-dignidade-e-nesse-abandono-o-objeto-foi-exaltado-de-maneira-ilimitada-e-ganhou/")

EF = "Educação Física"
ARTES = "Artes"
PRT = "Produção e recepção de textos artísticos"
COR = "Estudo das práticas corporais"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
COESAO = ("uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos "
          "textos ou à construção da micro estrutura do texto")
FUN = "Funções da linguagem e comunicação (complemento)"
PATRIM = "produção de textos literários, sua recepção e a constituição do patrimônio literário nacional"
PROC = "produção literária e processo social"

F = {
    "101": mc(
        "**Texto I:** trecho da canção \"Onde está a honestidade?\", de Noel Rosa: \"Você tem palacete reluzente / Tem joias e criados à vontade / Sem ter nenhuma herança ou parente / Só anda de automóvel na cidade... / E o povo pergunta com maldade: / Onde está a honestidade? [...] / O seu dinheiro nasce de repente / E embora não se saiba se é verdade / Você acha nas ruas diariamente / Anéis, dinheiro e felicidade... / Vassoura dos salões da sociedade / [...] Promove festivais de caridade / Em nome de qualquer defunto ausente...\"\n**Texto II:** Noel Rosa nasceu em 1910, no Rio de Janeiro, e morreu aos 26 anos, de tuberculose. Muitas de suas letras representam a sociedade contemporânea, como se tivessem sido escritas no século XXI.\n\nA pergunta: por meio de quê se mostra a atualidade dessa canção?",
        "A canção descreve alguém que tem palacete, joias e criados \"sem ter nenhuma herança ou parente\", cujo dinheiro \"nasce de repente\" e que diz achar dinheiro na rua. A explicação absurda e a pergunta \"Onde está a honestidade?\" são **irônicas**: sugerem que essa riqueza tem **origem duvidosa**. Esse tema continua atual. Resposta **A**.",
        {"B": "A canção não critica os ricos em geral; critica quem enriquece sem explicação.",
         "C": "A \"maldade\" do povo é desconfiança; a canção dá razão a ela, não a critica.",
         "D": "Quem pergunta pela honestidade é o povo, não um grupo privilegiado.",
         "E": "Os festivais de caridade são mais um sinal de fachada da personagem, não o centro da crítica."},
        "O personagem tem riqueza \"sem ter nenhuma herança\" e diz que acha dinheiro na rua. A canção acredita nessa explicação?",
        recs("101"),
        [cl(POR, LIT, PATRIM, "Canção de Noel Rosa e sua atualidade"),
         cl(POR, LIT, PROC, "Ironia e crítica social")],
        prof("101",
             "reconhecer a ironia como o recurso que torna atual a crítica da canção.",
             "os versos sobre o dinheiro que \"nasce de repente\" deixam a crítica bem clara.",
             "a alternativa B parece próxima, mas generaliza a crítica para todos os ricos.",
             "A H17 pede reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional; aqui o passo decisivo é ligar a ironia sobre o enriquecimento suspeito a situações de hoje."),
        "Peça que os alunos tragam uma notícia recente sobre enriquecimento sem explicação e escolham versos da canção que poderiam servir de comentário a ela.",
        "O Brasil tem uma lei contra a lavagem de dinheiro desde 1998 (Lei 9.613), que obriga bancos e outras empresas a comunicar movimentações suspeitas.",
        recsp("101"),
        fontes("101")),
    "102": mc(
        "Trecho de \"Grande Sertão: Veredas\", de Guimarães Rosa. O narrador, Riobaldo, hoje fazendeiro, conta: \"Quem é pobre, pouco se apega, é um giro-o-giro no vago dos gerais, que nem os pássaros de rios e lagoas.\" Ele pergunta a Zé-Zim, seu melhor meeiro (lavrador que divide a colheita com o dono da terra), por que não cria galinhas-d'angola; Zé-Zim responde: \"Eu gosto muito de mudar...\". Riobaldo diz que um dia ele vai embora, e que lhe dá proteção, a mesma que sua própria mãe recebeu quando ele era menino: a família Guedes, \"gente melhor do lugar\", ao se mudar, levou junto Riobaldo e a mãe.\n\nA pergunta: por que o texto destaca a relação de dependência entre agregados e fazendeiros?",
        "Zé-Zim é livre para ir embora (\"gosto muito de mudar\"), mas não tem terra: vive como meeiro e depende da \"proteção\" do fazendeiro. Riobaldo conta que ele e a mãe também viveram assim, levados pela família Guedes. O texto mostra que a vida do sertanejo pobre é marcada por uma **dupla condição: é livre e, ao mesmo tempo, dependente**. Resposta **D**.",
        {"A": "Riobaldo diz que dá proteção a Zé-Zim; e ele mesmo saiu da pobreza levado pelos Guedes, não só pelo próprio trabalho.",
         "B": "O texto não conta a transformação de um meeiro em proprietário.",
         "C": "Zé-Zim é chamado de \"risonho e habilidoso\"; o texto não denuncia preguiça.",
         "E": "Riobaldo não se distancia: conta a própria história de dependência."},
        "Zé-Zim pode ir embora quando quiser? E pode viver sem a terra e a proteção de alguém? Que palavra resume essas duas situações juntas?",
        recs("102"),
        [cl(POR, LIT, PROC, "Desigualdade no campo em \"Grande Sertão: Veredas\""),
         cl(POR, LIT, PATRIM, "Guimarães Rosa e o sertão")],
        prof("102",
             "reconhecer, num trecho de Guimarães Rosa, a relação de dependência entre agregados e fazendeiros.",
             "o enunciado já explica o contexto (concentração de terras e dependência).",
             "a linguagem de Guimarães Rosa (\"giro-o-giro no vago dos gerais\", \"ele tora\", \"ninguém discrepa\") e as alternativas longas, que exigem conferir cada parte com o texto.",
             "A H17 pede reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional; aqui o passo decisivo é ver na história de Zé-Zim e de Riobaldo uma desigualdade que persiste no campo brasileiro."),
        "Leia o trecho em voz alta e peça que os alunos \"traduzam\" para a linguagem de hoje as frases \"pouco se apega\", \"ele tora\" e \"eu dou proteção\". Depois discutam o que essa proteção cobra em troca.",
        "\"Grande Sertão: Veredas\" foi publicado em 1956. A parceria agrícola, como a meação, é regulada no Brasil pelo Estatuto da Terra, de 1964.",
        recsp("102"),
        fontes("102")),
    "103": mc(
        "Crônica de Braulio Tavares: a discussão sobre \"o fim do livro de papel\" com a chegada da mídia eletrônica lembra a discussão sobre o fim do folheto de cordel. Os folhetos talvez não existam daqui a 100 ou 200 anos, mas os poemas dos cordelistas continuarão sendo publicados e lidos, em CD-ROM, livro eletrônico ou o que vier. \"O texto é uma espécie de alma imortal, capaz de reencarnar em corpos variados: página impressa, livro em Braille, folheto, [...] arquivo PDF...\" Qualquer texto pode se reencarnar nesses formatos, seja Moby Dick, seja um livro de piadas.\n\nA pergunta: que ponto de vista o cronista defende?",
        "O cronista compara o texto a uma \"alma imortal\" que pode \"reencarnar\" em vários \"corpos\" (impresso, folheto, PDF). Ou seja, o suporte pode mudar ou desaparecer, mas o texto continua. Ele defende que **os textos continuarão vivos e poderão ser reproduzidos em novas tecnologias, mesmo que os livros desapareçam**. Resposta **D**.",
        {"A": "O cronista diz que o folheto pode acabar, mas os poemas de cordel continuarão sendo lidos.",
         "B": "Ele não defende a permanência do livro impresso; admite que ele pode desaparecer.",
         "C": "O texto não fala do fim do prazer de ler.",
         "E": "É o contrário: as obras continuarão sendo lidas em outros formatos."},
        "Na comparação do cronista, o que é a \"alma\" e o que são os \"corpos\"? Qual dos dois é imortal?",
        recs("103"),
        [cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Ponto de vista numa crônica"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Texto e suporte")],
        prof("103",
             "identificar o ponto de vista do cronista sobre o futuro do livro impresso.",
             "a metáfora da alma que reencarna em vários corpos resume a tese.",
             "as alternativas misturam a ideia de que o suporte pode acabar (que o cronista aceita) com a de que o texto acaba (que ele rejeita).",
             "A H4 pede reconhecer posições críticas aos usos sociais que são feitos das linguagens; aqui o passo decisivo é separar o suporte do texto e perceber que o cronista critica a ideia de que o fim do papel seria o fim da leitura."),
        "Peça que os alunos listem todos os suportes em que já leram uma mesma história (livro, celular, filme, áudio). Discutam o que muda e o que permanece de um suporte para outro.",
        "Em 2018, o Iphan registrou a literatura de cordel como patrimônio cultural imaterial do Brasil.",
        recsp("103"),
        fontes("103")),
    "104": mc(
        "Trecho do samba \"Não tem tradução\", de Noel Rosa: \"Lá no morro, se eu fizer uma falseta / A Risoleta desiste logo do francês e do inglês / A gíria que o nosso morro criou / Bem cedo a cidade aceitou e usou / [...] Essa gente hoje em dia que tem mania de exibição / Não entende que o samba não tem tradução no idioma francês / Tudo aquilo que o malandro pronuncia / Com voz macia é brasileiro, já passou de português / Amor lá no morro é amor pra chuchu / As rimas do samba não são I love you / E esse negócio de alô, alô boy e alô Johnny / Só pode ser conversa de telefone.\"\n\nA pergunta: nesse samba, usando a metalinguagem (a linguagem falando da própria linguagem), o que o poeta propõe?",
        "O samba fala da própria língua do samba: a gíria do morro foi aceita pela cidade, o que o malandro fala \"é brasileiro, já passou de português\", e \"amor pra chuchu\" vale mais do que \"I love you\". O poeta **valoriza a fala popular brasileira como patrimônio linguístico e forma legítima de identidade nacional**, e ironiza quem se exibe com palavras estrangeiras. Resposta **C**.",
        {"A": "É o contrário: o samba rejeita o francês e o inglês.",
         "B": "O samba não defende o português padrão; valoriza a gíria e a fala do malandro (\"já passou de português\").",
         "D": "O samba fala de língua e identidade, não de mudar valores sociais por causa de um novo ritmo.",
         "E": "Quem é ironizado é quem tem \"mania de exibição\" com palavras estrangeiras, não a malandragem."},
        "Releia os versos \"Tudo aquilo que o malandro pronuncia / Com voz macia é brasileiro\". O poeta está criticando ou defendendo essa fala?",
        recs("104"),
        [cl(POR, LIT, PATRIM, "Samba e identidade linguística"),
         cl(POR, FUN, "Funções da linguagem", "Metalinguagem numa canção")],
        prof("104",
             "reconhecer, num samba metalinguístico, a valorização da fala popular como identidade nacional.",
             "o contraste entre \"amor pra chuchu\" e \"I love you\" é bem marcado.",
             "a alternativa B confunde valorizar a língua do Brasil com defender a norma padrão; o samba valoriza justamente o que \"já passou de português\".",
             "A H20 pede reconhecer a importância do patrimônio linguístico para a preservação da memória e da identidade nacional; aqui o passo decisivo é ver a gíria do morro como parte desse patrimônio."),
        "Peça que os alunos listem palavras estrangeiras que usam no dia a dia e procurem equivalentes populares em português. Discutam quando cada forma é usada e por quê.",
        "Em 2007, o Iphan registrou as matrizes do samba no Rio de Janeiro (partido-alto, samba de terreiro e samba-enredo) como patrimônio cultural imaterial do Brasil.",
        recsp("104"),
        fontes("104")),
    "105": mc(
        "Trecho da Proposta Curricular de Educação Física de São Paulo (2009): \"A dança é um importante componente cultural da humanidade. O folclore brasileiro é rico em danças que representam as tradições e a cultura de várias regiões do país. Estão ligadas aos aspectos religiosos, festas, lendas, fatos históricos, acontecimentos do cotidiano e brincadeiras e caracterizam-se pelas músicas animadas (com letras simples e populares), figurinos e cenários representativos.\"\n\nA pergunta: como elemento folclórico, o que a dança revela?",
        "O texto liga as danças folclóricas a muitos aspectos da vida de um povo: religião, festas, lendas, fatos históricos, cotidiano e brincadeiras. A alternativa que abrange tudo isso é a A: a dança revela **manifestações afetivas, históricas, ideológicas, intelectuais e espirituais de um povo**, refletindo seu modo de se expressar no mundo. Resposta **A**.",
        {"B": "Diz \"desconsiderando fatos históricos\", mas o texto cita os fatos históricos.",
         "C": "O texto não diz que o religioso se sobrepõe a aspectos políticos.",
         "D": "O texto não fala de ranking das danças mais originais.",
         "E": "O texto não diz que as lendas são inverdades nem que servem apenas ao lazer."},
        "Conte quantos aspectos o texto liga às danças folclóricas. Qual alternativa não deixa nenhum de fora e não acrescenta restrições?",
        recs("105"),
        [cl(EF, COR, "a dança", "Danças folclóricas brasileiras"),
         cl(EF, COR, "o corpo no mundo dos símbolos e como produção da cultura", "Dança como expressão cultural")],
        prof("105",
             "reconhecer a dança folclórica como expressão de vários aspectos da cultura de um povo.",
             "o texto lista os aspectos ligados às danças.",
             "as alternativas erradas começam bem e depois acrescentam uma restrição (\"desconsiderando\", \"sobrepondo\", \"apenas\").",
             "A H9 pede reconhecer as manifestações corporais como originárias de necessidades cotidianas de um grupo social; aqui o passo decisivo é ligar a dança folclórica à religião, à história e ao cotidiano da comunidade que a criou."),
        "Peça que cada grupo pesquise uma dança folclórica de uma região do Brasil e apresente de que festa, lenda ou fato histórico ela vem.",
        "Em 2012, a Unesco declarou o frevo, de Pernambuco, Patrimônio Cultural Imaterial da Humanidade.",
        recsp("105"),
        fontes("105")),
    "106": mc(
        "Texto da revista Época (2009): \"Cultivar um estilo de vida saudável é extremamente importante para diminuir o risco de infarto, mas também de problemas como morte súbita e derrame. [...] Além disso, é importante para o controle da pressão arterial, dos níveis de colesterol e de glicose no sangue. Também ajuda a diminuir o estresse e aumentar a capacidade física, fatores que, somados, reduzem as chances de infarto.\"\n\nA pergunta: que afirmação sobre as relações entre as ideias do texto está correta?\nA) \"Além disso\" marca uma sequenciação de ideias.\nB) \"mas também\" inicia oração que exprime contraste.\nC) \"como\", em \"como morte súbita e derrame\", introduz uma generalização.\nD) \"Também\" exprime uma justificativa.\nE) \"fatores\" retoma \"níveis de colesterol e de glicose no sangue\".",
        "\"Além disso\" acrescenta uma nova vantagem do estilo de vida saudável (o controle da pressão, do colesterol e da glicose) às que já foram ditas. Ele **encadeia as ideias, somando informação**. Resposta **A**.",
        {"B": "\"Não só... mas também\" soma ideias (adição), não exprime contraste.",
         "C": "\"Como\" introduz exemplos (morte súbita e derrame), uma especificação, não uma generalização.",
         "D": "\"Também\" acrescenta mais um benefício; não justifica nada.",
         "E": "\"Fatores\" retoma o que vem logo antes: diminuir o estresse e aumentar a capacidade física."},
        "Troque \"Além disso\" por \"E mais\" e veja se o sentido muda. Depois faça o mesmo teste com \"mas também\".",
        recs("106"),
        [cl(POR, ALP, COESAO, "Conectivos e retomada"),
         cl(POR, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Valor de \"além disso\", \"mas também\" e \"como\"")],
        prof("106",
             "identificar o valor dos conectivos e de um termo de retomada num texto informativo.",
             "\"Além disso\" é um conectivo de adição bem conhecido.",
             "\"mas\" costuma ser ensinado como conectivo de oposição, e em \"mas também\" ele soma; o aluno também precisa achar a que \"fatores\" se refere.",
             "A H18 pede identificar os elementos que concorrem para a progressão temática e para a organização de textos; aqui o passo decisivo é reconhecer \"Além disso\" como o elemento que faz o texto avançar acrescentando informação."),
        "Dê aos alunos o texto sem os conectivos e peça que os recoloquem. Depois discutam quais trocas mudariam o sentido (por exemplo, trocar \"Além disso\" por \"No entanto\").",
        "A Organização Mundial da Saúde recomenda que adultos façam de 150 a 300 minutos de atividade física moderada por semana.",
        recsp("106"),
        fontes("106")),
    "107": mc(
        "Desenho de Oscar Niemeyer das colunas do Palácio da Alvorada, publicado pela revista Veja (\"Brasília 50 anos\", 2009): duas colunas que se abrem em curvas largas, finas no ponto em que tocam a laje e alargando-se para baixo, com uma pequena figura humana entre elas. Legenda: \"IMODESTO. 'As colunas do Alvorada podiam ser mais simples de construir, sem aquelas curvas. Mas foram elas que o mundo inteiro copiou.'\" O enunciado lembra que as colunas existem desde a Antiguidade e que Niemeyer trouxe inovações a elas.\n\nA pergunta: o que se observa no desenho das colunas do Palácio da Alvorada?",
        "O desenho é feito com poucos traços: duas grandes **linhas curvas opostas** em cada coluna, que se encontram em ponta no alto e se abrem embaixo. Essa forma simples ficou marcante a ponto de ser copiada \"pelo mundo inteiro\". Resposta **B**: o traçado simples de amplas linhas curvas opostas, resultando em formas marcantes.",
        {"A": "Não há capitel (o topo decorado das colunas clássicas); a coluna termina em ponta.",
         "C": "As curvas são simétricas, mas não há distorção nem saliência na base.",
         "D": "O desenho transmite leveza, não peso nem rebuscamento.",
         "E": "São poucas curvas, sem ornamentos."},
        "Conte quantas linhas Niemeyer usou em cada coluna. O desenho parece pesado e cheio de enfeites ou leve e simples?",
        recs("107"),
        [cl(ARTES, PRT, "Artes Visuais", "Arquitetura moderna: Niemeyer e as colunas do Alvorada"),
         cl(ARTES, PRT, "Conteúdos estruturantes das linguagens artísticas", "Linha e forma no desenho")],
        prof("107",
             "descrever as características formais das colunas do Palácio da Alvorada a partir do desenho do arquiteto.",
             "o desenho tem poucos traços, e a legenda destaca as curvas.",
             "as alternativas usam termos técnicos (capitel, rebuscamento) e trocam a leveza das curvas por peso ou excesso.",
             "A H12 pede reconhecer diferentes funções da arte, do trabalho da produção dos artistas em seus meios culturais; aqui o passo decisivo é ver como Niemeyer transforma um elemento de sustentação em forma de valor estético."),
        "Mostre fotos de uma coluna grega e das colunas do Alvorada lado a lado e peça que os alunos desenhem cada uma com o menor número possível de linhas. Compare os desenhos.",
        "Niemeyer recebeu o Prêmio Pritzker, considerado o mais importante da arquitetura, em 1988, e morreu em 2012, aos 104 anos.",
        recsp("107"),
        fontes("107")),
    "108": mc(
        "Texto de Educação Física (2008): \"Antes de se tornarem esporte, as lutas ou as artes marciais tiveram duas conotações principais: eram praticadas com o objetivo guerreiro ou tinham um apelo filosófico como concepção de vida bastante significativo.\" Hoje as artes marciais se espalham pelo mundo, ora pela necessidade de sobrevivência ou de \"defesa pessoal\", ora como filosofia de vida.\nO enunciado lembra que brigas de torcidas e gangues que se apropriam de gestos das lutas resultam muitas vezes em mortes, e diz que o verdadeiro objetivo da aprendizagem desses movimentos foi mal compreendido.\n\nA pergunta: qual é o verdadeiro objetivo das lutas que foi mal compreendido?",
        "O texto lembra que as lutas tinham \"um apelo filosófico como concepção de vida\". Quem usa os golpes para brigar ignora essa dimensão. O verdadeiro objetivo é que as lutas **desenvolvam o autocontrole, o respeito ao outro e a formação do caráter**. Resposta **B**.",
        {"A": "O objetivo guerreiro é uma origem histórica, não o objetivo do aprendizado hoje.",
         "C": "Golpes agressivos contra o adversário são justamente o uso mal compreendido de que fala o enunciado.",
         "D": "O texto não diz que os princípios filosóficos mudaram com a disseminação.",
         "E": "Repete o texto sobre como as lutas se espalharam, mas não responde qual é o objetivo mal compreendido."},
        "O enunciado critica quem usa golpes de luta para brigar. Qual dimensão das lutas, citada no texto, essas pessoas ignoram?",
        recs("108"),
        [cl(EF, COR, "as lutas", "Lutas e artes marciais: origem e valores"),
         cl(EF, COR, "práticas corporais e autonomia", "Autocontrole e respeito ao adversário")],
        prof("108",
             "reconhecer os valores formativos das lutas em contraste com o uso violento de seus gestos.",
             "o texto cita a dimensão filosófica das lutas.",
             "a alternativa certa não está escrita no texto; o aluno precisa inferir que \"filosofia de vida\" envolve autocontrole e respeito, e as alternativas A e E repetem trechos do texto sem responder à pergunta.",
             "A H11 pede reconhecer a linguagem corporal como meio de interação social; aqui o passo decisivo é ver que o gesto da luta muda de sentido conforme a relação com o outro (respeito ou agressão)."),
        "Convide a turma a listar regras de conduta de uma arte marcial (cumprimento, respeito ao mestre e ao adversário) e discuta por que elas existem.",
        "O judô é esporte olímpico desde os Jogos de Tóquio de 1964, e o caratê estreou nos Jogos de Tóquio 2020, realizados em 2021.",
        recsp("108"),
        fontes("108")),
    "109": mc(
        "Texto da revista Época (2008): o tema da velhice foi estudado por muitos filósofos. Um dos melhores livros sobre o assunto é \"A Arte do Envelhecimento\", do romano Cícero. Ele nota que todas as idades têm seus encantos e seus problemas, e aponta um paradoxo: todos sonhamos com uma vida longa, mas, quando chegamos lá, em vez de celebrar, caímos na melancolia e na amargura. \"Ler as palavras de Cícero sobre envelhecimento pode ajudar a aceitar melhor a passagem do tempo.\"\n\nA pergunta: qual é o objetivo do autor?",
        "A última frase revela o objetivo: ler Cícero \"pode ajudar a aceitar melhor a passagem do tempo\". O autor lembra que toda idade tem encantos e critica a amargura de quem chega à velhice. Ele quer **mostrar que é possível aceitar o envelhecimento sem angústia**. Resposta **E**.",
        {"A": "Que a velhice é inevitável é um pressuposto, não o objetivo do texto.",
         "B": "O texto não conta fatos; apresenta ideias de Cícero para convencer o leitor.",
         "C": "É o contrário: o texto diz que a velhice também tem encantos.",
         "D": "O texto propõe aceitar a passagem do tempo, não lutar contra ela."},
        "Leia a última frase do texto. Ela diz que Cícero ajuda a fazer o quê?",
        recs("109"),
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Objetivo do autor"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Argumento de autoridade: Cícero")],
        prof("109",
             "inferir o objetivo do autor a partir dos argumentos apresentados.",
             "a frase final explicita o objetivo.",
             "a alternativa D lembra o nome da seção da revista (\"Antienvelhecimento\") e pode atrair quem não lê o texto até o fim.",
             "A H23 pede inferir em um texto quais são os objetivos de seu produtor e quem é seu público alvo, pela análise dos procedimentos argumentativos utilizados; aqui o passo decisivo é ler a citação de Cícero como argumento a favor da aceitação da velhice."),
        "Peça que os alunos entrevistem uma pessoa idosa sobre o que há de bom em sua idade e comparem as respostas com a ideia de Cícero de que todas as idades têm seus encantos.",
        "O Estatuto da Pessoa Idosa (Lei 10.741, de 2003) garante direitos às pessoas com 60 anos ou mais no Brasil.",
        recsp("109"),
        fontes("109")),
    "110": mc(
        "Imagem: \"Tronco com cadeira\" (1964), de Nelson Leirner: um tronco de árvore grosso e cortado, com uma cadeira de madeira encaixada nele, como se o atravessasse. Texto de Aniela Jaffé sobre o simbolismo nas artes: \"Nessa estranha dignidade e nesse abandono, o objeto foi exaltado de maneira ilimitada e ganhou um significado que se pode considerar mágico. Daí sua 'vida inquietante e absurda'. Tornou-se ídolo e, ao mesmo tempo, objeto de zombaria. Sua realidade intrínseca foi anulada.\"\n\nA pergunta: que características a obra apresenta?",
        "A cadeira, objeto do dia a dia, aparece presa a um tronco: não serve mais para sentar. O texto explica o efeito: o objeto ganha \"um significado mágico\" e sua \"realidade intrínseca foi anulada\", isto é, ele deixa de ser o que era e passa a ter outro sentido. A obra faz uma **releitura do objeto**, afastando-o de sua função e de sua aparência habitual. Resposta **D**: características abstracionistas e de releitura do objeto.",
        {"A": "A cadeira perde a função; não há sofisticação decorativa.",
         "B": "A obra não tem formas geométricas abstratas nem a exaltação da velocidade e da máquina do futurismo.",
         "C": "A obra não é feita de módulos repetidos.",
         "E": "A cadeira é um objeto do cotidiano, mas a obra a tira do cotidiano em vez de representá-lo."},
        "A cadeira presa ao tronco ainda serve para sentar? Segundo o texto, o que acontece com a \"realidade\" do objeto?",
        recs("110"),
        [cl(ARTES, PRT, "Artes Visuais", "Arte contemporânea e ressignificação do objeto"),
         cl(ARTES, PRT, "Conteúdos estruturantes das linguagens artísticas", "Objeto, função e símbolo")],
        prof("110",
             "relacionar a obra de Nelson Leirner ao texto sobre o objeto que ganha novo significado.",
             "a imagem mostra claramente a cadeira fora de sua função.",
             "o rótulo \"abstracionistas\" não descreve bem uma obra feita com objetos reconhecíveis; o aluno precisa chegar à resposta pela segunda parte (\"releitura do objeto\") e pela eliminação das outras.",
             "A H13 pede analisar as diversas produções artísticas como meio de explicar diferentes culturas e padrões de beleza; aqui o passo decisivo é ligar o deslocamento da cadeira à anulação de sua \"realidade intrínseca\" descrita no texto.",
             extra="Nota ao professor: \"abstracionistas\" é discutível para uma obra com objetos reconhecíveis (ela se aproxima mais da arte-objeto e da assemblage). A resposta se sustenta pela \"releitura do objeto\" e pela eliminação das outras alternativas; vale comentar isso com a turma."),
        "Peça que os alunos escolham um objeto comum e proponham uma forma de tirá-lo de sua função para que ganhe outro sentido. Discutam que efeito cada proposta causa.",
        "Em 1917, Marcel Duchamp apresentou um mictório com o título \"A Fonte\", obra que se tornou referência para a arte que dá novo sentido a objetos do cotidiano.",
        recsp("110"),
        fontes("110")),
}

if __name__ == "__main__":
    salvar(PROVA, F)

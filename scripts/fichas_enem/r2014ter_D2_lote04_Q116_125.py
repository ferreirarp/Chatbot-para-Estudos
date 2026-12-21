#!/usr/bin/env python3
"""ENEM 2014, 3ª aplicação, 2º dia (caderno 6): fichas das questões 116 a 125 (Linguagens)."""
from base import cl, mc, salvar
from r2014ter_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/"
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 21/12/2026). Chaves em texto.
# Letra vista nos resumos: 117 B, 118 D (Assaad e Agatha), 119 E, 120 D, 121 A, 122 A, 123 A, 124 B.
# 116 e 125: os resumos citam o texto da alternativa correta ("neologismo" em 116; "sentido literal" em 125).
# Todas coincidem com o gabarito oficial.
registrar("116", AS + "?p=41777")
registrar("117", AS + "questao-117-caderno-cinza-enem-2014-terceira-aplicacao-2-dia/")
registrar("118", AS + "?p=41846",
          AG + "artes/teatro/14-enem-2014-3-aplicacao-os-mesmos-objetivos-que-a-teatrologa-spolin-propoe-para-o-espetaculo-sao-validos-em.php")
registrar("119", AS + "?p=41847")
registrar("120", AS + "questao-120-caderno-cinza-enem-2014-terceira-aplicacao-2-dia/")
registrar("121", AS + "questao-121-caderno-cinza-enem-2014-terceira-aplicacao-2-dia/")
registrar("122", AS + "?p=41850")
registrar("123", AS + "?p=41851",
          AG + "literatura/modernismo-2/02-enem-2014-3-aplicacao-olhou-para-o-teto-a-telha-parecia-um-quadrado-de-doce.php")
registrar("124", AS + "questao-124-caderno-cinza-enem-2014-terceira-aplicacao-2-dia/")
registrar("125", AS + "?p=41920")

EF, ARTES = "Educação Física", "Artes"
TXT = "Estudo do texto"
ESFERAS = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
COR = "Estudo das práticas corporais"
ART = "Produção e recepção de textos artísticos"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
       "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
ASSOC = ("associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros "
         "(épico/narrativo, lírico e dramático) e formas diversas")

F = {
    "116": mc(
        "Poema \"Retrato do artista quando coisa\", de Manoel de Barros: \"A menina apareceu grávida de um gavião. / Veio falou para a mãe: o gavião me **desmoçou**.\" Naquele tempo \"não havia limites para ser\": pessoas viravam árvore, pedras viravam rouxinóis. Depois veio a ordem das coisas, e só as palavras não foram castigadas: \"As palavras continuam com seus **deslimites**.\"\n\nA pergunta: que processo originou as palavras \"desmoçou\" e \"deslimites\"?",
        "As duas palavras não existem no dicionário: o poeta as **criou**, juntando o prefixo \"des-\" a \"moça\" e a \"limites\". Criar palavras novas é o **neologismo**, recurso que Manoel de Barros usa para dar força expressiva ao poema (o próprio poema diz que as palavras têm \"deslimites\"). Resposta **B**.",
        {"A": "Estrangeirismo é usar palavra de outra língua; \"desmoçou\" e \"deslimites\" são formadas com elementos do português.",
         "C": "Arcaísmo é usar palavra antiga, que caiu em desuso; aqui as palavras são novas.",
         "D": "Brasileirismo é palavra ou expressão típica do português do Brasil já em uso; estas foram inventadas pelo poeta.",
         "E": "Jargão é o vocabulário de uma profissão ou grupo; não há linguagem profissional no poema."},
        "Você encontraria \"desmoçou\" no dicionário? Que pedaços formam essa palavra?",
        recs("116"),
        [cl(POR, GRA, "Morfologia (classes de palavras)", "Neologismo por prefixação (des-)"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Manoel de Barros e a invenção de palavras")],
        prof("116",
             "reconhecer o neologismo como criação de palavras com finalidade expressiva.",
             "o último verso (\"As palavras continuam com seus deslimites\") explica o próprio recurso.",
             "D e C usam nomes de outros fenômenos do léxico, que o aluno precisa distinguir."),
        "Peça que a turma crie neologismos com o prefixo \"des-\" (como \"desmoçou\") e escreva um verso com cada um.",
        "Manoel de Barros, poeta de Mato Grosso do Sul conhecido pelas palavras inventadas, continua entre os poetas mais lidos nas escolas.",
        recsp("116"),
        fontes("116")),
    "117": mc(
        "Texto: os discursos sobre exercício físico carregam valores influenciados sobretudo pela **mídia**; o **envelhecimento** natural passa a ser visto como **descuido** com o corpo. Imagem: um **idoso** magro, de cueca, chinelos e óculos, levanta halteres diante de um espelho; o **reflexo** mostra um **jovem musculoso**, de corpo atlético, levantando os mesmos halteres.\n\nA pergunta: ao analisar a imagem, o que ela apresenta?",
        "O espelho mostra o que o idoso deseja ver: o **corpo jovem, musculoso e atlético**. A imagem critica a ideia, vinda da mídia, de que o **exercício é a fórmula para a juventude eterna** e, com ela, para o sucesso; envelhecer passa a parecer falha pessoal. Resposta **B**.",
        {"A": "A imagem não mostra o corpo como máquina de peças que funcionam; mostra o desejo de um corpo ideal.",
         "C": "A imagem mostra a negação do envelhecimento, e não o respeito ao desenvolvimento humano.",
         "D": "O que aparece é só a aparência física desejada, não o corpo em suas dimensões psíquica e cultural.",
         "E": "A imagem não apresenta o exercício como oportunidade para todos; ela critica a busca de um padrão impossível."},
        "O que o idoso vê no espelho? Por que o reflexo é tão diferente dele?",
        recs("117"),
        [cl(EF, COR, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Corpo jovem e atlético como padrão"),
         cl(EF, COR, "exercício físico e saúde", "Envelhecimento e exercício")],
        prof("117",
             "interpretar a imagem como crítica ao culto do corpo jovem e atlético.",
             "o contraste entre o idoso e o reflexo é evidente.",
             "E atrai porque o idoso se exercita por estética; o aluno precisa ver que a imagem critica, e não celebra, essa busca."),
        "Peça que a turma compare propagandas de academia e de produtos \"antienvelhecimento\" e discuta que corpo elas apresentam como ideal.",
        "Muitas cidades oferecem academias ao ar livre e atividades físicas para idosos, com foco em saúde e autonomia, não em aparência.",
        recsp("117"),
        fontes("117")),
    "118": mc(
        "Texto de Ingrid Koudela (\"Jogos teatrais\"): segundo a teatróloga **Viola Spolin**, o teatro deve ser uma manifestação viva e espontânea. Assim como a plateia é pouco estimulada por **emoções do passado**, o jogador no palco **não explora a si mesmo** (suas emoções) por identificação subjetiva, mas **atua em função do momento presente**.\n\nA pergunta: no jogo teatral, com liberdade de ação e contato com o ambiente, como se desenvolve a ação espontânea?",
        "O texto opõe duas formas de atuar: buscar emoções antigas do ator (passado) ou reagir ao que acontece **agora** no jogo. Spolin defende a segunda. A ação espontânea permite **experienciar emoções novas, que surgem no presente**, sem explorar as velhas emoções do ator. Resposta **D**.",
        {"A": "O jogo teatral não oculta a atuação nem dispensa novas emoções; ele as busca no presente.",
         "B": "O texto diz que emoções do passado estimulam pouco; o jogo não parte da lembrança.",
         "C": "O texto afirma que o jogador não explora os próprios sentimentos por identificação subjetiva.",
         "E": "Spolin não defende um processo subjetivo do ator; o texto o rejeita."},
        "Segundo o texto, o jogador busca emoções do passado ou reage ao momento presente?",
        recs("118"),
        [cl(ARTES, ART, "Teatro", "Jogos teatrais de Viola Spolin"),
         cl(ARTES, ART, "Conteúdos estruturantes das linguagens artísticas", "Espontaneidade e momento presente na atuação")],
        prof("118",
             "compreender o princípio dos jogos teatrais de atuar em função do presente.",
             "o texto opõe claramente passado (emoções antigas) e presente.",
             "C e E usam a ideia de exploração subjetiva, que o texto rejeita; quem lê rápido pode inverter o sentido."),
        "Proponha um jogo teatral simples (por exemplo, \"Onde estou?\", em que cada aluno entra numa cena e reage ao ambiente criado pelos colegas) e discuta a diferença entre reagir e lembrar.",
        "Os jogos teatrais de Spolin são usados em aulas de teatro nas escolas e em grupos de improvisação, que fazem espetáculos a partir de sugestões da plateia.",
        recsp("118"),
        fontes("118")),
    "119": mc(
        "Poema \"Resumo\", de Adélia Prado: \"Gerou os filhos, os netos, / Deu à casa o ar de sua graça / e vai morrer de câncer.\" O modo como ela pousa para um retrato \"é o da que, afinal, **aceitou ser dispensável**\". \"Espera, **sem uivos**, a campa, a tampa, a inscrição: 1906-1970. SAUDADE DOS SEUS, LEONORA.\"\n\nA pergunta: o poema apresenta uma mulher cuja vida se \"resume\". O que a expressão poética revela?",
        "A vida de Leonora se resume ao papel que lhe foi dado: **ter filhos e cuidar da casa**. Cumprido esse papel, ela \"aceitou ser dispensável\" e espera a morte \"sem uivos\", isto é, sem revolta. O poema revela **resignação diante da condição social imposta** à mulher. Resposta **E**.",
        {"A": "O poema não mostra contradições nem diz que a mulher era infeliz; mostra aceitação.",
         "B": "Não há queixa contra as obrigações do dia a dia; a mulher não expressa frustração.",
         "C": "Leonora não busca identidade; ela aceita o papel que a família e a sociedade lhe deram.",
         "D": "Não há fuga ou disfarce (subterfúgio): a mulher encara a morte sem protesto."},
        "O que significa \"aceitou ser dispensável\"? E esperar a morte \"sem uivos\"?",
        recs("119"),
        [cl(POR, LIT, "produção literária e processo social", "Adélia Prado e a condição da mulher"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Poema \"Resumo\": a vida resumida a um epitáfio")],
        prof("119",
             "reconhecer a resignação da mulher diante do papel social que lhe foi imposto.",
             "as expressões \"aceitou ser dispensável\" e \"sem uivos\" apontam a resposta.",
             "a palavra \"condição social imposta\" exige que o aluno ligue a vida de Leonora (filhos, netos, casa) ao papel tradicional da mulher, o que o poema não diz com todas as letras."),
        "Peça que a turma escreva um \"resumo\" em versos da vida de uma mulher da família, de outra geração, e compare com o poema.",
        "Adélia Prado, poeta mineira, é uma das vozes mais conhecidas da poesia brasileira contemporânea e segue presente em antologias e vestibulares.",
        recsp("119"),
        fontes("119")),
    "120": mc(
        "Texto I: em 30 de outubro de 1938, uma rádio dos Estados Unidos transmitiu a adaptação de Orson Welles para \"A guerra dos mundos\", de H. G. Wells, no formato de **noticiário**: um meteoro caía em Nova Jersey e dele saíam seres com tentáculos. **A população ficou histérica**, acreditando numa invasão real.\nTexto II: a novela brasileira \"**Escrava Isaura**\" fez tanto sucesso no exterior que, **em Cuba, o governo cancelou o racionamento de energia** durante o horário da novela.\n\nA pergunta: quais foram os efeitos sociais dessas transmissões, respectivamente?",
        "No rádio, a ficção apresentada como notícia fez as pessoas **tomarem a ficção por realidade**: alterou o **modo de perceber a realidade**. Na TV, o sucesso da novela levou o governo cubano a mudar uma medida oficial: **interferiu em decisões oficiais**. Resposta **D**.",
        {"A": "Os textos não falam em negar a tecnologia; e a novela não gerou resistência política em Cuba.",
         "B": "Os textos não tratam de queda no número de leitores nem de veto a autores.",
         "C": "O episódio do rádio mostra o poder do meio, não suas limitações; e o texto II não fala em independência política da TV.",
         "E": "Os textos não desvalorizam a literatura (as obras foram adaptadas por serem famosas) nem dizem que o regime cubano mudou."},
        "O que os ouvintes acreditaram durante a transmissão do rádio? O que o governo de Cuba fez por causa da novela?",
        recs("120"),
        [cl(POR, DIG, "a função social das novas tecnologias", "Rádio e televisão: efeitos sociais da ficção"),
         cl(POR, TXT, ESFERAS, "Textos informativos sobre adaptações")],
        prof("120",
             "identificar os efeitos sociais da ficção transmitida pelo rádio e pela TV.",
             "os dois textos descrevem os efeitos de forma direta (histeria; racionamento cancelado).",
             "o aluno precisa traduzir os fatos para as expressões abstratas da alternativa (\"modo de apreensão da realidade\", \"decisões oficiais\")."),
        "Peça que a turma compare o episódio de 1938 com a circulação de notícias falsas nas redes sociais hoje.",
        "Notícias falsas e vídeos manipulados por inteligência artificial (deepfakes) renovam o debate sobre como os meios de comunicação mudam a percepção da realidade.",
        recsp("120"),
        fontes("120")),
    "121": mc(
        "Texto I: o modelo de **pirâmide social** (muitos excluídos na base, poucos privilegiados no topo) se repete no acesso à **cibercultura**; mesmo com telecentros e computadores nas escolas, os conectados no Brasil são, em sua maioria, das **camadas mais altas**.\nTexto II: quadrinho em dois quadros. No primeiro, um aluno pergunta a outro: \"Na sua escola tem computador?\"; o outro responde: \"Tem, mas...\". No segundo, **muitos alunos se amontoam em volta de um único computador**.\n\nA pergunta: o que os dois textos problematizam?",
        "Os dois textos mostram que a tecnologia existe, mas **não chega de fato a todos**: no texto I, quem está conectado são os mais ricos; no texto II, há computador, mas um só para muitos alunos. Ambos problematizam a **distância entre o avanço das tecnologias e o acesso efetivo** de todas as classes sociais. Resposta **A**.",
        {"B": "Os textos não falam em restrição de dinheiro a determinadas regiões.",
         "C": "A escola do quadrinho tem computador (\"Tem, mas...\"); o problema é a quantidade, e o texto I fala da sociedade, não só da escola.",
         "D": "Os textos não tratam de falta de formação dos alunos nem de uso inadequado.",
         "E": "Nenhum dos textos menciona professores."},
        "O que vem depois do \"Tem, mas...\" no quadrinho? E quem, segundo o texto I, está conectado no Brasil?",
        recs("121"),
        [cl(POR, DIG, "a função social das novas tecnologias", "Exclusão digital"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Quadrinho e texto sobre acesso à tecnologia")],
        prof("121",
             "relacionar texto verbal e quadrinho na crítica à desigualdade de acesso à tecnologia.",
             "o \"Tem, mas...\" e a cena do segundo quadro deixam a crítica clara.",
             "C atrai porque fala de escolas, mas contradiz o quadrinho (a escola tem computador)."),
        "Peça que a turma levante, na própria escola, quantos computadores há por aluno e quantos colegas têm internet em casa.",
        "Na pandemia de covid-19, a falta de computador e de internet em casa atrapalhou o ensino remoto de muitos estudantes de escola pública.",
        recsp("121"),
        fontes("121")),
    "122": mc(
        "Trecho de \"Grande sertão: veredas\", de Guimarães Rosa: o narrador, Riobaldo, pergunta-se: \"Pecados, vagância de pecados. Mas, a gente **estava com Deus? Jagunço podia?**\" Jagunço é \"criatura paga para crimes\". Ele pergunta ao companheiro Jõe (\"broreiro peludo do Riachão do Jequitinhonha\") se jagunços podiam \"esperar de Deus perdão de proteção\". Jõe responde: \"Uai? Nós vive...\".\n\nA pergunta: no fragmento, o que o narrador revela com sua linguagem?",
        "O trecho é feito de **perguntas sem resposta** (\"Jagunço podia?\", \"Que podia?\"). Riobaldo quer saber se homens que matam por dinheiro podem contar com a **proteção de Deus**, e a resposta de Jõe não resolve nada. O narrador revela **inquietação por não saber** se os jagunços podem ou não ser protegidos por Deus. Resposta **A**.",
        {"B": "Riobaldo se pergunta sobre a relação do jagunço com Deus, mas não declara insatisfação profunda com sua condição.",
         "C": "Riobaldo duvida que Jõe possa dar \"sensata resposta\"; Jõe não é apresentado como homem estudado.",
         "D": "A dúvida é específica (a proteção de Deus aos jagunços), não sobre a vida após a morte em geral.",
         "E": "O trecho mostra dúvida, não arrependimento nem medo declarado."},
        "Quantas perguntas Riobaldo faz no trecho? Ele chega a uma resposta?",
        recs("122"),
        [cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Guimarães Rosa e a linguagem do sertão"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Riobaldo: dúvida sobre Deus e o jagunço")],
        prof("122",
             "identificar a inquietação religiosa do narrador expressa pelas perguntas.",
             "as perguntas repetidas mostram a dúvida.",
             "o vocabulário de Guimarães Rosa (\"roupilhando\", \"toleima\", \"broreiro\") pode assustar; B, D e E exageram o sentimento do narrador."),
        "Peça que a turma reescreva o trecho em linguagem atual e discuta o que se perde e o que se ganha com a troca.",
        "\"Grande sertão: veredas\" já ganhou adaptações para a televisão e para o cinema e segue entre os livros mais estudados da literatura brasileira.",
        recsp("122"),
        fontes("122")),
    "123": mc(
        "Poema \"A despropósito\", de Adélia Prado: \"Olhou para o teto, a telha parecia um quadrado de doce. / **Ah! —** falou sem se dar conta de que descobria, / durando desde / a infância, aquela hora do dia\" (galo cantando, trator, camadas de terra, a lata batendo no fundo da cisterna). \"Quando insistiram, **vem jantar, que esfria**, / ele foi e disse antes de comer: / **'Qualidade de telha é essas de antigamente'**.\"\n\nA pergunta: o poema se aproxima da prosa por apresentar o quê?",
        "O poema usa recursos próprios da narrativa: **travessão** (\"Ah! —\"), versos com **pontuação de frase comum** (orações que continuam de um verso para o outro, como numa prosa) e **marcas da fala** (\"vem jantar, que esfria\", \"Qualidade de telha é essas de antigamente\"). Resposta **A**.",
        {"B": "O poema tem versos e usa linguagem figurada (\"a telha parecia um quadrado de doce\").",
         "C": "Há um personagem num lugar, mas ele não descreve memórias; o narrador conta uma cena do presente que remete à infância.",
         "D": "A fala do personagem não é \"na voz do eu lírico\"; e a alternância de discursos não é o traço principal.",
         "E": "O poema está em terceira pessoa (\"Olhou\", \"falou\", \"ele foi\"), não em primeira."},
        "Quem fala no poema: \"eu\" ou \"ele\"? Que sinais de pontuação e que falas lembram uma história contada?",
        recs("123"),
        [cl(POR, LIT, ASSOC, "Poesia próxima da prosa"),
         cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Herança modernista em Adélia Prado")],
        prof("123",
             "identificar os recursos narrativos que aproximam o poema da prosa.",
             "o travessão e as falas aparecem com destaque.",
             "C, D e E descrevem traços que parecem narrativos; o aluno precisa conferir cada detalhe (E falha na pessoa do narrador)."),
        "Peça que a turma reescreva o poema como um parágrafo de prosa e discuta o que muda no ritmo e no efeito.",
        "A poesia de Adélia Prado, que fala do cotidiano da casa e da família, aparece com frequência em antologias escolares.",
        recsp("123"),
        fontes("123")),
    "124": mc(
        "Tirinha \"Grump\", de Orlandeli: o tio pensa em pedir ao sobrinho ajuda para entender o **acordo ortográfico** (\"pra essa molecada é moleza\"). Ele digita: \"Olá, sobrinho. Beleza? Por acaso você está por dentro das regras do acordo ortográfico?\". O sobrinho responde em **internetês**: \"Falaaaaaa Tiunnnnmm!! Blz???!!!! :-) Axo q Naumm eh dificium naumm!!!!! Passa aki em ksaaaaaa Q nois aprendihh juntuuuuu !!!!! :P hsuahuhuhs...\". O tio pensa: \"Melhor pensar em outra coisa.\"\n\nA pergunta: o que a situação do último quadrinho indica?",
        "O sobrinho escreve na linguagem típica de **chats e mensagens instantâneas** (abreviações, letras repetidas, emoticons, risada \"hsuahuh\"). Diante disso, o tio desiste: ele **não está familiarizado** com esse código. Resposta **B**.",
        {"A": "O sobrinho entendeu a pergunta e respondeu; quem não acompanha a linguagem é o tio.",
         "C": "A informalidade em si não impede a comunicação; o tio desiste porque não domina o internetês.",
         "D": "A tirinha não diz que o tio deve evitar a norma-padrão na internet.",
         "E": "A tirinha não permite afirmar que o sobrinho desconhece a norma-padrão; ele usa o registro de chat, adequado à conversa on-line."},
        "Por que o tio decide \"pensar em outra coisa\"? Que tipo de escrita o sobrinho usou?",
        recs("124"),
        [cl(POR, ALP, CTX, "Internetês e registro informal"),
         cl(POR, DIG, "os recursos linguísticos e os gêneros digitais", "Linguagem de chats e mensagens instantâneas")],
        prof("124",
             "reconhecer o internetês como código que o tio não domina.",
             "a resposta do sobrinho e a reação do tio são visuais e engraçadas.",
             "C é a armadilha: parece correta, mas a tirinha mostra falta de familiaridade do tio com o código, não um impedimento causado pela informalidade."),
        "Peça que a turma \"traduza\" a mensagem do sobrinho para a norma-padrão e discuta em que situações cada registro é adequado.",
        "O Novo Acordo Ortográfico, tema da tirinha, já está em vigor no Brasil, e a linguagem de internet continua convivendo com a norma-padrão.",
        recsp("124"),
        fontes("124")),
    "125": mc(
        "Art. 5º da Constituição de 1988: \"Todos são iguais perante a lei, sem distinção de qualquer natureza, garantindo-se aos brasileiros e aos estrangeiros residentes no País a inviolabilidade do direito à vida, à liberdade, à igualdade, à segurança e à propriedade.\" O enunciado diz que a **objetividade** do gênero lei se manifesta no **alto grau de formalidade**.\n\nA pergunta: como essas características aparecem na estrutura do texto?",
        "Uma lei precisa ter **um só sentido** para todos, sem margem a interpretações figuradas. Por isso usa **palavras de sentido literal** (denotativo): \"vida\", \"liberdade\", \"igualdade\" significam exatamente o que dizem. Resposta **C**.",
        {"A": "Há palavras com sufixo (\"inviolabilidade\"), mas a sufixação não é o que garante a objetividade.",
         "B": "As frases seguem, em geral, a ordem direta (sujeito, verbo, complemento), não a indireta.",
         "D": "O artigo é um período longo e composto (com a oração \"garantindo-se...\"), não uma sequência de períodos simples.",
         "E": "Não há substantivos compostos relevantes no artigo."},
        "Alguma palavra do artigo tem sentido figurado? Por que uma lei evita metáforas?",
        recs("125"),
        [cl(POR, GRA, "Semântica e sentido das palavras", "Sentido denotativo (literal)"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Linguagem da lei: objetividade e formalidade")],
        prof("125",
             "relacionar a objetividade do texto legal ao uso de palavras de sentido literal.",
             "o próprio enunciado fala em objetividade, ligada ao sentido literal.",
             "A, B, D e E citam aspectos gramaticais que o aluno precisa conferir no texto; D atrai porque o artigo parece \"simples\"."),
        "Peça que a turma reescreva o art. 5º com uma metáfora e discuta por que isso tornaria a lei ambígua.",
        "O art. 5º da Constituição, que reúne os direitos e garantias fundamentais, é citado com frequência em debates sobre igualdade e privacidade.",
        recsp("125"),
        fontes("125")),
}

salvar(PROVA, F)

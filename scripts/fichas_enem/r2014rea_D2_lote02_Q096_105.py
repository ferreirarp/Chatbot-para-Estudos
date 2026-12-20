#!/usr/bin/env python3
"""ENEM 2014, 2ª aplicação, 2º dia (caderno 6): fichas das questões 96 a 105 (Linguagens)."""
from base import cl, mc, salvar
from r2014rea_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
registrar("96", "interfaces-um-dos-mais-importantes-componentes-hipertexto-e-sua-interface-interfaces/", AS + "27699")
registrar("97", "liberada-judoca-arabe-faz-historia-nos-jogos-olimpicos-de-londres-aos-16-anos-de-idade-judoca/", AS + "27703")
registrar("98", "soneto-oh-paginas-da-vida-que-eu-amava-rompei-vos-nunca-mais-tao-desgracado-ardei-lembra/", AS + "27707")
registrar("99", "ave-raiva-desta-noite-baita-lasca-furia-abrupta-louca-besta-vaca-solta-ruiva-luz-que-contra-o-di/", AS + "27709")
registrar("100", "giocondas-gemeas-existencia-de-uma-segunda-pintura-da-mona-lisa-gioconda-de-leonardo-da-vinci/", AS + "27711",
          AG + "linguagens/narracao-e-descricao/14-enem-ppl-2014-para-cumprir-sua-funcao-social-o-genero-noticia-precisa-divulgar-informacoes-novas-no-texto.php")
registrar("101", "saiba-impedir-que-os-cavalos-de-troia-abram-guarda-de-seu-computador-lenda-da-guerra-de-troia-co/", AS + "27765")
registrar("102", "abrimos-o-brasil-todo-o-mundo-mas-queremos-que-o-brasil-seja-brasil-queremos-conservar-nossa-r/", AS + "27767")
registrar("103", "o-veneno-bem-imagine-que-voce-cortou-o-rosto-e-em-vez-de-dar-pontos-o-seu-medico-passa-uma/", AS + "27771")
registrar("104", "os-esportes-podem-ser-classificados-levando-se-em-consideracao-diversos-criterios-como-quantidade/", AS + "27774")
# 105: a página do Descomplica aparece na busca como "Questão da prova azul ... Segunda Aplicação" (sem número),
# com o enunciado desta questão e a opção C.
registrar("105", "anuncios-publicitarios-geralmente-fazem-uso-de-elementos-verbais-e-nao-verbais-nessa-peca/", AS + "27776")

LP, EF = POR, "Educação Física"
TXT = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
COR = "Estudo das práticas corporais"
FUN = "Funções da linguagem e comunicação (complemento)"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
       "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
ESFERAS = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"

F = {
    "96": mc(
        "Texto \"Interfaces\": as interfaces permitem ver o conteúdo e definem como as pessoas interagem com a informação. O hipertexto retoma antigas interfaces da escrita e forma uma rede com \"interação amigável\". Segundo estudos da psicologia cognitiva, a memória humana entende e guarda melhor as informações organizadas em diagramas e mapas conceituais. \"Por isso, imagina-se que o hipertexto deva **favorecer o domínio mais rápido e fácil das informações**.\"\n\nA pergunta: de acordo com o texto, qual é a finalidade do hipertexto quanto à absorção e à manipulação das informações?",
        "A última frase responde: o hipertexto deve **favorecer o domínio mais rápido e fácil das informações**. Isso é o mesmo que **ajudar na apreensão das informações de modo mais eficaz e facilitado**. Resposta **E**.",
        {"A": "O texto diz que o hipertexto retoma antigas interfaces, mas isso descreve como ele funciona, não sua finalidade quanto à absorção das informações.",
         "B": "A psicologia cognitiva é citada como base do argumento; o hipertexto não serve para auxiliar esses estudos.",
         "C": "As representações cartográficas ganham importância por causa do hipertexto, mas ele não serve para amparar pesquisa de mapas.",
         "D": "O texto não diz que a finalidade do hipertexto é salientar a importância das tecnologias de informação."},
        "Leia a última frase do texto, a que começa com \"Por isso\". O que ela diz que o hipertexto deve favorecer?",
        recs("96"),
        [cl(LP, DIG, "a função social das novas tecnologias", "Hipertexto e apreensão da informação"),
         cl(LP, TXT, "modos de organização da composição textual", "Conclusão introduzida por \"por isso\"")],
        prof("96",
             "localizar no texto a finalidade atribuída ao hipertexto quanto à absorção das informações.",
             "a conclusão está na frase final, introduzida por \"por isso\".",
             "as alternativas erradas usam palavras do próprio texto (interfaces, psicologia cognitiva, cartografia) fora do papel que têm nele."),
        "Peça que a turma compare um verbete de enciclopédia impressa e um verbete de enciclopédia on-line e liste o que os links mudam na leitura.",
        "Mapas mentais e conceituais seguem usados como técnica de estudo, em papel ou em aplicativos.",
        recsp("96"),
        fontes("96")),
    "97": mc(
        "Notícia (Lancenet, 2012): aos 16 anos, a judoca **Wojdan Shaherkani** se tornou a primeira mulher da Arábia Saudita a disputar uma Olimpíada, em Londres. Ela superou o preconceito em seu país e o quase veto da Federação Internacional de Judô, que não queria permitir que lutasse com o **hijab**, o véu islâmico. A foto mostra a atleta lutando com uma touca preta na cabeça.\n\nA pergunta: no esporte de alto rendimento, o uso do véu pela lutadora representa o quê?",
        "O véu é uma exigência ligada à **cultura e à religião** da atleta. Ela só pôde competir porque se chegou a um acordo que permitiu usar uma versão adaptada do hijab. O uso do véu mostra a **influência de aspectos culturais e religiosos no esporte**. Resposta **D**.",
        {"A": "A Federação acabou permitindo o uso do véu adaptado; não houve descumprimento da regra.",
         "B": "O véu adaptado foi aprovado justamente para não oferecer risco às adversárias.",
         "C": "O véu não dá vantagem na luta; ele responde a uma exigência religiosa.",
         "E": "O texto fala do preconceito superado pela atleta, mas a pergunta é sobre o que o véu representa no esporte."},
        "Por que a atleta usa o véu? Isso tem a ver com regra do judô, com vantagem na luta ou com a cultura dela?",
        recs("97"),
        [cl(EF, COR, "o esporte", "Esporte de alto rendimento e diversidade cultural"),
         cl(EF, COR, "o corpo no mundo dos símbolos e como produção da cultura", "Hijab no judô olímpico")],
        prof("97",
             "relacionar o uso do véu na competição à influência da cultura e da religião no esporte.",
             "o texto chama o hijab de \"tradicional véu islâmico\".",
             "E atrai porque o texto fala de preconceito, mas a pergunta é sobre o significado do véu no esporte."),
        "Peça que a turma pesquise outros casos em que regras esportivas foram adaptadas por motivos culturais ou religiosos (uniformes, calendário de jogos).",
        "Desde 2017, a FIBA permite o uso de cobertura de cabeça no basquete, e outras federações também revisaram suas regras.",
        recsp("97"),
        fontes("97")),
    "98": mc(
        "Soneto de **Álvares de Azevedo** (*Lira dos vinte anos*, década de 1850, Ultrarromantismo): \"Oh! Páginas da vida que eu amava, / Rompei-vos! nunca mais! tão desgraçado!... [...] Em treva densa / Dentro do peito a existência finda / **Pressinto a morte na fatal doença!** / A mim a solidão da noite infinda! [...] Perdoa minha mãe — eu te amo ainda!\"\n\nA pergunta: nesse poema, a força expressiva da exacerbação romântica se identifica com o quê?",
        "O eu lírico rejeita a vida (\"Rompei-vos!\", \"Ardei, lembranças\"), sente a existência acabando (\"a existência finda\"), pressente \"a morte na fatal doença\" e pede a solidão da noite. Ele está **fixado na ideia da morte**, o que lhe traz um **tormento constante**. Essa obsessão com a morte é marca do Ultrarromantismo. Resposta **E**.",
        {"A": "A mãe aparece no último verso como despedida (\"Perdoa\"), não como salvação.",
         "B": "A mãe e a irmã são lembradas para serem deixadas para trás; o tom não é de saudade da infância, e sim de despedida.",
         "C": "O poema não é irônico; a melancolia é sincera e exagerada, como no Ultrarromantismo.",
         "D": "\"Dormir\" no penúltimo verso é imagem da morte, não de tédio."},
        "Quantas palavras ligadas à morte e ao fim você encontra no poema? O que o eu lírico \"pressente\"?",
        recs("98"),
        [cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Ultrarromantismo: Álvares de Azevedo"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Morte e sofrimento no soneto romântico")],
        prof("98",
             "identificar a fixação na morte como traço do Ultrarromantismo no soneto.",
             "o poema repete imagens de fim, treva, solidão e morte.",
             "A e B atraem porque a mãe e a irmã aparecem no poema, mas como despedida."),
        "Peça que a turma sublinhe no soneto cada palavra ligada a morte, noite e fim, e depois compare com um poema da primeira geração romântica (indianista).",
        "Álvares de Azevedo morreu aos 20 anos, em 1852, e a *Lira dos vinte anos* foi publicada depois de sua morte.",
        recsp("98"),
        fontes("98")),
    "99": mc(
        "Poema de **Paulo Leminski**: \"Ave a raiva desta noite / A baita lasca fúria abrupta / Louca besta vaca solta / Ruiva luz que contra o dia / Tanto e tarde madrugada.\"\n\nA pergunta: os efeitos sonoros e os jogos de imagens caracterizam a função poética da linguagem porque fazem o quê?",
        "O poema repete sons (\"ava\", \"aca\", \"uiva\"), cria rimas internas e imagens surpreendentes (\"louca besta vaca solta\"). O foco está na **própria forma da mensagem**, e não em informar ou convencer. Essa é a função poética: um **uso artístico da linguagem para provocar prazer estético**. Resposta **E**.",
        {"A": "Convencer o leitor a agir é a função conativa (apelativa), comum na propaganda.",
         "B": "Transmitir informações é a função referencial, e o poema não traz informação a ser seguida.",
         "C": "Os efeitos sonoros servem à beleza do poema, não a \"fazer ruído\" para chamar atenção.",
         "D": "Falar da própria linguagem, explicando o sentido das palavras, é a função metalinguística."},
        "Leia o poema em voz alta. Que sons se repetem? O poema quer informar, convencer ou causar um efeito estético?",
        recs("99"),
        [cl(LP, FUN, "Funções da linguagem", "Função poética em Leminski"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Sonoridade e imagens na poesia contemporânea")],
        prof("99",
             "reconhecer a função poética da linguagem pelos efeitos sonoros e jogos de imagem.",
             "as alternativas erradas descrevem as outras funções da linguagem de forma reconhecível.",
             "o aluno precisa saber distinguir as funções da linguagem, e C atrai quem pensa em \"efeitos sonoros\" ao pé da letra."),
        "Peça que a turma leia o poema em voz alta, marque as sílabas que se repetem e escreva um verso próprio com o mesmo jogo de sons.",
        "Leminski foi também tradutor e compositor, e seus poemas curtos circulam muito nas redes sociais.",
        recsp("99"),
        fontes("99")),
    "100": mc(
        "Notícia \"Giocondas gêmeas\" (Revista Planeta, 2012): o Museu do Prado, em Madri, confirmou a existência de uma segunda *Mona Lisa*. A tela era tida como cópia tardia, mas a restauração revelou uma paisagem toscana sob o fundo negro. Radiografias mostraram que é \"irmã gêmea\" do original, **provavelmente pintada por discípulos de Da Vinci sob sua supervisão**. O texto aponta diferenças entre as telas e termina: \"A descoberta **reforça a tese** de estudiosos [...] **de que assistentes de Da Vinci ajudaram na composição de telas importantes do mestre**.\"\n\nA pergunta: além da confirmação da tela gêmea e das diferenças, em que se centra o valor informativo do texto?",
        "Uma notícia precisa trazer **informação nova**. A novidade, além da tela gêmea, é que a descoberta **reforça a hipótese de que Da Vinci tinha assistentes** que o ajudavam nas obras. É o que a última frase destaca. Resposta **E**.",
        {"A": "A idade aparente da Mona Lisa é um detalhe da comparação, não a informação central.",
         "B": "A identidade de Lisa Gherardini já era conhecida; não é novidade.",
         "C": "Que Da Vinci é um artista do Renascimento é informação conhecida, e o texto nem a destaca.",
         "D": "O manto sobre o ombro é uma das diferenças entre as telas, já excluídas pelo enunciado."},
        "Uma notícia traz informação nova. Qual informação do texto ninguém sabia antes? Leia a última frase.",
        recs("100"),
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Notícia: informação nova como valor do texto"),
         cl(LP, TXT, ESFERAS, "Notícia de divulgação cultural sobre a Mona Lisa do Prado")],
        prof("100",
             "identificar a informação nova que dá valor a uma notícia de divulgação cultural.",
             "o enunciado lembra que a notícia precisa trazer informação nova.",
             "B atrai porque o nome de Lisa Gherardini parece uma revelação, mas é informação já conhecida."),
        "Peça que a turma sublinhe no texto o que é novidade e o que é informação já conhecida, e reescreva a notícia em um título e uma linha fina.",
        "Radiografias e outros exames de imagem são usados pelos museus para ver camadas escondidas sob a pintura, como o fundo negro da tela do Prado.",
        recsp("100"),
        fontes("100")),
    "101": mc(
        "Texto \"Saiba impedir que os cavalos de troia abram a guarda de seu computador\": como na lenda de Troia, o **cavalo de troia** (trojan) é um programa malicioso escondido num arquivo que parece útil. Ele é instalado **com o \"consentimento\" do usuário**, que executa o arquivo. \"Atualmente, o objetivo principal dos cavalos de troia é **roubar informações** de uma máquina.\" A regra para evitá-lo: não abrir arquivos de procedência duvidosa.\n\nA pergunta: pelo texto, qual é a finalidade desse programa?",
        "O texto diz que o objetivo principal é **roubar informações** e que o programa só age quando o usuário o **executa** sem saber o que é. Juntando as duas ideias: a finalidade é **usurpar dados do computador, mediante sua execução pelo usuário**. Resposta **E**.",
        {"A": "Os arquivos de procedência duvidosa são o meio de entrada do trojan; ele não rouba dados desses arquivos.",
         "B": "O texto cita o envio de spams como uso possível do computador, mas não fala em \"inserir senhas\".",
         "C": "O trojan não age sem o conhecimento do usuário no momento da instalação: ele depende de o usuário executar o arquivo.",
         "D": "Quem faz uso criminoso é o invasor, não o usuário induzido."},
        "O texto diz duas coisas importantes: qual é o objetivo principal do trojan e como ele entra no computador. Qual alternativa junta as duas?",
        recs("101"),
        [cl(LP, DIG, "a função social das novas tecnologias", "Segurança digital: o cavalo de troia"),
         cl(LP, TXT, ESFERAS, "Texto de divulgação tecnológica com analogia histórica")],
        prof("101",
             "identificar no texto a finalidade do cavalo de troia e a condição para que ele aja.",
             "o texto diz claramente que o objetivo atual é roubar informações.",
             "as alternativas misturam trechos verdadeiros do texto com relações erradas, e A atrai por citar \"arquivos de procedência duvidosa\"."),
        "Peça que a turma liste cuidados de segurança digital (não abrir anexos desconhecidos, desconfiar de links, usar senhas fortes) e crie um cartaz para a escola.",
        "Golpes que pedem para o usuário instalar um aplicativo ou abrir um anexo seguem entre os mais comuns, inclusive por mensagens de celular.",
        recsp("101"),
        fontes("101")),
    "102": mc(
        "Trecho de **Olavo Bilac**: \"Abrimos o Brasil a todo o mundo: mas **queremos que o Brasil seja Brasil**! Queremos conservar a nossa raça, a nossa história, e, principalmente, a nossa língua, que é toda a nossa vida, o nosso sangue, a nossa alma, a nossa religião.\"\n\nA pergunta: Bilac manifesta seu engajamento na identidade nacional e linguística ressaltando o quê?",
        "Bilac aceita a abertura ao mundo, mas insiste que \"o Brasil seja Brasil\" e repete \"nossa\": raça, história, língua, vida, alma. Ele afirma a **identidade brasileira**, a ideia de o povo **se reconhecer como brasileiro**, sobretudo pela língua. Isso é a **autorreferência do povo como brasileiro**. Resposta **E**.",
        {"A": "Bilac quer conservar a cultura, não transformá-la.",
         "B": "\"Religião\" aparece como metáfora da importância da língua, não como tema.",
         "C": "A abertura citada é ao mundo (imigração, contato), não à democracia.",
         "D": "O trecho não fala de comércio."},
        "Que palavra se repete várias vezes no trecho (\"nossa\")? O que Bilac quer conservar?",
        recs("102"),
        [cl(LP, LIT, "processos de formação literária e de formação nacional", "Olavo Bilac e a identidade nacional"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Discurso nacionalista e a língua como identidade")],
        prof("102",
             "reconhecer no discurso de Bilac a afirmação da identidade brasileira pela língua.",
             "a frase \"queremos que o Brasil seja Brasil\" resume a ideia.",
             "a palavra \"autorreferência\" pode parecer estranha; B atrai pela palavra \"religião\" no trecho."),
        "Peça que a turma relacione o trecho ao contexto da imigração do início do século XX e discuta se a ideia de \"conservar a língua\" faz sentido hoje.",
        "Olavo Bilac fez campanhas cívicas pelo serviço militar e é autor da letra do Hino à Bandeira.",
        recsp("102"),
        fontes("102")),
    "103": mc(
        "Reportagem \"O veneno do bem\" (Superinteressante): \"**Imagine que você cortou o rosto** e, em vez de dar pontos, o seu médico passa uma supercola feita de sangue de boi e veneno de cascavel. Isso pode mesmo acontecer. **Mas não se assuste.**\" O texto conta que pesquisadores da Unesp criaram uma cola de pele com veneno de serpente e lembra que, nos anos 1960, um médico brasileiro descobriu na jararaca a molécula que virou remédio contra a hipertensão.\n\nA pergunta: no trecho, para se aproximar do interlocutor, o que o autor faz?",
        "O texto começa com \"Imagine que você...\", pondo o leitor dentro da situação, e logo diz \"Mas não se assuste\", **antecipando a reação de medo** que o leitor teria ao ler sobre veneno de cobra. O autor **introduz o tema antecipando possíveis reações do leitor**. Resposta **C**.",
        {"A": "O texto evita linguagem técnica; usa \"supercola\" e expressões do dia a dia.",
         "B": "O texto não traz informações práticas para a vida do leitor; apresenta uma descoberta científica.",
         "D": "O texto não pressupõe que o leitor já se interessa pelo tema; ele tenta despertar esse interesse.",
         "E": "A descoberta é apresentada de forma resumida, não minuciosa."},
        "Releia as duas primeiras frases e a expressão \"Mas não se assuste\". Que reação do leitor o autor imagina?",
        recs("103"),
        [cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Estratégias de aproximação com o leitor na divulgação científica"),
         cl(LP, ALP, CTX, "Uso da segunda pessoa e do imperativo (\"imagine\", \"não se assuste\")")],
        prof("103",
             "identificar a estratégia do autor de antecipar a reação do leitor para se aproximar dele.",
             "\"Mas não se assuste\" mostra a antecipação de forma direta.",
             "D atrai quem acha que todo texto de revista trata de tema de interesse do leitor."),
        "Peça que a turma reescreva o primeiro parágrafo com outra estratégia de abertura (uma pergunta, um dado numérico) e compare o efeito.",
        "O captopril, remédio contra hipertensão desenvolvido a partir de estudos com o veneno da jararaca, é um dos exemplos mais citados de fármaco ligado à pesquisa brasileira.",
        recsp("103"),
        fontes("103")),
    "104": mc(
        "Texto de F. J. Gonzalez: os esportes podem ser classificados por vários critérios. Nos **esportes de invasão ou territoriais**, os competidores **entram no setor defendido pelo adversário** para atingir a meta contrária e pontuar, e ao mesmo tempo protegem a própria meta.\n\nA pergunta: quais são exemplos de esportes de invasão ou territoriais?",
        "No basquete, no handebol, no futebol e no futsal, os times dividem o mesmo espaço, **invadem o campo do adversário** para marcar (cesta ou gol) e defendem a própria meta. Todos são esportes de invasão. Resposta **D**.",
        {"A": "No voleibol, a rede separa os times, e ninguém invade a quadra do adversário.",
         "B": "A natação é esporte de marca individual, sem invasão de território.",
         "C": "Tênis de mesa, vôlei de praia, badminton e futevôlei são esportes de rede, com quadras separadas.",
         "E": "Ginástica é esporte técnico-combinatório, beisebol é de campo e taco, judô e taekwondo são lutas."},
        "Em quais esportes os dois times ocupam o mesmo espaço e um entra na área do outro para marcar?",
        recs("104"),
        [cl(EF, COR, "o esporte", "Classificação dos esportes: esportes de invasão")],
        prof("104",
             "identificar exemplos de esportes de invasão a partir de uma definição.",
             "a definição do texto é clara e as modalidades são conhecidas.",
             "A e B misturam três esportes de invasão com um que não é, e o aluno precisa conferir cada item."),
        "Peça que a turma classifique os esportes praticados na escola em invasão, rede, campo e taco, marca e combate, e justifique cada caso.",
        "A Base Nacional Comum Curricular usa essa classificação dos esportes (invasão, rede/parede, campo e taco, marca, precisão, técnico-combinatório e combate).",
        recsp("104"),
        fontes("104")),
    "105": mc(
        "Peça publicitária \"**MANUAL DO PEGADOR**\" (eusoulegalnotransito.com.br): seis \"regras\" numeradas com o verbo \"pegar\": \"Nada de pegar namorada do amigo. No máximo, pegue uma carona com ela\"; \"Já pegou uma ou duas ou três cervejas? Então pegue um táxi\"; \"**Pegou no copo, não pegue na direção**\"; \"Pro bicho não pegar, pegue táxi, ônibus ou carona. Só não pegue no volante depois de beber.\" Embaixo, a imagem de um ônibus e de um táxi.\n\nA pergunta: a imagem que simula um manual e o texto com uma variedade de língua específica pretendem o quê?",
        "A peça usa a **gíria jovem** \"pegador\" e o verbo \"pegar\" em vários sentidos para falar a língua dos jovens. O formato de manual dá \"regras\", e todas levam à mesma mensagem: **quem bebeu não dirige**, e deve usar táxi, ônibus ou carona. O objetivo é **promover a mudança de comportamento dos jovens em relação ao álcool e à direção**. Resposta **C**.",
        {"A": "Os itens não estão em ordem de gravidade; todos repetem a mesma mensagem com jogos de palavras.",
         "B": "\"Não pegar a namorada do amigo\" é só o gancho de humor; o conselho real é sobre bebida e direção.",
         "D": "A peça não diz que o ônibus ou o táxi é seguro \"independentemente do consumo de álcool\"; diz que é a escolha para quem bebeu.",
         "E": "A \"gatinha que não bebeu\" é sugerida por não ter bebido, não por ser mulher."},
        "Quantas vezes aparece o verbo \"pegar\"? Todos os itens levam a que conselho?",
        recs("105"),
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Campanha de trânsito: álcool e direção"),
         cl(LP, ALP, CTX, "Gíria jovem e polissemia do verbo \"pegar\"")],
        prof("105",
             "relacionar o formato de manual e a linguagem jovem ao objetivo de mudar comportamentos no trânsito.",
             "a frase \"Pegou no copo, não pegue na direção\" resume a campanha.",
             "B e E atraem quem para no humor dos primeiros itens sem ver a mensagem de conjunto."),
        "Peça que a turma liste os sentidos do verbo \"pegar\" na peça e crie outra campanha usando uma gíria atual com vários sentidos.",
        "A Lei Seca (Lei 11.705/2008, endurecida em 2012) prevê tolerância zero para álcool ao volante no Brasil.",
        recsp("105"),
        fontes("105")),
}

salvar(PROVA, F)

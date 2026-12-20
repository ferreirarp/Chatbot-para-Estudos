#!/usr/bin/env python3
"""ENEM 2014, 2ª aplicação, 2º dia (caderno 6): fichas das questões 126 a 135 (Linguagens)."""
from base import cl, mc, salvar
from r2014rea_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
registrar("126", "internet-amplia-o-que-queremos-e-desejamos-pessoas-alienadas-se-alienam-mais-na-internet-pessoa/", AS + "27735")
registrar("127", "tendencia-dos-nomes-o-nome-e-uma-das-primeiras-coisas-que-nao-escolhemos-na-vida/", AS + "27737")
registrar("128", "ha-o-hipotrelico-o-termo-e-novo-de-impensada-origem-e-ainda-sem-definicao-que-lhe-apanhe-em-todas/", AS + "27739",
          AG + "linguagens/funcoes-da-linguagem/11-enem-ppl-2014-nesse-trecho-de-uma-obra-de-guimaraes-rosa-depreende-se-a-predominancia-de-uma-das-funcoes-da.php")
registrar("129", "eu-vo-transmiti-po-sinho-logo-uma-passage-muito-importante-qu-eu-iscutei-um-velho-de-nome-ricardo/", AS + "27741")
# 130: a página do Descomplica aparece na busca sem número ("Questão da prova azul"), com este enunciado e a letra B.
registrar("130", "essa-propaganda-visa-convencer-maes-de-que-o-canal-de-televisao-e-adequado-aos-seus-filhos/", AS + "27743")
registrar("131", "contam-numa-anedota-que-certo-dia-rui-barbosa-saiu-ruas-da-cidade-e-se-assustou-com/", AS + "27794")
registrar("132", "reciclar-e-parte-da-solucao-o-lixo-e-um-grande-problema-da-sustentabilidade-literalmente-todo/", AS + "27796")
registrar("133", "senhora-mae-noooosssa-esse-seu-cabelo-novo-ficou-lindo-parece-que-voce-e-tipo-mais-jovem/", AS + "27798")
registrar("134", "historia-de-assombracao-ah-eu-alembro-uma-historia-que-aconteceu-com-meu-tii-era-dia-de-sexta/", AS + "27800")
registrar("135", "e-mail-no-ambiente-de-trabalho-t-c-consultor-e-palestrante-de-assuntos-ligados-ao-mercado-de/", AS + "27802")

LP = POR
TXT = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
GRA = "Gramática da língua portuguesa (complemento)"
CTX = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
       "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
COES = ("uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos "
        "textos ou à construção da micro estrutura do texto")
ESFERAS = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"

F = {
    "126": mc(
        "Texto de J. M. Moran: \"**A internet amplia o que queremos e desejamos.** Pessoas alienadas se alienam mais na internet. Pessoas interessantes tornam a comunicação com a internet mais interessante. Pessoas abertas utilizam a internet para promover mais interação [...]. Pessoas individualistas se fecham mais ainda nos ambientes digitais.\" O autor conclui que aproveitaremos melhor a internet se equilibrarmos as interações presenciais com as digitais.\n\nA pergunta: na opinião do autor, o que faz a internet?",
        "A primeira frase traz a tese: a internet **amplia** o que as pessoas já são. Os exemplos confirmam: o alienado fica mais alienado, o aberto fica mais aberto, o individualista se fecha mais. A internet **potencializa as características das pessoas**. Resposta **E**.",
        {"A": "O texto não diz que a internet cria mais alienados; diz que quem já é alienado se aliena mais.",
         "B": "Quem tem dificuldade de relacionamento muitas vezes foge para o virtual; o problema não se resolve.",
         "C": "Os individualistas se fecham mais ainda; a internet não resolve o individualismo.",
         "D": "O equilíbrio entre presencial e digital é o que o autor recomenda que nós façamos, não algo que a internet faz."},
        "Leia a primeira frase do texto. Os exemplos seguintes confirmam ou contrariam essa frase?",
        recs("126"),
        [cl(LP, DIG, "a função social das novas tecnologias", "Internet como amplificadora de comportamentos"),
         cl(LP, ARG, "organização e progressão textual", "Tese no início e exemplos que a confirmam")],
        prof("126",
             "identificar a tese do autor sobre o efeito da internet nas pessoas.",
             "a tese está na primeira frase, e os exemplos a repetem.",
             "D atrai porque o equilíbrio aparece no texto, mas como recomendação do autor."),
        "Peça que a turma escreva mais dois exemplos no mesmo modelo (\"Pessoas ___ ___ mais na internet\") a partir da própria experiência.",
        "Pesquisas sobre redes sociais discutem como os algoritmos reforçam o que o usuário já procura, criando as chamadas \"bolhas\".",
        recsp("126"),
        fontes("126")),
    "127": mc(
        "Texto \"A tendência dos nomes\": \"O nome é uma das primeiras coisas que não escolhemos na vida. Estará inscrito nos registros: na maternidade, no RG, no CPF, no obituário etc. **Enfim**, uma escolha que não fizemos nos acompanha do berço ao túmulo, pois na lápide se dirá que ali jaz Fulano de Tal.\"\n\nA pergunta: com que intenção foi usada a palavra \"enfim\"?",
        "Depois de listar os documentos em que o nome aparece (da maternidade ao obituário), o autor usa \"**enfim**\" para **fechar o raciocínio**: o nome nos acompanha \"do berço ao túmulo\". \"Enfim\" equivale a \"em suma\" ou \"por fim\" e introduz uma **conclusão**. Resposta **D**.",
        {"A": "Que o nome não é escolhido pela pessoa foi dito na primeira frase; \"enfim\" não explica isso.",
         "B": "O texto não fala que os nomes são imutáveis.",
         "C": "O texto não fala da importância dos nomes, e sim de que eles nos acompanham.",
         "E": "A ideia de que ninguém escolhe o próprio nome está antes do \"enfim\", não depois."},
        "Troque \"enfim\" por \"em resumo\" ou \"concluindo\". O sentido muda?",
        recs("127"),
        [cl(LP, ALP, COES, "Conectivo conclusivo \"enfim\""),
         cl(LP, ARG, "organização e progressão textual", "Enumeração seguida de conclusão")],
        prof("127",
             "identificar o valor conclusivo de \"enfim\" na progressão do texto.",
             "\"enfim\" vem depois de uma lista e fecha a ideia.",
             "B e C trazem ideias plausíveis sobre nomes, mas que não estão no texto."),
        "Peça que a turma escreva um parágrafo com uma enumeração e um \"enfim\" conclusivo, sobre um objeto que nos acompanha a vida toda.",
        "Desde 2022, a Lei 14.382 permite que maiores de 18 anos mudem o prenome em cartório uma vez, sem precisar de processo judicial.",
        recsp("127"),
        fontes("127")),
    "128": mc(
        "Trecho de **Guimarães Rosa** (*Tutameia*): \"Há o **hipotrélico**. O termo é novo, de impensada origem e ainda sem definição [...]. Para a prática, tome-se hipotrélico querendo dizer: antipodático, sengraçante imprizido; ou talvez, vice-dito: indivíduo pedante, importuno agudo, falta de respeito para com a opinião alheia. [...] tratando-se de palavra inventada, e [...] embirrando o hipotrélico em não tolerar neologismos, começa ele por se negar nominalmente a própria existência.\"\n\nA pergunta: que função da linguagem predomina no trecho?",
        "O trecho **apresenta uma palavra** (\"hipotrélico\"), discute sua origem e **tenta defini-la** com sinônimos (\"indivíduo pedante, importuno agudo\"). Usa a língua para **falar da própria língua**. Essa é a função **metalinguística**. Resposta **A**.",
        {"B": "O foco não é um fato do mundo; é uma palavra e seu significado.",
         "C": "\"Tome-se\" e \"sabe-se\" não testam o canal de comunicação, como \"alô\" ou \"entendeu?\".",
         "D": "Há criação de palavra, mas o trecho se dedica a defini-la; e a ideia de que palavras novas são \"necessárias para textos em prosa\" está errada.",
         "E": "\"Talvez\" não basta para dar ao trecho um caráter de expressão das emoções do autor."},
        "Sobre o que o trecho fala: sobre um fato, sobre o autor ou sobre uma palavra?",
        recs("128"),
        [cl(LP, FUN, "Funções da linguagem", "Função metalinguística em Guimarães Rosa"),
         cl(LP, GRA, "Semântica e sentido das palavras", "Neologismo e definição: \"hipotrélico\"")],
        prof("128",
             "reconhecer a função metalinguística num trecho que define uma palavra inventada.",
             "o trecho se apresenta como uma definição de palavra.",
             "D atrai pela criação de palavras, típica de Guimarães Rosa, mas o trecho se dedica a explicar a palavra."),
        "Peça que cada aluno invente uma palavra e escreva um pequeno verbete definindo-a, imitando o estilo do trecho.",
        "Os dicionários incorporam palavras novas todo ano; o Vocabulário Ortográfico da Língua Portuguesa, da Academia Brasileira de Letras, é atualizado periodicamente.",
        recsp("128"),
        fontes("128")),
    "129": mc(
        "Transcrição da narrativa oral de Pedro Braga, antigo morador do povoado Vau, em Diamantina (MG): \"Eu vô transmiti po sinhô logo uma passage muito importante, qu'eu iscutei um velho de nome Ricardo Caetano Alves [...]. O pai dele, ele contava que o pai dele assistiu uma cena muito importante\". Ele fala do **Pai Jacarandá** e do **Pai Urubu**, chefes dos escravizados de fazendas da região, e explica a origem dos apelidos.\n\nA pergunta: com base no registro da fala do narrador, o que faz seu relato?",
        "O narrador conta o que **ouviu** de um velho, que ouviu do **pai**, que **viu** a cena: a história passa de geração em geração. Ao contar essa memória de pessoas escravizadas da região, ele **perpetua a memória e os saberes dos antepassados**. Resposta **A**.",
        {"B": "O relato não se opõe à identidade nacional; faz parte da memória de uma comunidade brasileira.",
         "C": "O narrador fala de dentro da comunidade, com proximidade, e não de forma distante.",
         "D": "O relato não reproduz o ponto de vista dos fazendeiros; conta a memória da comunidade.",
         "E": "O relato transmite muita informação sobre o passado da região."},
        "De quem o narrador ouviu a história? E essa pessoa ouviu de quem?",
        recs("129"),
        [cl(LP, ALP, CTX, "Registro oral e variação linguística na transcrição"),
         cl(LP, TXT, "modos de organização da composição textual", "Narrativa oral e memória coletiva")],
        prof("129",
             "reconhecer a narrativa oral como forma de preservar a memória de uma comunidade.",
             "o próprio narrador mostra a cadeia de transmissão (o velho, o pai dele).",
             "E atrai quem desvaloriza o registro popular por causa das marcas da fala."),
        "Peça que cada aluno grave uma história contada por um parente mais velho e a transcreva, mantendo as marcas da fala.",
        "Projetos de memória oral registram histórias de comunidades quilombolas e tradicionais em vários estados brasileiros.",
        recsp("129"),
        fontes("129")),
    "130": mc(
        "Anúncio: \"**Fique tranquila, seu filho está na TV Cultura**\". A imagem mostra crianças e bonecos de personagens infantis sentados num sofá diante da TV. O texto diz que a emissora tem mais de 10 horas diárias de programação infantil, com atrações \"divertidas\", que \"abordam conceitos pedagógicos e transmitem valores\", e que **não veicula propaganda** nos horários infantis. Termina: \"Quando seu filho está conosco, fique tranquila.\"\n\nA pergunta: que estratégia argumentativa o locutor usa para convencer as mães?",
        "O anúncio **apresenta características** da programação infantil (horas dedicadas às crianças, conteúdo pedagógico e divertido, ausência de propaganda) para **convencer** as mães de que o canal é bom para os filhos. Essa é uma estratégia de **persuasão**. Resposta **B**.",
        {"A": "O anúncio não detalha programas específicos, e listar características não é manipulação.",
         "C": "O tom é de tranquilizar (\"fique tranquila\"), não de intimidar.",
         "D": "O anúncio tranquiliza, mas com argumentos concretos, sem apelar à emoção.",
         "E": "O anúncio não cita outras emissoras."},
        "Que informações sobre a programação o anúncio apresenta? Para que elas servem?",
        recs("130"),
        [cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Persuasão em anúncio institucional"),
         cl(LP, FUN, "Linguagem verbal e não verbal", "Imagem e texto num anúncio de TV")],
        prof("130",
             "identificar a persuasão por argumentos sobre a programação infantil.",
             "o texto do anúncio lista características da programação.",
             "D atrai por causa do \"fique tranquila\", mas o anúncio sustenta a tranquilidade com informações."),
        "Peça que a turma reescreva o anúncio para outro público (os pais, os avós) mantendo a estratégia de persuasão.",
        "A publicidade dirigida a crianças é limitada no Brasil por resolução do Conanda, de 2014.",
        recsp("130"),
        fontes("130")),
    "131": mc(
        "Anedota: Rui Barbosa, assustado com os erros nas placas das lojas, criou um prêmio para o comerciante que escrevesse corretamente o nome do estabelecimento. Achou a placa vencedora: \"Alfaiataria **Águia** de Ouro\". Na entrega do prêmio, o alfaiate o interrompe: \"— Sr. Rui, não é 'águia de ouro'; é '**aguia** de ouro'!\"\n\nA pergunta: no relato, o que objetiva o emprego das marcas de variação?",
        "O alfaiate ganha o prêmio pela grafia correta (\"Águia\"), mas pronuncia a palavra de outro jeito (\"aguia\") e ainda corrige Rui Barbosa. A graça está nesse **jogo entre as duas formas da palavra**: o premiado pela escrita correta \"erra\" ao falar. O objetivo é **produzir humor**. Resposta **C**.",
        {"A": "O texto não valoriza a linguagem coloquial; usa a diferença para fazer graça.",
         "B": "O texto não demonstra incômodo; é uma anedota bem-humorada.",
         "D": "Não há referência à origem do alfaiate (cidade ou campo).",
         "E": "O prêmio de Rui Barbosa é parte da história, não o objetivo das marcas de variação."},
        "Por que é engraçado o alfaiate corrigir Rui Barbosa?",
        recs("131"),
        [cl(LP, ALP, CTX, "Variação linguística e humor"),
         cl(LP, GRA, "Ortografia e acentuação", "Acentuação de \"águia\" e pronúncia popular")],
        prof("131",
             "reconhecer o uso da variação linguística para produzir humor na anedota.",
             "o gênero anedota já indica a intenção de humor.",
             "E atrai porque o prêmio de Rui Barbosa incentiva a escrita correta, mas a pergunta é sobre o efeito da variação."),
        "Peça que a turma liste palavras cuja pronúncia popular difere da escrita (\"adevogado\", \"mortadela\"/\"mortandela\") e discuta quando isso gera humor ou preconceito.",
        "O debate sobre preconceito linguístico aparece em provas e livros didáticos, que tratam as variedades populares como legítimas.",
        recsp("131"),
        fontes("131")),
    "132": mc(
        "Texto \"Reciclar é só parte da solução\": cada brasileiro produz 385 kg de lixo por ano. \"O certo seria tentar diminuir ao máximo essa quantidade de lixo. **Ou seja**, em vez de ter objetos recicláveis, o ideal seria produzir sempre objetos reutilizáveis, o que diminui os resíduos. **Mas**, enquanto isso não acontece, temos que nos contentar com a reciclagem. [...] reciclar o lixo **também** polui [...]. **Afinal**, [o vidro] é feito basicamente de areia, soda e calcário [...]. **Então**, nenhuma empresa tem interesse em reciclá-lo.\"\n\nA pergunta: o que a análise dos conectivos mostra?",
        "\"**Ou seja**\" introduz uma **explicação** da frase anterior: \"diminuir a quantidade de lixo\" é explicado como produzir objetos reutilizáveis em vez de recicláveis. Resposta **A**.",
        {"B": "\"Mas\" marca oposição (enquanto o ideal não vem, aceitamos a reciclagem), não justifica novos tipos de reciclagem.",
         "C": "\"Também\" introduz um argumento **contra** a reciclagem (ela também polui).",
         "D": "\"Afinal\" introduz a explicação do custo do vidro, não uma finalidade.",
         "E": "\"Então\" conclui que as empresas não querem reciclar vidro, porque as matérias-primas são **abundantes**, não escassas."},
        "Para cada conectivo, leia o que vem antes e o que vem depois. Que relação ele faz?",
        recs("132"),
        [cl(LP, ALP, COES, "Conectivos: ou seja, mas, também, afinal, então"),
         cl(LP, ARG, "organização e progressão textual", "Conectivos na argumentação sobre reciclagem")],
        prof("132",
             "identificar o valor de cada conectivo na progressão do texto argumentativo.",
             "\"ou seja\" é um conectivo explicativo bem conhecido.",
             "é preciso conferir os cinco conectivos, e C e E invertem o sentido do texto."),
        "Peça que a turma substitua cada conectivo do texto por outro de mesmo valor e verifique se o sentido se mantém.",
        "A Política Nacional de Resíduos Sólidos (Lei 12.305/2010) põe a redução e a reutilização antes da reciclagem na ordem de prioridade.",
        recsp("132"),
        fontes("132")),
    "133": mc(
        "Crônica \"Senhora\", de M. Cabrita: a filha elogia o cabelo novo da mãe (\"Parece que você é, tipo, mais jovem!\") e completa: \"Mas aí você vira de frente e aí a gente vê que, tipo, não é, né?\". A autora comenta: um dia a vendedora pergunta \"A senhora quer pagar como?\". \"**Senhora? Como assim? Eu sempre fui a Marcinha! Agora eu sou a dona Márcia!**\" O porteiro, o taxista, o garçom \"resolveu ter um respeito comigo que eu não pedi!\".\n\nA pergunta: o que indica o recurso a diferentes registros?",
        "A autora passa de \"**Marcinha**\" (diminutivo, informal, de quem é jovem) para \"**senhora**\" e \"**dona Márcia**\" (formas de respeito usadas com pessoas mais velhas). A mudança no jeito como os outros a chamam mostra uma **mudança na sua representação social**: agora ela é vista como mais velha. Resposta **A**.",
        {"B": "O texto não trata da profissão da mãe.",
         "C": "A autora não defende a linguagem tradicional; ela estranha o tratamento formal.",
         "D": "A filha faz um falso elogio, e a autora não elogia as situações vividas.",
         "E": "A autora mostra estranhamento e humor diante do envelhecimento, não prazer."},
        "Como a autora era chamada antes? E agora? O que essa mudança mostra sobre como os outros a veem?",
        recs("133"),
        [cl(LP, ALP, CTX, "Formas de tratamento e registro: \"Marcinha\", \"senhora\", \"dona Márcia\""),
         cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Tratamento e representação social")],
        prof("133",
             "relacionar a mudança nas formas de tratamento à mudança na representação social da locutora.",
             "o texto contrapõe de forma explícita \"Marcinha\" e \"dona Márcia\".",
             "E atrai quem lê o tom bem-humorado como aceitação prazerosa."),
        "Peça que a turma liste as formas de tratamento que usa com diferentes pessoas (colegas, professores, avós) e o que cada uma indica.",
        "O uso de \"senhor\" e \"senhora\" varia muito entre as regiões do Brasil e entre as gerações.",
        recsp("133"),
        fontes("133")),
    "134": mc(
        "Texto \"História de assombração\" (de *Narrativas tradicionais tapuias*): \"Ah! Eu alembro uma história que aconteceu com meu tii. Era dia de Sexta-Feira da Paixão, diz que eles falava pra meu tii não num vai pescá não. Ele foi assim mesmo [...] e nada de pexe. Aí saiu um mundo véi de cobra em cima dele [...] nunca mais eu vou pescar no dia de Sexta-Feira da Paixão...\"\n\nA pergunta: quanto ao gênero e à finalidade social, de que tipo de texto se trata?",
        "As marcas da fala (\"alembro\", \"tii\", \"pescá\", \"mundo véi\") mostram que é um **relato oral** transcrito. A história, contada de geração em geração numa comunidade, guarda uma crença (não pescar na Sexta-Feira da Paixão). A finalidade é **preservar a herança cultural da comunidade**. Resposta **C**.",
        {"A": "Não é criação literária de um autor; é a transcrição de uma narrativa tradicional.",
         "B": "O texto não é acadêmico; é a fala de um morador transcrita num livro.",
         "D": "A história não é segredo particular; é um relato que circula na comunidade.",
         "E": "Não é piada; é uma história de assombração com um ensinamento, e o vocabulário não é exclusivo de um grupo."},
        "O texto foi escrito ou falado? Que ensinamento a história transmite?",
        recs("134"),
        [cl(LP, TXT, "modos de organização da composição textual", "Relato oral tradicional: causo de assombração"),
         cl(LP, ALP, CTX, "Marcas de oralidade na transcrição")],
        prof("134",
             "identificar o gênero relato oral e sua função de preservar a cultura de uma comunidade.",
             "as marcas da fala são evidentes.",
             "E atrai quem associa variação linguística a humor, e D quem lê \"aconteceu com meu tii\" como conversa particular."),
        "Peça que a turma recolha na família uma história de assombração ou uma crença popular e a conte para a classe.",
        "Narrativas tradicionais orais são reconhecidas como patrimônio imaterial e registradas por projetos de universidades e do Iphan.",
        recsp("134"),
        fontes("134")),
    "135": mc(
        "Texto \"E-mail no ambiente de trabalho\": um consultor e palestrante alerta para a objetividade, a organização, a coerência e a ortografia nas mensagens. Seguem cinco dicas: \"1. **Responda** às mensagens imediatamente [...]. 2. **Programe** sua assinatura automática [...]. 3. [...] **exclua** as mensagens sem importância e **arquive** as demais [...]. 4. **Utilize** o recurso de 'confirmação de leitura' somente quando necessário. 5. **Evite** mensagens do tipo 'corrente'.\"\n\nA pergunta: o caráter instrucional do texto vem principalmente do quê?",
        "Todas as dicas começam com um verbo no **modo imperativo** (\"responda\", \"programe\", \"exclua\", \"utilize\", \"evite\"), que é o modo usado para dar **ordens, conselhos e instruções**. É isso que dá ao texto o caráter instrucional. Resposta **A**.",
        {"B": "As qualificações do consultor dão autoridade ao texto, mas não o tornam instrucional.",
         "C": "Termos do mundo virtual mostram o tema, não o caráter de instrução.",
         "D": "O texto não apresenta argumentos; dá orientações práticas.",
         "E": "A palavra \"dica\" anuncia as instruções, mas quem as realiza são os verbos no imperativo."},
        "Como começa cada uma das cinco dicas? Em que modo estão esses verbos?",
        recs("135"),
        [cl(LP, ALP, CTX, "Modo imperativo em texto instrucional"),
         cl(LP, DIG, "a caracterização dos interlocutores na comunicação tecnológica", "Etiqueta no e-mail profissional")],
        prof("135",
             "relacionar o caráter instrucional do texto ao uso do modo imperativo.",
             "todas as dicas começam com verbo no imperativo.",
             "E atrai porque a palavra \"dica\" aparece no texto, mas não é ela que dá o caráter instrucional."),
        "Peça que a turma escreva cinco dicas, no imperativo, para usar o celular durante as aulas ou para trabalhos em grupo on-line.",
        "Aplicativos de mensagem passaram a dividir espaço com o e-mail na comunicação de trabalho, e muitas empresas adotam regras de uso para eles.",
        recsp("135"),
        fontes("135")),
}

salvar(PROVA, F)

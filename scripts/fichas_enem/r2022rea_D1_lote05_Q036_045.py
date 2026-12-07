#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 36 a 45."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D1_CD1"
POR, EF = "Língua Portuguesa", "Educação Física"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
PRA = "Estudo das práticas corporais"
AS = "https://plataformaassaad.com.br/"
GAB = "https://www.educamaisbrasil.com.br/educacao/enem/estao-disponiveis-os-gabaritos-do-enem-ppl-e-da-reaplicacao-2022"

# URLs que apareceram nas buscas desta sessão (Plataforma Assaad, caderno azul do PPL 2022, dia 1)
for n in range(36, 46):
    novo(f"as{n}", f"Questão {n} do caderno azul do ENEM 2022 PPL (dia 1), resolução comentada (Plataforma Assaad)",
         AS + f"questao-{n}-caderno-azul-do-enem-2022-ppl-dia-1/", "comentario")


def fx(n):
    return (AS + f"questao-{n}-caderno-azul-do-enem-2022-ppl-dia-1/", GAB)


F = {
    "36": mc(
        "Trechos do discurso de **Ulysses Guimarães** na promulgação da Constituição de 1988. Ele retoma o que disse na posse (\"A Nação quer mudar. A Nação deve mudar. A Nação vai mudar\"), diz que a Constituição mudou na elaboração, na definição dos Poderes, na federação; que os constituintes fizeram o serviço \"com amor, aplicação e sem medo\"; que a Constituição não é perfeita, mas \"descumprir, jamais\"; e termina com \"Muda, Brasil!\".\n\nA pergunta: em quais trechos aparecem, **nesta ordem**, a função que revela a subjetividade do orador (emotiva) e a que informa sobre a Carta Magna (referencial)?",
        "**\"Nós o fizemos com amor, aplicação e sem medo\"** mostra os sentimentos de quem fez a Constituição (função **emotiva**, centrada no emissor). **\"A Constituição mudou na sua elaboração, mudou na definição dos Poderes\"** dá informação sobre o conteúdo da Carta (função **referencial**). Resposta **B**.",
        {"A": "O primeiro trecho é informativo (sobre o discurso de posse), não subjetivo; a ordem não bate.",
         "C": "Os dois trechos são carregados de valor e compromisso; nenhum é propriamente informativo sobre o conteúdo da Constituição.",
         "D": "O primeiro trecho é informativo (o referendo), e o segundo é metalinguístico/organizador do discurso (\"Termino com as palavras com que comecei\"); a ordem está invertida e o segundo não informa sobre a Carta.",
         "E": "O primeiro é uma avaliação; o segundo é um **apelo** (função apelativa: \"Que a promulgação seja o nosso grito\"), não uma informação."},
        "Função **emotiva** = marcas do \"eu/nós\" e sentimentos (amor, medo). Função **referencial** = informação objetiva sobre o assunto. Confira também a **ordem** pedida.",
        [rec("as36", "correta", "Plataforma Assaad")],
        [cl(POR, FUN, "Funções da linguagem", "Discurso de Ulysses Guimarães: funções emotiva e referencial"),
         cl("História", "História: períodos e historiografia (complemento)", "Redemocratização e Nova República", "Promulgação da Constituição de 1988")],
        "**Objetivo:** reconhecer funções da linguagem em trechos de um discurso político.\n\n**O que facilita:** \"com amor [...] e sem medo\" é claramente emotivo.\n\n**O que dificulta:** o discurso mistura funções em quase todas as frases (emotiva, referencial, apelativa, metalinguística), e a ordem dos trechos importa; D e E têm um trecho certo e outro errado.\n\n**Dados do INEP:** habilidade H19 (analisar a função da linguagem predominante nos textos em situações específicas de interlocução); difícil (cerca de 634 pontos).",
        "Assista com a turma a um trecho do discurso (disponível em vídeo) e peça que os alunos marquem, em cores diferentes, frases emotivas, informativas e de apelo. Em parceria com História, contextualize o fim da ditadura e a Constituinte.",
        "A Constituição de 1988 completou mais de 35 anos e já recebeu mais de cem emendas; o 8 de janeiro de 2023 reacendeu o debate sobre a defesa das instituições democráticas.",
        recp("as36"), fx(36)),
    "37": mc(
        "Crônica \"Errata de pé de página\", de Lya Luft. A vida deveria ter um rodapé para **erratas**, como em tese de doutorado: para as vezes em que fomos ingênuos na infância (acreditar que ganharíamos a bicicleta se fôssemos bonzinhos, que pais eram perfeitos) e para as bobagens adultas (perder oportunidades, escolher mal o parceiro, não se preparar na profissão). \"Que bom seria se essas trapalhadas pudessem ser anuladas com uma boa errata! Em geral, não podem.\"\n\nA pergunta: para que a autora usa a errata como metáfora?",
        "Uma errata é a página que **corrige erros já publicados**. A autora transfere a ideia para a vida: seria bom poder **rever e corrigir atitudes do passado**, da infância e da vida adulta. Resposta **E**.",
        {"A": "A crônica não fala da brevidade (efemeridade) da vida; fala de erros cometidos.",
         "B": "A errata corrige **depois**; não evita decisões antes que aconteçam.",
         "C": "O fim fala de um preço a pagar no futuro, mas a errata não serve para antecipar consequências; serve para corrigir o que já foi feito.",
         "D": "O texto não trata de amadurecimento intelectual; trata de escolhas pessoais e afetivas."},
        "Antes de interpretar uma **metáfora**, lembre o sentido literal da palavra (errata = lista de correções de erros já impressos) e transfira para o contexto.",
        [rec("as37", "correta", "Plataforma Assaad")],
        [cl(POR, ARG, "relação entre usos e propósitos comunicativos", "Crônica de Lya Luft: a errata como metáfora"),
         cl(POR, "Gramática da língua portuguesa (complemento)", "Semântica e sentido das palavras", "Sentido literal e metafórico de errata")],
        "**Objetivo:** interpretar o uso metafórico de um termo num texto.\n\n**O que facilita:** a autora explica a ideia com muitos exemplos.\n\n**O que dificulta:** B e C confundem corrigir (depois) com prevenir (antes); quem não sabe o que é uma errata fica sem base. Foi uma questão muito difícil.\n\n**Dados do INEP:** habilidade H2 (recorrer aos conhecimentos sobre as linguagens dos sistemas de comunicação e informação para resolver problemas sociais); dificílima (cerca de 674 pontos).",
        "Mostre uma errata de verdade (de livro ou de edital). Depois, peça que cada aluno escreva uma \"errata\" de uma frase sobre algo de que se arrepende, no formato \"Onde se lê... leia-se...\".",
        "Editais de concursos e vestibulares publicam erratas com frequência, o que ajuda a mostrar o sentido original da palavra usada pela autora.",
        recp("as37"), fx(37)),
    "38": mc(
        "Infográfico **\"Conheça a diversidade indígena brasileira\"** (#ResistênciaIndígena): total de 896,9 mil indígenas; 63,8% na zona rural e 36,2% na urbana; maior etnia, os Ticuna (6,8%); 274 línguas; 37,4% dos indígenas com 5 anos ou mais falavam uma língua indígena e 76,9% falavam português; região com mais indígenas, Norte (342,8 mil); com menos, Sul (78,8 mil); curiosidade sobre pessoas que se declararam de outra raça, mas se consideravam indígenas.\n\nA pergunta: que função o infográfico cumpre?",
        "O infográfico é feito de **números**: total, distribuição rural/urbana, etnia, línguas, regiões. Ele **apresenta dados sobre a configuração atual da realidade indígena** no país. Resposta **B**.",
        {"A": "Não há questionamento sobre enfraquecimento da identidade; a curiosidade final mostra até pessoas que se reconhecem indígenas.",
         "C": "A hashtag sugere uma posição, mas o infográfico não defende políticas; ele mostra dados.",
         "D": "Só uma etnia (Ticuna) é citada; não é uma divulgação das etnias mais representativas.",
         "E": "A diferença entre Norte e Sul é mostrada, mas não criticada."},
        "Infográfico com muitos números e pouco comentário costuma ter função **informativa**. Cuidado com distratores que dão ao texto uma intenção (criticar, defender) que ele não mostra.",
        [rec("as38", "correta", "Plataforma Assaad")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Infográfico sobre a população indígena no Brasil"),
         cl(POR, ARG, "função sociocomunicativa do gênero", "Função informativa de infográfico")],
        "**Objetivo:** reconhecer a função de um infográfico pela seleção e organização das informações.\n\n**O que facilita:** a predominância de dados numéricos.\n\n**O que dificulta:** a hashtag #ResistênciaIndígena pode levar a C.\n\n**Dados do INEP:** habilidade H3 (relacionar informações geradas nos sistemas de comunicação e informação, considerando a função social desses sistemas); fácil (cerca de 513 pontos).",
        "Compare os números do infográfico (Censo 2010) com os do Censo 2022 do IBGE. Peça que os alunos montem um infográfico atualizado e discutam o que mudou.",
        "O Censo 2022 do IBGE contou cerca de 1,7 milhão de indígenas no Brasil, quase o dobro de 2010, em parte por mudanças na forma de perguntar e na autodeclaração.",
        recp("as38"), fx(38)),
    "39": mc(
        "Peça de campanha da CNBB: um mapa do Brasil com uma árvore e pessoas de vários perfis (agricultor, família, criança lendo, idosos, médico) e a frase bíblica **\"Serás libertado pelo direito e pela justiça\"** (Isaías 1,27), lema da Campanha da Fraternidade de 2019, cujo tema foi fraternidade e políticas públicas.\n\nA pergunta: qual o objetivo das informações da campanha?",
        "A imagem junta pessoas que dependem de políticas públicas (saúde, educação, agricultura, idosos) e a frase fala de **direito e justiça**. A campanha quer **estimular a participação da sociedade civil nas políticas públicas** para fortalecer a cidadania e o bem comum. Resposta **E**.",
        {"A": "A campanha não avalia políticas existentes; convoca a sociedade a participar.",
         "B": "Os conselhos previstos na Constituição podem ser um caminho de participação, mas a peça não os apresenta.",
         "C": "A peça não descreve o ciclo nem as etapas de uma política pública.",
         "D": "Não há distinção entre políticas de governo e de Estado."},
        "Em campanha institucional, pergunte: **o que ela quer que eu faça?** Aqui, participar e cobrar direitos.",
        [rec("as39", "correta", "Plataforma Assaad")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Campanha da Fraternidade sobre políticas públicas"),
         cl(POR, FUN, "Linguagem verbal e não verbal", "Imagem e lema bíblico a serviço da participação social")],
        "**Objetivo:** reconhecer a finalidade de uma campanha que combina linguagem verbal e não verbal.\n\n**O que facilita:** o lema fala de direito e justiça; a imagem mostra diferentes grupos sociais.\n\n**O que dificulta:** B, C e D descrevem conteúdos técnicos sobre políticas públicas que **poderiam** estar no texto-base da campanha, mas não estão na peça.\n\n**Observação sobre os dados:** o enunciado fala em \"informações contidas no texto\", mas no banco a questão traz apenas a imagem com o lema; a ficha foi feita a partir dela.\n\n**Dados do INEP:** habilidade H3 (relacionar informações geradas nos sistemas de comunicação e informação, considerando a função social desses sistemas); dificuldade mediana (cerca de 573 pontos).",
        "Peça que os alunos identifiquem cada personagem da imagem e a política pública ligada a ele (SUS, educação, previdência, agricultura familiar). Depois, pesquisem como funciona um conselho municipal (de saúde, de educação) na cidade.",
        "Conselhos municipais e audiências públicas sobre orçamento continuam sendo canais de participação, e a Campanha da Fraternidade escolhe todo ano um tema social para debate.",
        recp("as39"), fx(39)),
    "40": mc(
        "Texto de artigo científico: na pandemia de covid-19, houve polêmica sobre reabrir academias, com o argumento de que o exercício fortaleceria a imunidade. Os autores dizem que as práticas podem ser importantes para a saúde, mas muitas recomendações tinham caráter de \"ter que fazer\", \"obrigatório\"; e que o aconselhamento para exercícios em casa ignorava **a habilidade das pessoas, suas preferências e as condições das residências**. Recomendações \"descontextualizadas da realidade de muitas pessoas\" não favorecem um olhar ampliado sobre a saúde.\n\nA pergunta: o que a relação entre exercício e saúde deveria considerar?",
        "A crítica central é que as recomendações eram **descontextualizadas**: ignoravam a casa, as condições e a vida real das pessoas. O texto defende **adaptar as atividades físicas à realidade social dos sujeitos**. Resposta **C**.",
        {"A": "A reabertura das academias aparece como polêmica, não como defesa dos autores.",
         "B": "As preferências são **um** dos aspectos citados, ao lado de habilidades e condições da casa. A alternativa C engloba todos eles.",
         "D": "O texto critica justamente o caráter \"obrigatório\" das recomendações.",
         "E": "O fortalecimento da imunidade é o argumento de quem queria reabrir academias, não a posição dos autores."},
        "Quando uma alternativa é **parte** de outra (preferências ⊂ realidade social), prefira a mais completa, desde que ela corresponda à ideia central.",
        [rec("as40", "correta", "Plataforma Assaad")],
        [cl(EF, PRA, "exercício físico e saúde", "Exercício na pandemia e visão ampliada de saúde"),
         cl(EF, PRA, "práticas corporais e autonomia", "Recomendações descontextualizadas e realidade social")],
        "**Objetivo:** compreender a crítica a uma visão restrita da relação entre exercício e saúde.\n\n**O que facilita:** a expressão \"descontextualizadas da realidade de muitas pessoas\".\n\n**O que dificulta:** B é parcialmente verdadeira; E retoma um argumento citado no texto, mas que não é dos autores.\n\n**Dados do INEP:** habilidade H10 (reconhecer a necessidade de transformação de hábitos corporais em função das necessidades cinestésicas); dificuldade mediana (cerca de 578 pontos).",
        "Pergunte aos alunos o que dificultou (ou facilitou) fazer exercícios em casa na pandemia: espaço, barulho, tempo, internet. Monte com eles uma lista de práticas possíveis em diferentes realidades.",
        "Depois da pandemia, o Guia de Atividade Física para a População Brasileira, do Ministério da Saúde, passou a ser usado como referência por considerar diferentes contextos e possibilidades de prática.",
        recp("as40"), fx(40)),
    "41": mc(
        "Texto: a partir dos anos 1980, o vôlei passou a ser visto como ótimo meio de vender produtos esportivos; nos anos 1990, isso cresceu muito, e a Federação Internacional, presidida por Rubén Acosta, alterou regras **para melhorar o vôlei como espetáculo**, porque a alta performance das equipes tornava as competições **enfadonhas**.\n\nA pergunta: qual das principais mudanças de regras decorre desse processo?",
        "Com o sistema de **vantagem** (só pontuava quem sacava), as partidas podiam durar horas e não tinham duração previsível, o que atrapalhava a televisão. A FIVB adotou o **ponto direto** (cada disputa vale ponto, o *rally point*), deixando os jogos mais curtos e emocionantes para as transmissões. Resposta **B**.",
        {"A": "As mudanças da época foram no sentido oposto: passou-se a permitir o toque na bola com qualquer parte do corpo, inclusive os pés.",
         "C": "A zona de saque não foi restringida; ela foi ampliada para toda a largura do fundo da quadra.",
         "D": "A alternativa descreve um detalhe técnico de contagem de toques que não está ligado à transformação do vôlei em produto para a TV.",
         "E": "Não se relaciona à preocupação com o espetáculo e a duração das partidas descrita no texto."},
        "Ligue \"espetáculo\" + \"enfadonho\" + anos 1990 à **televisão**: a mudança mais importante foi tornar a partida mais curta e previsível (fim da vantagem).",
        [rec("as41", "correta", "Plataforma Assaad")],
        [cl(EF, PRA, "o esporte", "Mudanças nas regras do vôlei para a televisão: fim do sistema de vantagem"),
         cl(EF, PRA, "condicionamentos e esforços físicos", "Espetacularização e mercantilização do esporte")],
        "**Objetivo:** relacionar mudanças nas regras de um esporte ao processo de espetacularização.\n\n**O que facilita:** quem acompanha vôlei conhece o *rally point*.\n\n**O que dificulta:** exige conhecimento específico das regras e da história do vôlei; as alternativas trazem termos técnicos parecidos. Foi uma questão muito difícil.\n\n**Dados do INEP:** habilidade H11 (reconhecer a linguagem corporal como meio de interação social, considerando os limites de desempenho e as alternativas de adaptação para diferentes indivíduos); dificílima (cerca de 686 pontos).",
        "Organize um jogo de vôlei com a regra antiga da vantagem e outro com ponto direto, cronometrando os dois. Depois, discuta com a turma por que a TV prefere partidas com duração previsível. Cite também a criação do líbero.",
        "A transmissão por streaming e as redes sociais continuam influenciando os formatos de competições esportivas, com jogos mais curtos e torneios pensados para o público.",
        recp("as41"), fx(41)),
    "42": mc(
        "Texto da *Superinteressante* sobre contos de fadas: a fantasia (sapos que viram príncipes, animais que falam) facilita a identificação com os personagens e permite que coisas desagradáveis passem \"incólumes\", como bruxas que comem criancinhas e anões que roubam bebês. **\"Boa parte do fascínio dos contos tem origem justamente nesse mundo sombrio\"**. O texto termina com perguntas: é inofensiva a história da menina e da avó devoradas por um lobo? E da menina presa numa torre? E do bebê condenado à morte no batizado?\n\nA pergunta: a que argumento as perguntas finais se relacionam?",
        "As perguntas lembram cenas cruéis de *Chapeuzinho Vermelho*, *Rapunzel* e *A Bela Adormecida* para provar que os contos **não são só açúcar**: eles têm um lado **sombrio**, que fala de medos e maldades humanas. Resposta **A**.",
        {"B": "A fantasia é tratada na primeira parte; as perguntas finais tratam da crueldade das histórias.",
         "C": "A identificação com os personagens também é assunto da primeira parte, não das perguntas.",
         "D": "O texto não diz que os contos são inadequados para crianças; diz que o lado sombrio faz parte do fascínio deles.",
         "E": "O texto diz que as malvadezas **sobrevivem** às adaptações, não que os contos se adaptam aos valores de cada época."},
        "Perguntas no fim de um texto argumentativo costumam ser **retóricas**: já trazem a resposta embutida (\"Não, não é inofensiva\"). Veja qual tese elas reforçam.",
        [rec("as42", "correta", "Plataforma Assaad")],
        [cl(POR, ARG, "organização e progressão textual", "Perguntas retóricas sobre o lado sombrio dos contos de fadas"),
         cl(POR, "Estudo do texto literário", "relações entre literatura, outras artes e outros saberes", "Contos de fadas e a crueldade das versões tradicionais")],
        "**Objetivo:** relacionar perguntas retóricas ao argumento que elas sustentam.\n\n**O que facilita:** as perguntas descrevem cenas claramente cruéis.\n\n**O que dificulta:** B e C são ideias verdadeiras do texto, mas de outra parte; D atrai quem tira uma conclusão moral que o texto não tira.\n\n**Dados do INEP:** habilidade H23 (inferir em um texto quais são os objetivos de seu produtor e quem é seu público-alvo, pela análise dos procedimentos argumentativos utilizados); fácil (cerca de 544 pontos).",
        "Leia com a turma uma versão antiga de *Chapeuzinho Vermelho* (Perrault ou Grimm) e uma versão infantil atual. Discutam o que foi suavizado e por quê.",
        "Novas adaptações de contos de fadas no cinema, em versões com atores ou mais sombrias, mantêm o debate sobre o que é adequado contar às crianças.",
        recp("as42"), fx(42)),
    "43": mc(
        "Reportagem da *Época*: a produção em massa em grandes fábricas simbolizou a Segunda Revolução Industrial; agora, as **impressoras 3D**, do tamanho de um micro-ondas, constroem objetos reais a partir de um arquivo digital, usando plástico, gesso, borracha ou metais (sapatos, próteses, joias, brinquedos). Antes custavam centenas de milhares de reais e ficavam nas grandes indústrias; **hoje é possível levar uma para casa e fabricar objetos**. \"Uma nova revolução industrial está a caminho\".\n\nA pergunta: por que as impressoras 3D prenunciam uma nova Revolução Industrial?",
        "O contraste do texto é entre a **produção em massa** de grandes fábricas e a fabricação **em casa**, por qualquer pessoa, de objetos sob medida a partir de um arquivo. O que muda o modo de produzir é a **individualização da manufatura**. Resposta **E**.",
        {"A": "O tamanho menor é uma característica, mas não é o que muda a forma de produzir.",
         "B": "A queda de preço é o que torna possível levar a máquina para casa; é uma condição, não a transformação em si.",
         "C": "Trabalhar com arquivo digital é como ela funciona; muitas máquinas industriais também usam arquivos digitais.",
         "D": "Fazer objetos em 3D é a função da máquina, mas a novidade revolucionária é quem produz e como (individualmente)."},
        "Para \"revolução industrial\", pense em **mudança no modo de produzir**. Compare com o que o texto diz da revolução anterior (produção em massa).",
        [rec("as43", "correta", "Plataforma Assaad")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Impressoras 3D e a individualização da produção"),
         cl("Geografia", "Características e transformações das estruturas produtivas", "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Manufatura digital como nova revolução industrial")],
        "**Objetivo:** reconhecer o impacto de uma tecnologia nos processos de produção.\n\n**O que facilita:** o contraste explícito com a produção em massa.\n\n**O que dificulta:** todas as alternativas são características verdadeiras das impressoras 3D; é preciso identificar qual delas explica a **revolução**.\n\n**Dados do INEP:** habilidade H28 (reconhecer a função e o impacto social das diferentes tecnologias da comunicação e informação); difícil (cerca de 642 pontos).",
        "Monte com a turma um quadro comparando produção em massa (fordismo) e produção individualizada (impressão 3D): quem produz, onde, quantas peças iguais. Se a escola tiver acesso, mostre um vídeo de impressão 3D de uma prótese.",
        "Impressoras 3D já são usadas no SUS e em universidades para produzir próteses e modelos cirúrgicos personalizados, e no setor da construção para imprimir casas.",
        recp("as43"), fx(43)),
    "44": mc(
        "Texto sobre redes sociais: o sucesso delas vem da interação e dos sistemas de avaliação (curtidas); as promessas originais eram **prazer e aprendizado**. Os **algoritmos de recomendação** prometem reduzir o esforço para achar o que interessa, mas levam à **exposição repetida a conteúdos que agravam a ansiedade**. Ex.: quem está insatisfeito com o corpo busca esse tema, e o algoritmo recomenda cada vez mais conteúdos, convergindo para os **mais extremos, que prendem mais a atenção**, podendo levar à anorexia, bulimia e depressão.\n\nA pergunta: qual é a consequência negativa desse processo?",
        "O algoritmo escolhe o que **prende a atenção** (engajamento), mesmo que isso piore a ansiedade e a saúde do usuário. Ou seja, ele **foca no engajamento em detrimento das necessidades concretas** das pessoas. Resposta **E**.",
        {"A": "A recomendação individualizada é o **mecanismo** descrito, não a consequência negativa em si. Ela poderia ser usada para o bem; o problema é o critério (engajamento).",
         "B": "É o contrário: o texto mostra aumento de pessimismo e ansiedade.",
         "C": "O problema não é a quantidade de informação, e sim o tipo (conteúdos extremos) escolhido para prender atenção.",
         "D": "A busca por avaliações positivas aparece como uma das dinâmicas originais das redes, não como a consequência negativa da automação."},
        "Separe o **como funciona** (recomendação personalizada) do **efeito ruim** (prender atenção a qualquer custo). A pergunta pede o efeito.",
        [rec("as44", "correta", "Plataforma Assaad")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Algoritmos de recomendação, engajamento e saúde mental"),
         cl(POR, DIG, "a caracterização dos interlocutores na comunicação tecnológica", "Usuário exposto a conteúdos extremos sobre o corpo")],
        "**Objetivo:** avaliar o impacto dos algoritmos de recomendação na vida social e na saúde.\n\n**O que facilita:** o exemplo concreto da insatisfação com o corpo.\n\n**O que dificulta:** A descreve corretamente o funcionamento do sistema e atrai muitos candidatos; é preciso perceber que a pergunta pede a **consequência negativa**. Foi uma questão muito difícil.\n\n**Dados do INEP:** habilidade H30 (avaliar o impacto das tecnologias da comunicação e da informação na sua vida, nos processos de produção, no desenvolvimento do conhecimento e na vida social); dificílima (cerca de 692 pontos).",
        "Peça que os alunos observem, por uma semana, o que o aplicativo mais usado recomenda a eles e anotem como se sentem depois. Em sala, discutam como o algoritmo decide e o que cada um pode fazer (silenciar, limpar histórico, limitar tempo).",
        "O Brasil aprovou em 2025 regras de proteção de crianças e adolescentes em ambientes digitais (o chamado ECA Digital), e vários países discutem limitar o uso de redes sociais por menores.",
        recp("as44"), fx(44)),
    "45": mc(
        "Texto sobre **anorexia**: transtorno alimentar com grande perda de peso e distúrbio na percepção do corpo; fatores familiares, psicológicos, socioculturais e fisiológicos interagem; os anoréxicos têm medo doentio de engordar e usam dietas, laxantes, diuréticos, vômitos e **exercício ritualizado e excessivo**. \"**O objetivo é alcançar um corpo ideal condizente com os padrões de beleza**\".\n\nA pergunta: qual causa determinante, ligada ao exercício físico, contribui para a anorexia?",
        "O texto diz claramente o **objetivo** do exercício excessivo: alcançar um corpo ideal segundo os **padrões de beleza**. Essa é a causa ligada ao exercício: a **busca por um modelo de corpo e beleza estereotipado socialmente**. Resposta **A**.",
        {"B": "O conjunto de fatores explica a anorexia em geral, mas a pergunta pede a causa **vinculada ao exercício físico**.",
         "C": "Remédios e dietas são **outras** estratégias, não a causa ligada ao exercício.",
         "D": "O vômito também é outra estratégia, sem relação com o exercício.",
         "E": "O medo de engordar é um sintoma do transtorno; o texto liga o exercício ao padrão de beleza buscado."},
        "Leia o recorte da pergunta: \"vinculada ao **exercício físico**\". Volte ao trecho do texto que fala do exercício e veja o objetivo que ele aponta.",
        [rec("as45", "correta", "Plataforma Assaad")],
        [cl(EF, PRA, "mitos e verdades sobre os corpos masculino e feminino na sociedade atual", "Anorexia, exercício excessivo e padrões de beleza"),
         cl(EF, PRA, "exercício físico e saúde", "Exercício ritualizado como estratégia de controle de peso")],
        "**Objetivo:** relacionar práticas corporais excessivas a padrões de beleza.\n\n**O que facilita:** a frase final do texto diz o objetivo.\n\n**O que dificulta:** B é uma afirmação verdadeira do texto sobre a anorexia em geral; E também. É preciso respeitar o recorte \"vinculada ao exercício\".\n\n**Dados do INEP:** habilidade H9 (reconhecer as manifestações corporais de movimento como originárias de necessidades cotidianas de um grupo social); difícil (cerca de 643 pontos).",
        "Analise com a turma fotos de capas de revistas e de perfis de redes sociais e discuta como o \"corpo ideal\" é construído (filtros, edição). Em parceria com Biologia, explique os riscos da anorexia e onde buscar ajuda (CAPS, UBS).",
        "Filtros de beleza e conteúdos de \"corpo perfeito\" nas redes são associados por pesquisadores ao aumento de transtornos alimentares entre adolescentes.",
        recp("as45"), fx(45)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2021, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 6 a 15."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_reaplicacao_D1_CD1"
POR = "Língua Portuguesa"
TX = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
GRA = "Gramática da língua portuguesa (complemento)"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
K = "https://old.kuadro.com.br/gabarito/enem%20ppl/2021/portugues/"


def kq(chave, caminho, desc):
    novo(chave, f"ENEM PPL 2021: {desc}, resolução comentada (Kuadro)", K + caminho, "comentario")
    return K + caminho


u6 = kq("k6", "enem-ppl-2021-o-impacto-das-tecnologias-de-informa/72276", "O impacto das tecnologias de informação na geração do artigo científico")
u7 = kq("k7", "enem-ppl-2021-google-apple-facebook-amazon-microso/72277", "Google, Apple, Facebook, Amazon, Microsoft (Big Tech)")
u8 = kq("k8", "enem-ppl-2021-grias-das-redes-sociais-caem-na-boca/72281", "Gírias das redes sociais caem na boca do povo")
u9 = kq("k9", "enem-ppl-2021-as-ruas-de-calamento-irregular-feito/72283", "a grafia de Paraty")
u10 = kq("k10", "enem-ppl-2021-texto-i-a-gesto-da-ignorncia-novas-t/72285", "A gestão da ignorância e A falsa sensação de segurança")
u11 = kq("k11", "enem-ppl-2021-a-caolha-a-caolha-era-uma-mulher-mag/72286", "A caolha, de Júlia Lopes de Almeida")
u12 = kq("k12", "enem-ppl-2021-estresse-um-termo-que-se-vulgarizou-/72287", "Estresse é um termo que se vulgarizou")
u13 = kq("k13", "enem-ppl-2021-e-o-amor-no-s-o-que-o-senhor-sousa-c/72306", "Amar, verbo intransitivo, de Mário de Andrade")
u14 = kq("k14", "enem-ppl-2021-sou-leitor-da-revista-e-acompanhando/72307", "carta do leitor sobre a Lei Eusébio de Queirós")
u15 = kq("k15", "enem-ppl-2021-anatomia-qual-a-matria-do-poema-a-fr/72308", "poema Anatomia, de Antonio Caetano")
CAOLHA = "https://www.portalsaofrancisco.com.br/literatura-infantil/a-caolha-julia-lopes-de-almeida"
novo("caolha", "A caolha, conto de Júlia Lopes de Almeida (texto integral, Portal São Francisco)", CAOLHA, "artigo")
AMAR = "https://www.recantodasletras.com.br/analise-de-obras/3431034"
novo("amar", "Resumo: Amar, verbo intransitivo, de Mário de Andrade (Recanto das Letras)", AMAR, "artigo")

F = {
    "6": mc(
        "Trecho de artigo de Suzana Mueller sobre **o impacto das tecnologias de informação no artigo científico**. O interesse pela comunicação científica foi grande nos anos 1960-1970 e depois diminuiu. Agora há um fato novo: o computador e a internet permitem contatos rápidos entre pessoas de qualquer lugar e acesso a muitas informações. Publicar e distribuir trabalhos ficou tão fácil que **cada usuário pode virar editor e distribuidor**. Conclusão do texto: **\"o fluxo da informação científica está sendo alterado\"**.\n\nA pergunta: segundo o texto, o que o uso dessas tecnologias está fazendo no ambiente acadêmico?",
        "O texto descreve uma mudança profunda: novas formas de contato, de acesso à informação, de edição e de distribuição de trabalhos, a ponto de alterar o fluxo da informação científica. Isso corresponde a **mudanças significativas, com novas estratégias de construção do conhecimento**. Resposta **A**.",
        {"B": "O texto não fala em redução de custos para bibliotecas e universidades; diz só que o impacto sobre elas é \"enorme\".",
         "C": "A publicação fica mais rápida e fácil, mas o texto **não** qualifica o impacto sobre editoras e bibliotecas como negativo; aliás, cita editoras comerciais entre as iniciativas.",
         "D": "Os estudos \"hoje considerados clássicos\" são dos anos 1960-1970, anteriores à internet; o texto não fala em resultados consagrados das pesquisas feitas com computador.",
         "E": "O texto menciona a distribuição de trabalhos \"acabados ou não\", mas não diz que isso gera pesquisas sem comprovação nem avaliação."},
        "Desconfie de alternativas que acrescentam um **julgamento** (\"negativos\", \"sem comprovação\") que o texto não faz.",
        [rec("k6", "correta", "Kuadro")],
        [cl(POR, TX, LEIT, "Artigo acadêmico sobre a internet e a comunicação científica"),
         cl(POR, DIG, "a função social das novas tecnologias", "Mudanças no fluxo da informação científica com a internet")],
        "**Objetivo:** identificar a ideia central de texto acadêmico sobre tecnologia.\n\n**O que facilita:** a frase final (\"o fluxo da informação científica está sendo alterado\") resume o texto.\n\n**O que dificulta:** A é ampla (\"desenvolvimento da sociedade\"), e o aluno tende a preferir alternativas mais específicas, como C e E, que pegam palavras do texto (\"impacto\", \"acabados ou não\") e lhes dão um sentido negativo que o texto não tem.\n\n**Dados do INEP:** habilidade H30 (avaliar o impacto das tecnologias da comunicação e da informação na vida pessoal, profissional e social); difícil (cerca de 635 pontos).",
        "Peça aos alunos que classifiquem cada alternativa como \"está no texto\", \"está no texto mas com outro sentido\" ou \"não está no texto\". É um bom treino contra distratores que distorcem palavras do enunciado.",
        "Repositórios abertos, *preprints* e o uso de inteligência artificial na escrita de artigos científicos são hoje temas centrais no debate sobre a comunicação da ciência.",
        recp("k6"),
        (u6,)),
    "7": mc(
        "Texto do Instituto de Referência em Internet e Sociedade sobre as **Big Tech** (Google, Apple, Facebook, Amazon, Microsoft). Usamos seus sistemas, lojas e redes, muitas vezes **sem saber** que WhatsApp e Instagram pertencem ao Facebook ou que o Android e o YouTube são da Google/Alphabet. O texto aponta os **problemas da concentração de poder econômico, político e cultural**: filtros-bolha, bots, desinformação e violações de privacidade e de liberdade de expressão.\n\nA pergunta: o que o texto denuncia?",
        "O núcleo do texto é a **hegemonia** de poucas empresas e \"os problemas associados a essa concentração de poder\". Os exemplos (donos de WhatsApp, Instagram, YouTube) mostram que um pequeno grupo controla grande parte dos serviços digitais. É a denúncia do **abuso no domínio do mercado tecnológico por um pequeno grupo de empresas**. Resposta **C**.",
        {"A": "Violação de privacidade aparece como **uma** das consequências; o problema central é a concentração de poder.",
         "B": "O texto não denuncia a oferta de ferramentas a todos; denuncia quem controla essas ferramentas.",
         "D": "O texto não diz que as tecnologias são feitas para expor dados; fala de violações de privacidade como problema relatado na imprensa.",
         "E": "O texto diz o contrário: conhecemos \"os nomes e rostos de seus fundadores\"; o que ignoramos é a quem pertence cada serviço."},
        "Procure a palavra que o texto repete para nomear o problema: **concentração**, **hegemonia**, **poder**.",
        [rec("k7", "correta", "Kuadro")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Concentração de poder das Big Tech"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Texto crítico sobre a hegemonia das empresas de tecnologia")],
        "**Objetivo:** identificar a crítica central de um texto sobre tecnologia.\n\n**O que facilita:** o texto nomeia o problema (\"essa concentração de poder\").\n\n**O que dificulta:** A e D tratam de privacidade e dados, tema que o texto também cita; é preciso separar a tese das consequências.\n\n**Dados do INEP:** habilidade H30 (avaliar o impacto das tecnologias da comunicação e da informação); dificuldade mediana (cerca de 582 pontos).",
        "Proponha que cada aluno liste os aplicativos que usa e pesquise a empresa dona de cada um. O resultado costuma surpreender e ilustra bem a tese do texto.",
        "Processos antitruste contra Google e Meta nos Estados Unidos e na União Europeia e o debate brasileiro sobre a regulação das plataformas digitais mantêm o tema atual.",
        recp("k7"),
        (u7,)),
    "8": mc(
        "Reportagem do jornal *O Dia*: **\"Gírias das redes sociais caem na boca do povo\"**. Palavras como *lacrou*, *biscoiteiro*, *crush* saíram da internet e passaram às conversas do dia a dia. Segue um glossário: biscoiteiro (quem busca curtidas), fazer a egípcia (ignorar), lacrou (ganhou a discussão), stalkear (investigar a vida de alguém nas redes) etc.\n\nA pergunta: mesmo migrando para fora da rede, por que essas expressões não são consideradas uso padrão da língua?",
        "Gírias são **marcas de uma variedade** específica: aqui, a linguagem de um grupo (usuários de redes sociais, sobretudo jovens) num registro informal. Por mais que se espalhem, elas continuam identificando esse grupo e esse registro, e não pertencem à norma padrão. Resposta **B**.",
        {"A": "Definir sentimentos e acontecimentos não impede uma palavra de ser padrão; qualquer palavra faz isso.",
         "C": "Entrar nas conversas cotidianas é justamente o que **aproxima** as expressões do uso geral; não explica por que não são padrão.",
         "D": "O texto diz que o uso já **não se restringe** a quem vive nas redes.",
         "E": "O texto diz que juntamos essas expressões às palavras já conhecidas, mas isso não explica a exclusão da norma padrão."},
        "Gíria = **variedade linguística** de um grupo social. A norma padrão é outra variedade, ligada a situações formais.",
        [rec("k8", "correta", "Kuadro")],
        [cl(POR, ASP, REG, "Gírias da internet como marca de variedade linguística"),
         cl(POR, DIG, "os recursos linguísticos e os gêneros digitais", "Vocabulário das redes sociais que migra para a fala cotidiana")],
        "**Objetivo:** reconhecer a gíria como variedade linguística ligada a um grupo.\n\n**O que facilita:** o conceito de variação linguística é muito cobrado no ENEM.\n\n**O que dificulta:** as alternativas A, C, D e E repetem informações do texto, mas nenhuma explica por que as gírias não são padrão.\n\n**Dados do INEP:** habilidade H27 (reconhecer os usos da norma padrão da língua portuguesa nas diferentes situações de comunicação); dificuldade mediana (cerca de 616 pontos).",
        "Monte um glossário da turma com gírias atuais e discuta: em que situações usá-las é adequado? Num e-mail para um professor? Numa redação do ENEM?",
        "Dicionários incorporam todo ano novas palavras vindas da internet, e gírias como *cringe* e *biscoiteiro* já aparecem em reportagens e até em campanhas publicitárias.",
        recp("k8"),
        (u8,)),
    "9": mc(
        "Texto da revista *Retratos*, do IBGE, sobre a **polêmica da grafia de Paraty** (RJ). As regras ortográficas mandaram trocar o \"y\" por \"i\", e a cidade passou a aparecer nos mapas como \"Parati\". Revoltados, os **paratienses se mobilizaram** e uma lei municipal de 2007 devolveu o \"y\". Um dos argumentos foi a **origem indígena** do nome: o \"y\" representaria o \"i\" longo da pronúncia original (\"Paratii\", água que corre).\n\nA pergunta: por que a norma ortográfica foi desconsiderada?",
        "Quem trouxe o \"y\" de volta foram os moradores, \"revoltados com a alteração\", apoiados na história e na origem indígena do nome. Pesou a **força da tradição** (a grafia antiga e sua origem) e o **sentimento de pertença** dos paratienses à sua cidade. Resposta **C**.",
        {"A": "Não há disputa partidária: a lei veio de uma mobilização dos moradores.",
         "B": "O argumento não foi estético nem lúdico; foi histórico e ligado à pronúncia indígena.",
         "D": "A convenção ortográfica de alcance geral é justamente a regra que foi **deixada de lado**.",
         "E": "Sistematizar os usos da língua é o objetivo da norma ortográfica, que foi contrariada."},
        "Quando uma comunidade defende uma grafia \"fora da regra\", pense em **identidade**: história, tradição, pertencimento.",
        [rec("k9", "correta", "Kuadro")],
        [cl(POR, GRA, "Ortografia e acentuação", "Grafia de nomes geográficos: o caso Paraty"),
         cl(POR, ASP, REG, "Norma ortográfica versus tradição e identidade local")],
        "**Objetivo:** reconhecer fatores sociais e históricos que se sobrepõem à norma ortográfica.\n\n**O que facilita:** o texto fala explicitamente em revolta dos moradores e origem indígena.\n\n**O que dificulta:** D e E descrevem a própria norma, o que confunde quem lê a pergunta às pressas.\n\n**Dados do INEP:** habilidade H27 (reconhecer os usos da norma padrão da língua portuguesa nas diferentes situações de comunicação); fácil (cerca de 510 pontos).",
        "Peça que os alunos pesquisem outros nomes que conservam grafias antigas (Bahia, Itamaraty) e expliquem por quê. Discuta a diferença entre nomes próprios e palavras comuns diante das regras ortográficas.",
        "O debate sobre a grafia de topônimos indígenas e a valorização das línguas originárias segue ativo, inclusive com mudanças oficiais de nomes de lugares e de etnias.",
        recp("k9"),
        (u9,)),
    "10": mc(
        "Dois trechos de revistas. **Texto I** (\"A gestão da ignorância\"): as novas tecnologias mudaram as empresas; agora valem flexibilidade, colaboração, **segurança digital** e confiança. **Texto II** (\"A falsa sensação de segurança\"): cresce o número de usuários e, junto, a **falsa sensação** de que a conexão é segura; profissionais de TI enfrentam falhas, e antivírus e firewall já não bastam.\n\nA pergunta: qual é o ponto comum entre os textos?",
        "O Texto I cita a **segurança digital** como valor necessário no novo ambiente; o Texto II diz que a segurança é **falsa** e que as ferramentas comuns não bastam. Nos dois aparece a **preocupação com a vulnerabilidade do ambiente digital**. Resposta **E**.",
        {"A": "Vírus só aparecem indiretamente no Texto II (antivírus); o Texto I não fala disso.",
         "B": "O aumento do número de usuários está só no Texto II, e não se refere a redes sociais.",
         "C": "Nenhum dos textos fala de falta de conhecimento dos usuários; o título \"gestão da ignorância\" não é explicado no trecho.",
         "D": "O Texto II fala de **problemas** que persistem, não de avanços na gestão de TI."},
        "Em questões de \"ponto comum\", teste cada alternativa nos **dois** textos. Só serve o que está em ambos.",
        [rec("k10", "correta", "Kuadro")],
        [cl(POR, TX, LEIT, "Comparação entre dois textos sobre segurança digital"),
         cl(POR, DIG, "a função social das novas tecnologias", "Vulnerabilidade e segurança no ambiente digital")],
        "**Objetivo:** identificar o tema comum a dois textos curtos.\n\n**O que facilita:** a palavra \"segurança\" está nos dois.\n\n**O que dificulta:** alternativas que valem só para um dos textos (A, B).\n\n**Dados do INEP:** habilidade H22 (relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos); facílima (cerca de 460 pontos).",
        "Use uma tabela de duas colunas (Texto I / Texto II) e marque em qual texto cada alternativa aparece. A resposta é a única linha com as duas colunas marcadas.",
        "Vazamentos de dados, golpes por aplicativos de mensagem e ataques de *ransomware* a hospitais e órgãos públicos mostram que a segurança digital segue frágil.",
        recp("k10"),
        (u10,)),
    "11": mc(
        "Início do conto **\"A caolha\"**, de Júlia Lopes de Almeida. O narrador descreve a personagem em detalhe: mulher magra, alta, **macilenta**, mãos **ossudas, estragadas**, unhas **grossas, chatas e cinzentas**, cabelo de cor indecisa entre o **branco sujo** e o louro grisalho, pescoço **engelhado, como o dos urubus**, dentes **falhos e cariados**, e um olho extraído que deixa uma fístula com pus. Ela causava terror às crianças e repulsa aos adultos.\n\nA pergunta: que procedimento o narrador usa para caracterizar a aparência da personagem?",
        "O trecho é uma longa **descrição**, feita quase só de **adjetivos negativos** (macilenta, estragadas, cinzentas, sujo, engelhado, cariados, repulsiva) e comparações degradantes (urubus). É a **descrição marcada por adjetivações depreciativas**. Resposta **A**.",
        {"B": "O trecho usa basicamente o pretérito imperfeito descritivo (era, infundia, tornava); não há alternância de tempos e modos como recurso.",
         "C": "O medo das crianças é só uma das reações citadas; o ponto de vista é do narrador, que descreve tudo.",
         "D": "O narrador não relaciona as imperfeições físicas a defeitos morais; fala só da aparência.",
         "E": "A deformidade do olho é citada, mas ela é **um** dos traços; o procedimento que domina o trecho é a adjetivação negativa do corpo todo."},
        "Para achar o **procedimento composicional**, olhe a classe de palavras que domina o trecho. Aqui: adjetivos.",
        [rec("k11", "correta", "Kuadro"), rec("caolha", "enunciado", "Portal São Francisco")],
        [cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Descrição física e adjetivação no conto A caolha"),
         cl(POR, GRA, "Morfologia (classes de palavras)", "Adjetivos depreciativos na construção da personagem")],
        "**Objetivo:** reconhecer o procedimento de construção da personagem num texto literário.\n\n**O que facilita:** a quantidade de adjetivos negativos salta aos olhos.\n\n**O que dificulta:** E é parcialmente verdadeira (o olho é o \"defeito horrível\"), mas descreve um traço, não o procedimento.\n\n**Dados do INEP:** habilidade H16 (relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário); fácil (cerca de 534 pontos).",
        "Peça que os alunos circulem todos os adjetivos do trecho e depois reescrevam a descrição trocando cada um por um adjetivo neutro ou positivo. A mudança de efeito mostra o poder da adjetivação.",
        "A obra de Júlia Lopes de Almeida, que participou das conversas de criação da Academia Brasileira de Letras mas ficou de fora dela por ser mulher, vem sendo reeditada e estudada nos últimos anos.",
        recp("k11", "caolha"),
        (u11, CAOLHA)),
    "12": mc(
        "Texto de Drauzio Varella. Muita gente diz estar com **estresse**: o homem que enfrentou trabalho, trânsito e filas; a mulher que encarou a maratona de tarefas. Mas a palavra **não cabe** aí: eles estão **cansados**, e uma noite de sono resolve. Estresse, na verdade, é um **mecanismo fisiológico** de sobrevivência: diante de uma fera, nossos ancestrais liberavam adrenalina e outros mediadores para lutar ou fugir.\n\nA pergunta: ao usar a comparação, a que o autor conduz os leitores?",
        "O autor compara dois usos: o **popular** (estresse = cansaço do dia a dia) e o **científico** (estresse = reação fisiológica ao perigo, como a do homem diante da fera). A comparação serve para mostrar o que a palavra realmente significa. O objetivo é que os leitores **compreendam o significado do termo estresse**. Resposta **E**.",
        {"A": "O texto não fala de receios contra o estresse; corrige o uso da palavra.",
         "B": "O autor mostra que o estresse foi útil à sobrevivência; não aconselha evitá-lo.",
         "C": "Não há lista de sintomas; o texto diferencia estresse de cansaço.",
         "D": "O texto não apresenta tipos de estresse; apresenta um significado correto contra um uso vulgarizado."},
        "A primeira frase do texto (\"Estresse é um termo que se vulgarizou\") anuncia o assunto: **o sentido de uma palavra**.",
        [rec("k12", "correta", "Kuadro")],
        [cl(POR, ARG, "organização e progressão textual", "Comparação como estratégia de definição de um termo"),
         cl(POR, GRA, "Semântica e sentido das palavras", "Sentido popular e sentido científico de estresse")],
        "**Objetivo:** reconhecer a finalidade de um recurso argumentativo (comparação).\n\n**O que facilita:** o texto diz claramente \"A palavra estresse não cabe nesse contexto\" e \"A palavra estresse, na verdade, caracteriza...\".\n\n**O que dificulta:** quase nada; é questão facílima.\n\n**Dados do INEP:** habilidade H23 (inferir em um texto quais são os objetivos de seu produtor e quem é seu público-alvo); facílima (cerca de 469 pontos).",
        "Integre com Biologia: explique a resposta de \"luta ou fuga\" e a adrenalina. Depois, peça que os alunos achem outras palavras técnicas usadas de forma vulgar (\"depressão\" por tristeza, \"alergia\" por antipatia).",
        "O esgotamento profissional (*burnout*) passou a ser reconhecido pela OMS como fenômeno ligado ao trabalho, o que reacendeu o debate sobre o uso de termos médicos no dia a dia.",
        recp("k12"),
        (u12,)),
    "13": mc(
        "Trecho de **Amar, verbo intransitivo** (1927), de Mário de Andrade. Fräulein, a governanta alemã contratada pela família Sousa Costa, explica à dona da casa por que está ali: veio **ensinar o amor \"como deve ser\"** a Carlos: \"sincero, elevado, cheio de senso prático, sem loucuras\". Diz que isso é necessário porque a **filosofia invadiu o amor** e a sociedade se animaliza, pela influência de **Schopenhauer e Nietzsche**, \"embora sejam alemães\". Defende um lar sagrado e um futuro de paz.\n\nA pergunta: por qual viés o amor é concebido no discurso de Fräulein?",
        "Fräulein apresenta o amor como algo que se **ensina** e que sofre **influências culturais**: a sociedade estaria se animalizando pela influência (\"às vezes até indireta\") de filósofos alemães, e ela, alemã, viria trazer outro modelo, prático e \"sem loucuras\". O discurso **demarca as influências culturais sobre as práticas amorosas**. Resposta **D**.",
        {"A": "O amor que ela defende é \"cheio de **senso prático**, sem loucuras\": o contrário de uma idealização romântica dos sentimentos.",
         "B": "Ela não explica o amor por meio da filosofia; ao contrário, **critica** a filosofia que \"invadiu o terreno do amor\".",
         "C": "Ela não duvida de que o amor possa ser compreendido; tem certeza de que sabe ensiná-lo.",
         "E": "Ela fala em criar um lar sagrado, mas quem transmite o modelo é a governanta contratada, não a família."},
        "Leia com atenção os adjetivos que Fräulein usa para o amor: \"prático\", \"sem loucuras\". Eles afastam a ideia de idealização.",
        [rec("k13", "correta", "Kuadro"), rec("amar", "analise", "Recanto das Letras")],
        [cl(POR, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Modernismo: o amor como aprendizado em Amar, verbo intransitivo"),
         cl(POR, LIT, "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção", "Influências culturais estrangeiras na elite paulistana dos anos 1920")],
        "**Objetivo:** interpretar a concepção de amor expressa pela fala de uma personagem.\n\n**O que facilita:** pouco; foi a questão mais difícil do bloco.\n\n**O que dificulta:** palavras como \"sincero, elevado, puro\" e \"lar sagrado\" puxam o aluno para A (idealização), e a menção a Schopenhauer e Nietzsche puxa para B. É preciso perceber que o \"senso prático\" e a crítica à influência filosófica deslocam o tema para as **influências culturais**. O gabarito oficial é D.\n\n**Dados do INEP:** habilidade H17 (reconhecer a presença de valores sociais e humanos atualizáveis e permanentes no patrimônio literário nacional); dificílima (cerca de 732 pontos).",
        "Apresente o enredo do romance (a família rica contrata uma alemã para iniciar o filho no amor) e discuta a ironia de Mário de Andrade sobre a elite paulistana que importava modelos europeus, inclusive para os sentimentos.",
        "O romance completa cem anos em 2027; o tema de como a cultura e hoje as redes sociais moldam a maneira de amar e se relacionar continua em discussão.",
        recp("k13", "amar"),
        (u13, AMAR)),
    "14": mc(
        "Carta de leitor à revista *Cult*. O leitor, professor de História, comenta uma entrevista com a juíza Kenarik Boujikian: a revista afirmou que **mais de 500 mil africanos** entraram no Brasil após a Lei Eusébio de Queirós (1850). Ele acha o número **exagerado** e sugere que ele vale para depois da Lei Feijó (1831), a \"lei para inglês ver\". Supõe que o erro foi do entrevistador, não da juíza.\n\nA pergunta: por que o texto cumpre a função social da carta do leitor?",
        "A carta do leitor serve para o leitor **se posicionar** sobre algo publicado: elogiar, criticar, corrigir. Aqui, o professor **contesta uma informação** da entrevista e propõe outra leitura histórica. É um **posicionamento relacionado a uma informação contida em uma entrevista**. Resposta **A**.",
        {"B": "Os fatos históricos (leis de 1831 e 1850) servem para fundamentar a correção; o leitor não faz um relato dos acontecimentos que \"nortearam\" a entrevista.",
         "C": "O leitor não organiza dados da entrevista; questiona um único número.",
         "D": "Não há descrição da entrevista; há crítica a um trecho.",
         "E": "Não há resumo da entrevista; o foco é um ponto específico."},
        "Carta do leitor = **resposta a uma publicação anterior** com uma opinião (concordância, crítica, correção).",
        [rec("k14", "correta", "Kuadro")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Carta do leitor que contesta informação de entrevista"),
         cl(POR, ARG, "papéis sociais e comunicativos dos interlocutores", "Leitor-professor que corrige dado histórico publicado")],
        "**Objetivo:** reconhecer a função social do gênero carta do leitor.\n\n**O que facilita:** o leitor anuncia logo: \"há uma informação passível de contestação histórica\".\n\n**O que dificulta:** o conteúdo histórico pode levar o aluno a B.\n\n**Dados do INEP:** habilidade H3 (relacionar informações geradas nos sistemas de comunicação e informação, considerando a função social desses sistemas); fácil (cerca de 527 pontos).",
        "Proponha que os alunos escrevam uma carta do leitor a um jornal local concordando ou discordando de uma notícia recente. Integre com História, explicando a Lei Feijó e a Lei Eusébio de Queirós.",
        "Pesquisas sobre o tráfico ilegal de africanos depois de 1831 seguem revelando números e nomes de pessoas escravizadas ilegalmente, tema que também aparece em debates sobre reparação histórica.",
        recp("k14"),
        (u14,)),
    "15": mc(
        "Poema **\"Anatomia\"**, de Antonio Caetano. É feito de pares pergunta-resposta sobre o próprio poema: Qual a **matéria** do poema? A fúria do tempo... Qual a **semente** do poema? A fornalha da alma... Qual a **paisagem**? A selva da língua com suas feras e **fonemas**... Qual o **sentido**? O sol da **semântica**... Qual a **pátria** do poema? O caos da vida e a vida apenas.\n\nA pergunta: além da função poética, como se evidencia a função metalinguística?",
        "Função metalinguística é a linguagem falando **da própria linguagem**. O poema se chama \"Anatomia\" porque disseca a si mesmo: pergunta qual é sua matéria, semente, paisagem, destino, sentido; fala em fonemas, página, semântica. É o **poema falando de si mesmo como linguagem**. Resposta **D**.",
        {"A": "As perguntas são a forma do poema, mas perguntas retóricas podem tratar de qualquer tema; o que caracteriza a metalinguagem é o **assunto** (o próprio poema).",
         "B": "Perguntas não significam dúvidas que inquietam o eu lírico: cada uma já vem com resposta, e o que importa é que tratam do próprio poema.",
         "C": "As figuras de linguagem (metáforas como \"selva da língua\") dão o caráter poético, não o metalinguístico.",
         "E": "\"O caos da vida\" sugere inquietação existencial, mas a metalinguagem está em falar do poema e da língua."},
        "**Metalinguagem** = código explicando o código: poema sobre poema, dicionário definindo palavras, filme sobre cinema.",
        [rec("k15", "correta", "Kuadro")],
        [cl(POR, FUN, "Funções da linguagem", "Função metalinguística em poema sobre o fazer poético"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Poema que reflete sobre a própria construção")],
        "**Objetivo:** identificar a função metalinguística num poema.\n\n**O que facilita:** palavras como \"poema\", \"fonemas\", \"página\", \"semântica\".\n\n**O que dificulta:** A descreve corretamente a **forma** do poema, e o aluno pode confundir forma com função.\n\n**Dados do INEP:** habilidade H19 (analisar a função da linguagem predominante nos textos em situações específicas de interlocução); dificuldade mediana (cerca de 595 pontos).",
        "Leia também \"Catar feijão\" (João Cabral) ou \"O lutador\" (Drummond), poemas metalinguísticos clássicos, e peça que os alunos escrevam uma estrofe no molde de \"Anatomia\" sobre outro gênero (a canção, a redação, o meme).",
        "Discussões sobre textos gerados por inteligência artificial reacenderam a pergunta \"o que é um poema?\", tema metalinguístico por excelência.",
        recp("k15"),
        (u15,)),
}

salvar(PROVA, F)

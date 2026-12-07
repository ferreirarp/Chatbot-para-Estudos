#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 36 a 45.

URLs: Poliedro Resolve (lista de links lida no lote 1) e resultados do WebSearch desta sessão.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D1_CD1"
POR = "Língua Portuguesa"
ART = "Produção e recepção de textos artísticos"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
LIT = "Estudo do texto literário"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
CTX = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
EF = "Estudo das práticas corporais"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-1-03-11-2024-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2024"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/primeiro-dia/{s}/"
PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D1_CD1.pdf"
SLUG = {
    36: "leitura-comparativa-das-duas-esculturas-separadas-por-mais-de-2500-anos-indica",
    37: "defendendo-importancia-da-musica-para-o-bem-estar-e-o-equilibrio-emocional-das-pessoas",
    38: "esse-poema-por-meio-da-ideia-de-deslocamento-metaforiza-tentativa-de-pessoas",
    39: "o-falar-errado-que-o-texto-se-refere-constitui-um-preconceito-em-relacao-ao-uso-que-adoniran",
    40: "apropriacao-de-elementos-como-rivalidade-competitividade-torcida-e-gritos-de-guerra-pelo",
    41: "informacoes-dessa-reportagem-auxiliam-no-combate-ao-cancer-de-mama-masculino-por-apresentarem-um",
    42: "apesar-de-haver-marcas-formais-de-carta-e-receita-caracteristica-que-define-esse-texto-como-poema",
    43: "o-experimento-realizado-por-regina-valkenborgh-resultou-no-entendimento-de-que",
    44: "mudanca-no-programa-olimpico-mencionada-no-texto-mostra-que-o-esporte-esta-se",
    45: "ao-abordar-relacao-dos-memes-com-educacao-reportagem-sustenta-uma-critica",
}

for n in range(36, 46):
    novo(f"pol{n}", f"Resolução comentada da questão {n} (caderno azul) - Poliedro Resolve", POL.format(n=n), "comentario")
    novo(f"desc{n}", f"Questão {n} da prova azul do 1º dia do ENEM 2024 - Descomplica", DESC.format(s=SLUG[n]), "comentario")
novo("prova24_d1", "Caderno azul do 1º dia do ENEM 2024 (PDF oficial do INEP)", PDF, "dados")
novo("ass38", "Questão 38, caderno azul do ENEM 2024 - Plataforma Assaad", "https://plataformaassaad.com.br/questao-38-caderno-azul-do-enem-2024/", "comentario")
novo("cnn_memes", "Enem 2024 traz discussão sobre memes e fake news (CNN Brasil)", "https://www.cnnbrasil.com.br/educacao/enem-2024-traz-discussao-sobre-memes-e-fake-news/", "artigo")
novo("preconceito_ling", "Preconceito linguístico", "https://pt.wikipedia.org/wiki/Preconceito_lingu%C3%ADstico", "wikipedia")
novo("variacao", "Variação linguística", "https://pt.wikipedia.org/wiki/Varia%C3%A7%C3%A3o_lingu%C3%ADstica", "wikipedia")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Linguagens; dificuldade {nivel} (nota equivalente {nota}).{extra}"


def pol(n):
    return POL.format(n=n)


def desc(n):
    return DESC.format(s=SLUG[n])


F = {
    "36": mc(
        "Duas esculturas de cabeças femininas:\n- **Texto I:** cabeça em mármore de autor anônimo, de cerca de **2700-2500 a.C.** (Metropolitan Museum, Nova York): rosto oval e liso, só um nariz alongado em relevo, pescoço cilíndrico;\n- **Texto II:** *Cabeça de mulher*, de **Amedeo Modigliani**, cerca de **1910-1911**, em calcário (National Gallery, Washington): rosto muito alongado e estreito, nariz longo e reto, olhos e boca pequenos, pescoço comprido.\nA fonte é um artigo intitulado (em tradução) \"Estas esculturas de 5.000 anos parecem chocantemente semelhantes à arte moderna\".\n\nA pergunta: o que a leitura comparativa indica?",
        "Peças separadas por mais de 4.500 anos têm as **mesmas escolhas formais**: rosto alongado e simplificado, nariz em destaque, pescoço longo, quase nenhum detalhe. Isso mostra a **persistência de padrões estéticos em diferentes épocas e culturas**. Resposta **D**.",
        {"A": "A comparação mostra semelhança, mas os textos não dizem que Modigliani conheceu ou quis valorizar a peça antiga. Além disso, Modigliani é um artista **moderno** (início do século XX), não contemporâneo. Afirmar influência exigiria uma informação que a questão não dá.",
         "B": "Nada nos textos fala de tecnologia; as duas peças são esculpidas em pedra.",
         "C": "Os materiais são diferentes (mármore e calcário) e mesmo assim as formas são parecidas; a simplificação é uma escolha estética, não uma imposição do material.",
         "E": "A peça moderna é de um artista erudito conhecido, não \"arte tradicional popular\"; e a ausência de detalhe aparece nas duas épocas."},
        "Quando a questão pede uma \"leitura comparativa\", fique no que as imagens e legendas mostram. Afirmações sobre intenção do artista (\"valorizar\", \"inspirar-se\") só valem se o texto disser.",
        [rec("desc36", "correta", "Descomplica"), rec("pol36", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Artes", ART, "Artes Visuais", "Escultura antiga e Modigliani: formas alongadas e simplificadas"),
         cl("Artes", ART, "Conteúdos estruturantes das linguagens artísticas", "Permanência de padrões formais ao longo da história da arte")],
        "**Objetivo:** comparar obras de arte de épocas diferentes e reconhecer padrões estéticos (H13 no código do INEP).\n\n**O que facilita:** a semelhança entre as peças salta aos olhos.\n\n**O que dificulta:** A é muito atraente, porque parece uma explicação histórica para a semelhança. Uma das questões mais difíceis da prova segundo o INEP.\n\n**Armadilha principal:** marcar A, que supõe uma intenção do artista que o texto não informa.\n\n" + inep("H13", "dificílima", 722),
        "Mostre outras obras de Modigliani (pinturas com rostos alongados) e esculturas antigas de diferentes culturas. Peça que a turma liste semelhanças formais e discuta: semelhança prova influência?",
        "Museus costumam montar exposições que aproximam arte antiga e moderna, e o tema da influência de outras culturas sobre os modernistas europeus é discutido pela história da arte.",
        recp("desc36", "pol36"),
        (desc(36), pol(36), PDF)),
    "37": mc(
        "Crônica de Lorena Bittar (*Revista Bula*) sobre a importância da música. A autora pergunta que graça teria a vida sem música e mostra como as canções acompanham festas e tristezas. Ao longo do texto, encaixa **versos e títulos de canções conhecidas**: Raul Seixas (\"metamorfose ambulante\", \"velha opinião formada sobre tudo\"), \"é pau, é pedra, é o fim do caminho\" (*Águas de março*), \"nuvem de lágrimas\", \"lanterna dos afogados\", \"levanta, sacode a poeira, dá a volta por cima\".\n\nA pergunta: que recurso persuasivo a autora usa?",
        "A autora defende a música **usando a própria música**: frases inteiras do texto são versos de canções que o leitor reconhece. Esse diálogo com outros textos é a **intertextualidade**, ao resgatar versos de letras de canções. Resposta **C**.",
        {"A": "Coração despedaçado e alegria aparecem em sequência (tristeza que a música transforma), não como contradição.",
         "B": "\"Metamorfose ambulante\" é uma metáfora, mas ela está no texto **porque é um verso de Raul Seixas**: é parte da intertextualidade, não o recurso principal.",
         "D": "A autora cita ritmos (lambada, sertanejo, funk, samba), mas isso ocupa um trecho; o recurso que atravessa a crônica toda são as citações.",
         "E": "\"Sofrência\" é o nome de um estilo; \"tragédias\" e \"afogados\" fazem parte de versos e imagens, não de exageros usados para persuadir."},
        "Leia a crônica procurando frases que \"soam familiares\". Se várias são versos de músicas, o recurso é a intertextualidade.",
        [rec("desc37", "correta", "Descomplica"), rec("pol37", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl(POR, FUN, "Intertextualidade", "Versos de canções brasileiras numa crônica sobre música"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Intertextualidade como recurso persuasivo")],
        "**Objetivo:** reconhecer a intertextualidade como estratégia argumentativa (H18).\n\n**O que facilita:** as citações são de músicas muito conhecidas.\n\n**O que dificulta:** quem não reconhece os versos pode ficar entre B e D, que descrevem elementos reais do texto.\n\n" + inep("H18", "mediana", 569),
        "Peça que a turma identifique a canção de origem de cada verso citado e, depois, escreva uma crônica curta sobre outro tema usando pelo menos três versos de músicas.",
        "Na mesma prova, a questão 20 (crônica de Tati Bernardi) também gerou debate sobre intertextualidade com versos de Caetano Veloso, o que mostra como o recurso é cobrado.",
        recp("desc37", "pol37"),
        (desc(37), pol(37), PDF)),
    "38": mc(
        "Poema curto de Alice Ruiz: \"pessoas com suas malas / mochilas e valises / chegam e se vão / se encontram / se despedem / e se despem / de seus pertences / como se pudessem chegar / a algum lugar / onde elas mesmas / não estivessem\".\n\nA pergunta: que tentativa o deslocamento metaforiza?",
        "O fim do poema é a chave: as pessoas viajam \"como se pudessem chegar a algum lugar onde elas mesmas não estivessem\". Ou seja, viajam para **escapar de si mesmas**, o que é impossível. O poema metaforiza a tentativa de **fugirem da própria identidade**. Resposta **B**.",
        {"A": "Os encontros aparecem no meio do poema, mas não são o objetivo apontado no fim.",
         "C": "O desejo não é chegar a um lugar desconhecido, e sim a um lugar **sem a própria pessoa**.",
         "D": "O poema não fala de experiências diferentes ou surpreendentes.",
         "E": "Não se trata de sumir da sociedade, e sim de deixar de ser quem se é."},
        "Em poemas curtos, os **últimos versos** costumam virar o sentido do resto. Leia de novo o poema a partir do fim.",
        [rec("ass38", "analise", "Plataforma Assaad"), rec("desc38", "correta", "Descomplica"), rec("pol38", "B", "Poliedro Resolve")],
        [cl(POR, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Poema curto: viagem como metáfora da fuga de si"),
         cl(POR, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Jogo sonoro \"se despedem / se despem\"")],
        "**Objetivo:** interpretar uma metáfora num poema (H17).\n\n**O que facilita:** o poema é curto.\n\n**O que dificulta:** exige perceber o sentido figurado dos versos finais.\n\n" + inep("H17", "fácil", 543),
        "Mostre o jogo entre \"se despedem\" e \"se despem\" e peça que os alunos escrevam um poema curto sobre viagem em que o deslocamento tenha um sentido figurado.",
        "O poema foi publicado numa coletânea do clube de leitura TAG; Alice Ruiz é conhecida também por haicais e letras de música.",
        recp("ass38", "desc38"),
        ("https://plataformaassaad.com.br/questao-38-caderno-azul-do-enem-2024/", desc(38), PDF)),
    "39": mc(
        "Texto sobre **Adoniran Barbosa** (João Rubinato, 1910). Estudou até o terceiro ano, foi garçom, metalúrgico, radialista, comediante, ator, cantor e compositor de samba. Trocou o nome italiano para emplacar seus sambas. \"Falava errado\", com voz rouca, e virou ícone paulista. Ele mesmo explicou: ninguém queria suas letras com \"**nóis vai**\", \"nóis fumo\", \"nóis fizemo\", mas \"é preciso saber falar errado. Falar errado é uma arte, senão vira deboche\". O texto termina: \"O erudito podia resmungar, mas o povo se identificava.\"\n\nA pergunta: por que o \"falar errado\" de Adoniran era alvo de preconceito?",
        "Formas como \"nóis vai\" fogem das regras de concordância da **norma-padrão**. Para quem considera só a norma como \"certa\", isso parecia erro. Na verdade, é uma variedade popular usada de propósito, como estilo. O preconceito vinha do fato de que esse uso **transgredia a norma-padrão vigente à época**. Resposta **E**.",
        {"A": "Adoniran foi comediante, mas o texto não diz que esse jeito de falar era típico dos comediantes da época.",
         "B": "O povo **entendia e se identificava**; o problema não era a compreensão.",
         "C": "É o contrário: o texto diz que falar errado era a **arte** e o estilo de Adoniran.",
         "D": "O uso da fala popular **ampliou** a criação dele (\"o Samba do Arnesto é um monumento\"); não a restringiu."},
        "Quando o texto põe \"errado\" entre aspas, está avisando que o \"erro\" é um julgamento a partir da norma-padrão. Pergunte: errado em relação a quê?",
        [rec("desc39", "correta", "Descomplica"), rec("preconceito_ling", "analise"), rec("pol39", "B", "Poliedro Resolve")],
        [cl(POR, ASP, CTX, "Variedade popular nas letras de Adoniran Barbosa"),
         cl(POR, "Gramática da língua portuguesa (complemento)", "Concordância, regência e colocação", "Concordância popular (\"nóis vai\") × norma-padrão")],
        "**Objetivo:** reconhecer o preconceito linguístico e a variação como recurso estético (H27).\n\n**O que facilita:** a fala de Adoniran explica tudo.\n\n**O que dificulta:** B pode atrair quem acha que \"falar errado\" atrapalha a comunicação.\n\n" + inep("H27", "fácil", 534),
        "Ouça *Saudosa maloca* ou *Samba do Arnesto* com a turma e liste as formas populares. Reescreva um trecho na norma-padrão e discuta o que se perde.",
        "O debate sobre preconceito linguístico aparece em discussões sobre música popular, sotaques e escola; a variedade popular é marca de muitos gêneros, do samba ao funk.",
        recp("desc39", "preconceito_ling", "variacao"),
        (desc(39), pol(39), PDF)),
    "40": mc(
        "Relato de viagem (*Estadão*) sobre o **Festival de Parintins** (AM). Em 2018, o Boi Caprichoso (azul) ganhou seu 23º título, contra 31 do Garantido (vermelho). A autora canta as toadas dos dois bois, o que seria \"proibido\" na cidade, dividida entre as **torcidas**: \"em Parintins, você tem de ter um lado\". Quem tenta ficar em cima do muro (\"garanchoso\") é visto com desdém.\n\nA pergunta: o que mostra a apropriação de rivalidade, competitividade, torcida e gritos de guerra pelo festival?",
        "Títulos contados como campeonato, torcidas que não se misturam, rivalidade entre \"times\" de cores diferentes: são elementos típicos do **esporte**, especialmente do futebol. O festival folclórico incorporou esses elementos. Isso evidencia a **aproximação da manifestação folclórica com o esporte**. Resposta **D**.",
        {"A": "O local (o Bumbódromo) é citado, mas a pergunta é sobre rivalidade e torcida, que não dependem do local.",
         "B": "O texto fala dos moradores divididos, não da importância que turistas dão aos bois.",
         "C": "A autora continua cantando depois do evento, mas o texto não fala de interação social após a festa.",
         "E": "Os \"garanchosos\" não compõem nada; são só quem não escolhe um lado."},
        "Quando a pergunta lista elementos (rivalidade, torcida, gritos de guerra), pergunte: em que outra prática esses elementos são típicos? A resposta costuma estar nessa associação.",
        [rec("desc40", "correta", "Descomplica"), rec("pol40", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Educação Física", EF, "o corpo e a expressão artística e cultural", "Festival de Parintins e elementos esportivos"),
         cl("Educação Física", EF, "o esporte", "Torcida e rivalidade como traços esportivos em festa popular")],
        "**Objetivo:** reconhecer relações entre manifestações culturais e o esporte (H9).\n\n**O que facilita:** a pergunta já lista os elementos esportivos.\n\n**O que dificulta:** é preciso fazer a associação com o esporte, que o texto não nomeia.\n\n" + inep("H9", "mediana", 588),
        "Compare o Festival de Parintins com escolas de samba e torcidas de futebol: títulos, cores, hinos, rivalidades. Peça que os alunos montem um quadro com semelhanças e diferenças.",
        "O Festival de Parintins é transmitido pela TV e atrai turistas todo ano; o Boi-Bumbá foi reconhecido como patrimônio cultural do Brasil.",
        recp("desc40", "pol40"),
        (desc(40), pol(40), PDF)),
    "41": mc(
        "Reportagem (PEBMED) sobre **câncer de mama masculino**. Diz que o Brasil teve cerca de 60 mil novos casos de câncer de mama até o fim de 2019 e que, apesar do Outubro Rosa ser voltado às mulheres, é um **mito** achar que o câncer de mama não afeta homens. Lista fatores importantes para **detectar** a doença em homens: genética (casos na família), hormônios (medicamentos ou níveis anormais), **caroços** no tórax e **retração** da pele ou do mamilo.\n\nA pergunta: como as informações ajudam no combate à doença?",
        "A lista traz o que pode indicar a doença: histórico familiar, alterações hormonais, caroço, retração do mamilo. São **sinais indicadores da doença**, que ajudam o homem e o médico a desconfiar e buscar diagnóstico cedo. Resposta **A**.",
        {"B": "O número de 60 mil casos é citado, mas é de câncer de mama em geral, e o texto não fala em crescimento dos casos masculinos.",
         "C": "O texto não descreve exames (mamografia, biópsia), só sinais e fatores.",
         "D": "O mito citado é o de que homens não têm câncer de mama; a genética aparece como **fator real**, não como mito.",
         "E": "O Outubro Rosa é mencionado, mas a reportagem não alerta sobre o período das campanhas."},
        "Leia o título da lista: \"fatores importantes para **detectar**\". A pergunta sobre como o texto ajuda no combate está respondida aí.",
        [rec("desc41", "correta", "Descomplica"), rec("pol41", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl(POR, ARG, "função sociocomunicativa do gênero", "Reportagem de saúde com lista de sinais de alerta"),
         cl(POR, "Estudo do texto", "modos de organização da composição textual", "Texto informativo organizado em lista")],
        "**Objetivo:** reconhecer a finalidade de um texto de divulgação em saúde (H2, na formulação do INEP).\n\n**O que facilita:** a lista numerada.\n\n**O que dificulta:** D mistura a palavra \"mito\" com \"genética\", dois termos do texto.\n\n" + inep("H2", "fácil", 504),
        "Peça que a turma produza um panfleto de alerta sobre outra doença usando a mesma estrutura: mito comum + sinais de alerta + orientação de procurar atendimento.",
        "O Novembro Azul (saúde do homem) e o Outubro Rosa são campanhas anuais; o câncer de mama masculino é raro, mas costuma ser diagnosticado tarde por falta de informação.",
        recp("desc41", "pol41"),
        (desc(41), pol(41), PDF)),
    "42": mc(
        "Fragmentos do poema *Feijoada à minha moda*, de **Vinicius de Moraes**. Começa como uma **carta** à amiga Helena Sangirardi (\"Conforme um dia prometi [...] Envia-lhe a receita (poética)\") e segue como uma **receita** (feijão de molho, cozido quatro horas, carne-seca, paios, toucinho, torresmo, couve frita na gordura). Termina com despedida e assinatura: \"O seu Vinicius de Moraes\". Tudo em **versos rimados**, com expressões como \"desmilinguindo-se de gozo\", \"fogo alegre e presto\", \"(Melhor gordura nunca houve!)\".\n\nA pergunta: apesar das marcas de carta e receita, o que define o texto como poema?",
        "Carta e receita podem ter interlocutor, intimidade, procedimentos e ingredientes. O que é próprio do poema é a **linguagem expressiva**: versos, rimas, ritmo e imagens como o torresmo \"desmilinguindo-se de gozo\" e o \"fogo alegre\". Resposta **D**.",
        {"A": "Nomear um interlocutor (\"Amiga Helena\") é marca de **carta**.",
         "B": "Intimidade também aparece em cartas pessoais; não define o poema.",
         "C": "Descrever procedimentos é marca de **receita**.",
         "E": "Apresentar ingredientes também é marca de **receita**."},
        "Quando um texto mistura gêneros, separe as marcas de cada um. A alternativa certa será a única característica que **não** pertence aos outros gêneros citados.",
        [rec("desc42", "correta", "Descomplica"), rec("pol42", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl(POR, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Poema em forma de carta e receita (Vinicius de Moraes)"),
         cl(POR, FUN, "Funções da linguagem", "Função poética como traço que define o poema")],
        "**Objetivo:** reconhecer o que caracteriza o texto literário (poema) diante de outros gêneros (H4, na formulação do INEP).\n\n**O que facilita:** as alternativas A, B, C e E são claramente marcas de carta ou receita.\n\n**O que dificulta:** quase nada; questão facílima segundo o INEP.\n\n" + inep("H4", "facílima", 487),
        "Peça que os alunos transformem uma receita de família em poema, mantendo ingredientes e passos mas acrescentando rimas e imagens. Depois, comparem os dois textos.",
        "Textos que misturam gêneros (receita-poema, carta-conto) são comuns na literatura e nas redes sociais, onde gêneros se misturam o tempo todo.",
        recp("desc42", "pol42"),
        (desc(42), pol(42), PDF)),
    "43": mc(
        "**Texto I**: em 2012, a estudante **Regina Valkenborgh**, da Universidade de Hertfordshire (Reino Unido), pôs papel fotográfico dentro de uma lata com um furinho, uma **câmera pinhole** caseira. A lata foi **esquecida** num telescópio do observatório. Oito anos depois, revelou a foto de pôr do sol de maior exposição já feita: **2.953 arcos de luz** do Sol cruzando o céu.\n**Texto II**: a fotografia, com faixas curvas de luz sobre o céu escuro e a silhueta do observatório.\n\nA pergunta: que entendimento o experimento trouxe?",
        "A foto não foi planejada: a lata foi **esquecida** e o resultado apareceu por acaso, depois de oito anos. Mesmo assim, virou uma imagem de grande valor estético. Isso mostra que a **produção artística pode ser resultado do acaso**. Resposta **E**.",
        {"A": "É o contrário: a técnica simples e alternativa permitiu um registro que câmeras comuns não fariam.",
         "B": "O texto não diz que só se aprecia a natureza por meio de fotos.",
         "C": "A foto saiu de um **esquecimento**, não de um conhecimento científico aplicado à criação.",
         "D": "A câmera era de \"baixa tecnologia\"; o valor está na imagem obtida, não em avanço tecnológico."},
        "Procure no texto as palavras que contam **como** o resultado aconteceu: \"esquecida\", \"projeto esquecido acabou revelando\". Elas apontam para o acaso.",
        [rec("desc43", "correta", "Descomplica"), rec("pol43", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Artes", ART, "Artes Visuais", "Fotografia pinhole de longa exposição"),
         cl("Artes", ART, "Conteúdos estruturantes das linguagens artísticas", "Acaso como parte do processo de criação")],
        "**Objetivo:** reconhecer processos de criação na arte (H12).\n\n**O que facilita:** a palavra \"esquecida\" aparece duas vezes.\n\n**O que dificulta:** C e D usam o ambiente científico (universidade, telescópio) para confundir.\n\n" + inep("H12", "fácil", 554),
        "Construa câmeras pinhole com latas e papel fotográfico (ou explique o princípio com uma caixa de papelão). Discuta outros exemplos de arte em que o acaso é parte do processo.",
        "Fotos de longuíssima exposição (solarigrafia) são usadas por artistas e projetos escolares para registrar o caminho do Sol ao longo de meses.",
        recp("desc43", "pol43"),
        (desc(43), pol(43), PDF)),
    "44": mc(
        "Texto (UOL) sobre mudanças nos **Jogos Olímpicos**: o vôlei de praia entrou em 1996, o BMX em 2008 e o **break dance** em Paris 2024. Para os tradicionalistas, misturar esporte com cultura e arte é uma afronta. Skate e surfe estariam na fronteira; o break estaria \"do lado de lá\". Para o Comitê Olímpico Internacional, a decisão é uma estratégia para se comunicar com **jovens urbanos** que se exercitam e se divertem de um jeito muito diferente dos avós.\n\nA pergunta: o que essas mudanças mostram sobre o esporte?",
        "O COI incluiu modalidades novas para falar com os jovens de hoje e seus modos de se exercitar. O esporte olímpico está **se adaptando às demandas do seu tempo**. Resposta **E**.",
        {"A": "BMX e skate têm algo de aventura, mas o break dance e o vôlei de praia não; a ideia geral é atualização, não aventura.",
         "B": "É o contrário: o texto mostra mudanças no programa, não manutenção da forma padrão.",
         "C": "Só uma modalidade (o break) é dança; o esporte não se tornou dança.",
         "D": "O texto mostra o esporte se **aproximando** da cultura e da arte, não se afastando."},
        "Procure no texto a **justificativa** da mudança. Aqui ela vem no fim: comunicar-se com os jovens de hoje. Isso aponta para adaptação.",
        [rec("desc44", "correta", "Descomplica"), rec("pol44", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Educação Física", EF, "o esporte", "Inclusão do breaking nos Jogos de Paris 2024"),
         cl("Educação Física", EF, "a dança", "Fronteira entre dança, cultura e esporte")],
        "**Objetivo:** reconhecer transformações históricas do esporte (H9).\n\n**O que facilita:** a fala do COI no fim do texto.\n\n**O que dificulta:** C pode atrair quem generaliza a partir do break dance.\n\n" + inep("H9", "fácil", 505),
        "Faça uma linha do tempo das modalidades olímpicas e discuta com a turma: que práticas corporais dos jovens de hoje poderiam virar esporte olímpico? Quais critérios deveriam valer?",
        "O breaking estreou nos Jogos de Paris 2024, mas não está no programa dos Jogos de Los Angeles 2028, o que mostra que o programa olímpico continua mudando.",
        recp("desc44", "pol44"),
        (desc(44), pol(44), PDF)),
    "45": mc(
        "Reportagem (site *Lunetas*) sobre **memes e fake news** na educação. Diz que, na \"economia da velocidade\", há quem aposte no humor, no engajamento político e na **mentira**, e pergunta se todos conseguem entender as mensagens compartilhadas. Uma professora de português de Samambaia (DF) criou uma proposta de leitura crítica de memes com alunos do ensino fundamental, porque percebeu que alunos e pais **divulgavam conteúdos sem saber o que havia por trás**. Conclui: em tempos de notícias falsas, **imagens manipuladas** e memes usados como \"triunfo da verdade de cada um\", checar informação e interpretar texto viram \"moedas valiosas\".\n\nA pergunta: que crítica a reportagem sustenta?",
        "O problema apontado é a circulação de mensagens **falsas ou manipuladas** que as pessoas compartilham sem analisar; a solução proposta é o letramento midiático. A crítica é à **divulgação de informação manipulada em postagens virtuais**. Resposta **B**.",
        {"A": "O texto não pede fiscalização do uso de aplicativos pelas crianças; propõe **educar** o olhar.",
         "C": "A reportagem **valoriza** o uso de memes de WhatsApp como material didático.",
         "D": "O humor é citado, mas o problema não é o meme engraçado em si, e sim a mentira e a manipulação.",
         "E": "O engajamento político aparece como um dos usos, mas a crítica central é à desinformação, qualquer que seja o objetivo."},
        "Distinga o **assunto** (memes) da **crítica** (o que está errado no uso deles). A crítica aparece em palavras como \"mentira\", \"falsas\", \"manipuladas\".",
        [rec("desc45", "correta", "Descomplica"), rec("cnn_memes", "enunciado", "CNN Brasil"), rec("pol45", "analise", "Poliedro Resolve")],
        [cl(POR, DIG, "a função social das novas tecnologias", "Memes, fake news e letramento midiático na escola"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Reportagem com crítica à desinformação")],
        "**Objetivo:** reconhecer a crítica sustentada por uma reportagem sobre mídias digitais (H4, na formulação do INEP).\n\n**O que facilita:** o último parágrafo resume a crítica.\n\n**O que dificulta:** quase nada; questão facílima segundo o INEP.\n\n" + inep("H4", "facílima", 499),
        "Reproduza a proposta da professora: leve memes reais para a sala e peça que os alunos identifiquem quem fez, com que intenção e se há informação falsa ou manipulada. Mostre sites de checagem.",
        "A circulação de desinformação em aplicativos de mensagem é tema de debates sobre regulação das plataformas e sobre educação midiática nas escolas.",
        recp("desc45", "cnn_memes", "pol45"),
        (desc(45), pol(45), PDF)),
}

if __name__ == "__main__":
    salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 16 a 25."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D1_CD1"
LP, ART, EF = "Língua Portuguesa", "Artes", "Educação Física"
TXT = "Estudo do texto"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
LIT = "Estudo do texto literário"
PSOC = "produção literária e processo social"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
PDV = "formas de apresentação de diferentes pontos de vista"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
ARV = "Produção e recepção de textos artísticos"
CORP = "Estudo das práticas corporais"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/enem2021_1dia.aspx"
ELITE = "https://sisq.elitecampinas.com.br/GabaritoVestibulares/VisualizarProvaVestibularCompleta?vestibular=enem&ano=2021&sem_layout=&pagina=1&prova_vestibular_id=385189&fase="

novo("obj", "Resolução comentada do 1º dia do ENEM 2021 (Curso Objetivo)", OBJ, "comentario")
SLUG = {
    16: "nesse-artigo-de-opiniao-apresentacao-da-letras-da-cancao-sinal-fechado-e-uma-estrategia-argumenta",
    17: "o-texto-atribui-o-enfraquecimento-mito-da-democracia-racial-no-futebol",
    18: "nessa-obra-que-retrata-uma-cena-de-caramuru-celebre-poema-epico-brasileiro-filiacao-estetica",
    19: "o-texto-indica-que-transformacoes-nas-experiencias-ludicas-na-infancia",
    20: "considerado-o-primeiro-projeto-de-danca-contemporanea-concebido-para-a-rede-esse-trabalho-e-apresen",
    21: "os-textos-e-ii-abordam-situacao-dos-reservatorios-de-agua-doce-planeta-entretanto-diverge",
    22: "no-texto-constata-se-que-os-usos-de-pronomes-variaram-ao-longo-tempo-e-que-atualmente-tem-empreg",
    23: "forma-original-de-john-lennon-da-silva-reinterpretar-coreografia-de-morte-cisne-demonstra-q",
    24: "narrativa-concentra-sua-forca-expressiva-no-manejo-de-recursos-formais-e-numa-representacao-ficcio",
    25: "representacao-discurso-intimidador-engendrada-no-fragmento-e-responsavel-por",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
ASS24 = "https://plataformaassaad.com.br/?p=10205"
ASS25 = "https://plataformaassaad.com.br/?p=10217"
novo("ass24", "Questão 24: resolução comentada (Plataforma Assaad)", ASS24, "comentario")
novo("ass25", "Questão 25: resolução comentada (Plataforma Assaad)", ASS25, "comentario")
novo("sinal_fechado", "Sinal Fechado (canção de Paulinho da Viola, 1969)", "https://pt.wikipedia.org/wiki/Sinal_Fechado", "wikipedia")
novo("maracanaco", "Maracanaço (a final da Copa de 1950)", "https://pt.wikipedia.org/wiki/Maracana%C3%A7o", "wikipedia")
novo("barbosa", "Barbosa (goleiro da seleção em 1950)", "https://pt.wikipedia.org/wiki/Barbosa_(futebolista)", "wikipedia")
novo("moema_masp", "Moema, de Victor Meirelles (acervo do MASP, em inglês)", "https://masp.org.br/en/collections/works/moema", "artigo")
novo("moema_miyoshi", "Moema e a pintura de Victor Meirelles: artigo de Alexandre Gaiotto Miyoshi (Unicamp, PDF)", "https://www.ifch.unicamp.br/fppgs/atas/2008/MIYOSHI, Alexandre Gaiotto - IVEHA.pdf", "artigo")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + tuple(extra) + (OBJ, ELITE)


INEP = "\n\n**Dados do INEP:** habilidade {h} de Linguagens; dificuldade {d} (nota equivalente {n})."

F = {
    "16": mc(
        "O artigo \"Devagar, devagarinho\" critica a vida acelerada: estamos afobados, voltados para o próprio umbigo, com \"falas robóticas e silêncios glaciais\". Para ilustrar, cita a canção **Sinal fechado**, de Paulinho da Viola, em que dois conhecidos se encontram num sinal de trânsito e trocam frases rápidas e vazias (\"Olá, como vai? / Eu vou indo, e você, tudo bem?\"... \"Me perdoe a pressa\"). Depois critica o culto à velocidade e apresenta o movimento *slow life* como alternativa.\n\nA pergunta: por que a letra da canção é uma estratégia para sensibilizar o leitor?",
        "A crítica do artigo é abstrata (\"culto à velocidade\", \"comunicação vazia\"). A canção mostra isso acontecendo numa cena do dia a dia que todo mundo reconhece. Ela **exemplifica o fato criticado no texto com uma situação concreta**. Resposta **B**.",
        {"A": "A canção mostra a pressa, mas não fala de riscos dela. A crítica aos efeitos vem depois, no texto do autor.",
         "C": "A letra mostra só a aceleração. A serenidade (o *slow life*) aparece no último parágrafo, fora da canção.",
         "D": "O artigo não questiona a ideia de que a vida moderna é acelerada; ele a confirma e critica.",
         "E": "A solução (*slow life*) está no fim do artigo, não na letra da canção."},
        "Quando um texto de opinião cita uma música, um filme ou um caso, pergunte: isso **prova**, **exemplifica** ou **contradiz** a tese? Na maioria das vezes, exemplifica.",
        [rec("sinal_fechado", "enunciado"), rec("desc16", "correta", "Descomplica")],
        [cl(LP, ARG, PDV, "Exemplificação com letra de canção em artigo de opinião"),
         cl(LP, ARG, "organização e progressão textual", "Do exemplo concreto à crítica e à proposta (slow life)")],
        "**Objetivo:** reconhecer a função argumentativa de um exemplo.\n\n**O que facilita:** o próprio texto diz \"Ilustra bem esse estado de espírito a música\".\n\n**O que dificulta:** as alternativas C e E misturam a canção com o restante do artigo." + INEP.format(h="H24", d="mediana", n=599),
        "Toque *Sinal fechado* e peça que a turma reescreva o diálogo como uma conversa de aplicativo de mensagens hoje. Discuta o que mudou e o que continua igual.",
        "O debate sobre a pressa e o excesso de estímulos voltou com as discussões sobre tempo de tela, vídeos acelerados e a redução da jornada de trabalho (fim da escala 6x1).",
        recp("sinal_fechado", "obj"),
        fontes(16)),
    "17": mc(
        "O texto mostra o racismo na história do futebol brasileiro. Em 1950, depois da derrota para o Uruguai, a crônica esportiva escolheu o goleiro **Barbosa** e o defensor **Bigode**, negros, como bodes expiatórios, e eles suportaram o \"linchamento moral\" sem reação. Nos anos 1970, **Paulo César Lima**, que não se encaixava no estereótipo do \"bom negro\", foi chamado de \"**jogador-problema**\". Ele contra-atacava: disse à imprensa francesa que o racismo existe, \"mesmo na Seleção Brasileira\". Sua ousadia foi pronunciar a palavra proibida no discurso oficial que reafirmava o mito da democracia racial.\n\nA pergunta: a que o texto atribui o enfraquecimento do mito da democracia racial no futebol?",
        "O mito dizia que no Brasil não havia racismo. Quem o enfraqueceu foi Paulo César, ao **falar abertamente** de racismo e enfrentar quem o culpava. Resposta **E**: a **atitude contestadora de um \"jogador-problema\"**.",
        {"A": "Culpar Barbosa e Bigode foi uma manifestação do racismo, mas eles não reagiram. Isso não enfraqueceu o mito; mostrou que ele escondia preconceito.",
         "B": "A projeção mundial do país pelo futebol é parte do \"paradoxo\" descrito no início, não a causa do enfraquecimento do mito.",
         "C": "A visão do futebol como profissão de pobres e marginais é o contexto histórico, não o que enfraqueceu o mito.",
         "D": "A interdição da palavra \"racismo\" **sustentava** o mito. O que o enfraqueceu foi quebrar essa interdição."},
        "Fique atento à diferença entre **causa** do problema e **reação** a ele. A pergunta quer quem enfraqueceu o mito, ou seja, quem reagiu.",
        [rec("maracanaco", "enunciado"), rec("barbosa", "A"), rec("desc17", "correta", "Descomplica")],
        [cl(EF, CORP, "o esporte", "Racismo no futebol: de Barbosa a Paulo César Lima"),
         cl(LP, TXT, LEIT, "Relação de causa entre a atitude de um jogador e o enfraquecimento de um mito")],
        "**Objetivo:** identificar, num texto sobre esporte e sociedade, o fator apontado como causa de uma mudança.\n\n**O que facilita:** o último parágrafo explica a \"ousadia\" de Paulo César.\n\n**O que dificulta:** o texto é denso, com termos como \"paradoxo\", \"bodes expiatórios\" e \"palavra interdita\". D é a armadilha: cita a interdição, que é o oposto do que enfraqueceu o mito." + INEP.format(h="H9", d="dificílima", n=679),
        "Peça que a turma pesquise o caso Vinícius Júnior na Espanha (2023) e compare com o de Paulo César nos anos 1970: o que mudou na reação ao racismo?",
        "Os ataques racistas a Vinícius Júnior na Espanha levaram a condenações judiciais em 2024 e ao debate sobre punições a clubes e torcidas.",
        recp("maracanaco", "barbosa", "obj"),
        fontes(17)),
    "18": mc(
        "A pintura *Moema* (1866), de Victor Meirelles (acervo do MASP), retrata uma cena do poema épico *Caramuru*, de Santa Rita Durão: a indígena Moema, que se lançou ao mar atrás do amado Diogo Álvares, aparece morta na praia, com o corpo claro, nu e harmonioso, numa paisagem ampla e melancólica.\n\nA pergunta: como se manifesta na obra a filiação à estética romântica?",
        "O Romantismo brasileiro transformou o indígena em herói nacional idealizado. Na tela, Moema tem corpo de \"Vênus\" europeia, pele clara e pose elegante, numa cena de morte por amor cheia de emoção. É a **representação dramática e idealizada do corpo da índia**. Resposta **D**.",
        {"A": "O Romantismo não busca o **retrato fiel**; ele idealiza. A Moema da tela segue o padrão europeu de beleza.",
         "B": "A morte está na cena, mas a pergunta é sobre a marca romântica, que está na idealização, e não numa reflexão sobre fragilidade humana.",
         "C": "Retratar uma cena de *Caramuru* é ilustrar uma obra do cânone; isso não é, em si, uma marca romântica.",
         "E": "A natureza na tela acompanha o drama da personagem; não há oposição entre ser humano e natureza."},
        "Romantismo brasileiro + indígena = **idealização** (o índio herói, belo, de sentimentos nobres). Procure essa palavra nas alternativas.",
        [rec("moema_masp", "enunciado"), rec("moema_miyoshi", "analise"), rec("desc18", "correta", "Descomplica")],
        [cl(ART, ARV, "Artes Visuais", "Moema, de Victor Meirelles: indianismo romântico na pintura"),
         cl(LP, LIT, "relações entre literatura, outras artes e outros saberes", "Pintura inspirada no poema épico Caramuru")],
        "**Objetivo:** reconhecer características do Romantismo numa pintura.\n\n**O que facilita:** a lembrança do indianismo estudado em literatura (José de Alencar).\n\n**O que dificulta:** quem não vê bem a imagem pode se apoiar só no tema da morte (B)." + INEP.format(h="H12", d="mediana", n=565),
        "Mostre a tela e leia as estrofes de *Caramuru* sobre a morte de Moema. Depois compare com *Iracema*, de José de Alencar: o que as duas indígenas têm em comum?",
        "Artistas indígenas contemporâneos, como Jaider Esbell e Denilson Baniwa, têm questionado as imagens idealizadas dos povos indígenas feitas pela arte do século XIX.",
        recp("moema_masp", "moema_miyoshi", "obj"),
        fontes(18)),
    "19": mc(
        "O texto, publicado no Dia Internacional dos Direitos da Infância, compara as crianças de hoje com as dos anos 1990. Hoje elas têm **menos lazer**, mais deveres e atividades extracurriculares. Quando brincam, a maioria não brinca com outras crianças no parque, na rua ou na praça, mas **em casa, muitas vezes sozinha**, e mais com **aparelhos eletrônicos** do que com brinquedos.\n\nA pergunta: o que o texto indica sobre as transformações nas brincadeiras das crianças?",
        "Trocar a rua e o parque pela casa, e o brinquedo pelo aparelho eletrônico, significa que as crianças se movimentam menos. As mudanças **promoveram uma vivência corporal menos ativa**. Resposta **D**.",
        {"A": "É o contrário: as crianças brincam mais sozinhas, e as relações entre elas diminuíram.",
         "B": "O texto diz que as crianças têm **menos** lazer.",
         "C": "Não há criação de novos espaços; as brincadeiras saíram da rua e da praça para dentro de casa.",
         "E": "O texto diz que elas dedicam **menos** tempo para brincar."},
        "Releia o texto procurando as palavras de comparação (menos, mais, sozinhas). Elas eliminam as alternativas que dizem o contrário.",
        [rec("desc19", "correta", "Descomplica")],
        [cl(EF, CORP, "as brincadeiras", "Mudanças nas brincadeiras infantis e sedentarismo"),
         cl(EF, CORP, "possibilidades de vivência crítica e emancipada do lazer", "Direito da criança ao lazer")],
        "**Objetivo:** inferir consequências das mudanças nas práticas lúdicas.\n\n**O que facilita:** o texto é curto e claro.\n\n**O que dificulta:** a palavra \"corporal\" não aparece no texto; o aluno precisa inferir que brincar em casa, com eletrônicos, é menos ativo." + INEP.format(h="H9", d="mediana", n=567),
        "Peça que os alunos entrevistem um adulto sobre as brincadeiras da infância dele e comparem com as próprias. Listem quais exigiam mais movimento.",
        "Em 2025 entrou em vigor no Brasil a lei que restringe o uso de celulares nas escolas, em parte para estimular a convivência e as brincadeiras no recreio.",
        recp("obj"),
        fontes(19)),
    "20": mc(
        "O texto apresenta *Mini@tures*, de Didier Mulleras, considerado o primeiro projeto de dança contemporânea feito para a internet. As miniaturas juntam movimento, computador, internet e vídeo; a dança \"cabe na palma da mão\". O processo de criação levou em conta o tempo de download e o tamanho dos arquivos. \"A graça das miniaturas está justamente na **contaminação entre mídias**: corpo/dança/computação gráfica/internet.\"\n\nA pergunta: por que o trabalho é apresentado como inovador?",
        "O trabalho mistura várias linguagens (dança, vídeo, computação gráfica, internet) e com isso conquista \"um novo território para a dança\". Isso é **arte multimodal**, que amplia as possibilidades de expressão estética. Resposta **D**.",
        {"A": "O texto não fala de arte conceitual nem de oposição aos grandes espetáculos.",
         "B": "Não há menção a financiamento; a internet é o **palco**, não um meio de divulgação.",
         "C": "Os movimentos são de bailarinos; a computação gráfica é um recurso entre outros, não a fonte dos movimentos.",
         "E": "O espetáculo foi adaptado aos limites técnicos (download, tamanho de arquivo), não ao perfil de cada usuário."},
        "\"Contaminação entre mídias\" = várias linguagens juntas = **multimodal**.",
        [rec("desc20", "correta", "Descomplica")],
        [cl(ART, ARV, "Dança", "Dança contemporânea criada para a internet (Mini@tures)"),
         cl(LP, "Estudo dos gêneros digitais", "a função social das novas tecnologias", "Arte multimodal na rede")],
        "**Objetivo:** reconhecer o caráter inovador de uma obra que une dança e tecnologia.\n\n**O que facilita:** a expressão \"contaminação entre mídias\".\n\n**O que dificulta:** C parece verdadeira (a tela substitui o palco), mas erra ao dizer que os movimentos são gerados por computador." + INEP.format(h="H30", d="difícil", n=635),
        "Peça que grupos gravem uma dança de 15 segundos pensada para a tela do celular e discutam o que muda em relação a uma dança feita para o palco.",
        "Coreografias criadas para redes sociais de vídeos curtos viraram fenômeno e levaram a debates sobre direitos autorais de coreógrafos.",
        recp("obj"),
        fontes(20)),
    "21": mc(
        "O Texto I, \"O mito da estiagem em São Paulo\", diz que os estoques de água doce são **inesgotáveis**, porque o ciclo da água (evaporação e chuva) os **repõe indefinidamente**; admite só que a água se distribui de forma desigual. O Texto II explica que a sedimentação no fundo dos reservatórios forma argila impermeável; a água não penetra no solo e **os aquíferos não conseguem recuperar seu nível**.\n\nA pergunta: em que ideia os textos divergem?",
        "O Texto I garante que os estoques sempre se repõem; o Texto II mostra um caso em que eles **não** se repõem (os aquíferos). A divergência está na possibilidade de **manter os estoques de água doce**. Resposta **A**.",
        {"B": "Nenhum dos textos discute se a água superficial pode ou não ser consumida; o Texto II só diz que, se não for usada, evapora.",
         "C": "O Texto I **admite** que regiões áridas têm déficit; o Texto II não fala de regiões áridas. Não há divergência aqui.",
         "D": "Nenhum texto propõe reduzir a chuva ou a evaporação; o Texto I diz até que o homem não pode interferir no ciclo.",
         "E": "O Texto I constata a desigualdade da distribuição, mas nenhum dos dois fala em igualá-la."},
        "Em questões de divergência, ache uma afirmação do Texto I e veja se o Texto II a **nega**. Aqui: \"serão repostos indefinidamente\" × \"não conseguem recuperar seu nível\".",
        [rec("desc21", "correta", "Descomplica")],
        [cl(LP, ARG, PDV, "Divergência entre textos sobre a reposição dos estoques de água doce"),
         cl(LP, TXT, LEIT, "Comparação de textos de divulgação sobre recursos hídricos")],
        "**Objetivo:** comparar dois textos e identificar o ponto de divergência.\n\n**O que facilita:** o título do Texto I (\"O mito da estiagem\") já mostra a posição otimista.\n\n**O que dificulta:** os textos usam vocabulário de Geografia (ciclo hidrológico, aquíferos, sedimentação)." + INEP.format(h="H22", d="mediana", n=562),
        "Relembre a crise hídrica de São Paulo (2014-2015), contexto dos dois textos, e peça que a turma decida com qual dos textos concorda, usando dados.",
        "Secas recordes na Amazônia (2023 e 2024) e a crise hídrica de 2021 no Sudeste reacenderam o debate sobre a segurança hídrica no Brasil.",
        recp("obj"),
        fontes(21)),
    "22": mc(
        "O texto, da revista Pesquisa FAPESP, diz que o tratamento informal está se espalhando: o professor Ataliba Castilho, de 78 anos, conta que os alunos o tratam por \"você\", não por \"senhor\". Mas o \"você\" não reina sozinho: o \"**tu**\" predomina em Porto Alegre e convive com o \"você\" no Rio e em Recife; o \"você\" predomina em São Paulo, Curitiba, Belo Horizonte e Salvador. Em cartas antigas (fim do século XIX e início do XX), o \"tu\" já era mais íntimo que o \"você\".\n\nA pergunta: o que esse processo revela?",
        "O uso dos pronomes mudou com o tempo e varia de região para região. Poder usar tanto \"tu\" quanto \"você\" mostra que a língua não é uma só: ela tem variantes. A possibilidade **caracteriza a diversidade da língua**. Resposta **B**.",
        {"A": "A idade aparece no exemplo do professor, mas o texto mostra que a escolha depende sobretudo da **região**.",
         "C": "O \"tu\" predomina em algumas cidades, mas não em todo o país; em São Paulo, por exemplo, predomina o \"você\".",
         "D": "O texto mostra que **há** diferença de formalidade (o \"tu\" era mais próximo que o \"você\" nas cartas).",
         "E": "O texto mostra justamente que a língua **muda** com o tempo."},
        "Em questões de variação linguística, desconfie de alternativas com palavras absolutas (\"todo o país\", \"inexistência\", \"inalterada\").",
        [rec("desc22", "correta", "Descomplica")],
        [cl(LP, ASP, REG, "Variação regional e histórica dos pronomes tu e você"),
         cl(LP, "Gramática da língua portuguesa (complemento)", "Morfologia (classes de palavras)", "Pronomes de tratamento e pessoais")],
        "**Objetivo:** reconhecer a variação linguística no uso dos pronomes de tratamento.\n\n**O que facilita:** o próprio enunciado resume a variação no tempo e no espaço.\n\n**O que dificulta:** A usa o exemplo do professor, que é real, mas não é a conclusão do texto." + INEP.format(h="H26", d="fácil", n=523),
        "Faça uma enquete na turma: com quem cada um usa \"tu\", \"você\" ou \"senhor(a)\"? Depois compare com colegas de outras regiões, se houver.",
        "Pesquisas do projeto Atlas Linguístico do Brasil (ALiB) mapeiam o uso de \"tu\" e \"você\" pelas capitais.",
        recp("obj"),
        fontes(22)),
    "23": mc(
        "O solo *A morte do cisne* (1905), de Mikhail Fokine, com música de Saint-Saëns, mostra o último voo de um cisne. Na versão original, uma bailarina de branco, na ponta dos pés, interpreta a agonia da ave. Em 2012, **John Lennon da Silva**, de 20 anos, morador de São Mateus (Zona Leste de São Paulo), dançou a coreografia de jeans, camiseta e tênis, no estilo **popping** da *street dance*. O vídeo virou sucesso no YouTube.\n\nA pergunta: o que essa reinterpretação demonstra?",
        "O dançarino juntou uma obra clássica do balé russo com uma dança urbana da periferia e criou algo novo e elogiado. Isso mostra que **a criação artística é beneficiada pelo encontro de modelos de diferentes realidades socioculturais**. Resposta **B**.",
        {"A": "O figurino mudou, mas foi consequência da escolha do estilo de dança, não a causa da nova coreografia.",
         "C": "O texto não mostra hierarquia entre balé e dança de rua; mostra uma mistura bem-sucedida.",
         "D": "O texto não fala da formação do dançarino, e a alternativa parte de um preconceito: ele conhecia a coreografia clássica bem o bastante para reinterpretá-la.",
         "E": "O texto não discute diferença entre homens e mulheres na dança."},
        "Quando o texto mostra uma mistura que deu certo (clássico + popular), a resposta costuma falar em **diálogo** ou **encontro** de culturas.",
        [rec("desc23", "correta", "Descomplica")],
        [cl(ART, ARV, "Dança", "A morte do cisne em versão de street dance"),
         cl(EF, CORP, "a dança", "Encontro entre balé clássico e dança urbana")],
        "**Objetivo:** reconhecer o valor do diálogo entre culturas na criação artística.\n\n**O que facilita:** o texto é narrativo e claro.\n\n**O que dificulta:** A cita o figurino, que realmente mudou." + INEP.format(h="H14", d="fácil", n=550),
        "Mostre o vídeo de Anna Pavlova (1925) e o de John Lennon da Silva lado a lado. Peça que a turma liste o que se manteve (a história do cisne) e o que mudou.",
        "O *breaking* estreou como modalidade olímpica nos Jogos de Paris 2024, mais um sinal da valorização das danças urbanas.",
        recp("obj"),
        fontes(23)),
    "24": mc(
        "No trecho do romance *Assim na terra como embaixo da terra*, de Ana Paula Maia, um detento idoso lembra os primeiros anos de prisão: apanhou dezenas de vezes, teve o crânio esmagado, braços e pernas quebrados, foi jogado de uma laje e deixado para morrer, quase nunca soube por quê. Hoje **não questiona mais**: obedece, baixa a cabeça, apanha \"às vezes com motivo, às vezes sem\". Pouquíssimos chegam à velhice encarcerados.\n\nA pergunta: a representação ficcional, junto com os recursos formais, faz o quê?",
        "A prisão do romance funciona fora de qualquer lei: o preso apanha sem motivo, é quase morto e ninguém responde por isso. Essa é a lógica de um **estado de exceção**, em que direitos são suspensos. A narrativa **traz à tona atitudes de um estado de exceção**. Resposta **B**.",
        {"A": "O texto não reforça o senso comum (por exemplo, \"bandido bom é bandido morto\"); ele expõe a violência contra o preso.",
         "C": "O texto dá visibilidade a um preso, mas não cria diálogo com ele: o personagem nem fala. \"Interlocução\" não descreve o trecho.",
         "D": "A narração é seca, quase sem comentário; não apela para a empatia nem defende explicitamente a justiça.",
         "E": "Nada no trecho é absurdo ou fantástico; a violência é narrada de forma realista."},
        "Repare no **tom** da narração: frases curtas, secas, sem adjetivos de emoção. O texto mostra a violência como rotina, sem lei.",
        [rec("ass24", "correta", "Plataforma Assaad"), rec("desc24", "C", "Descomplica")],
        [cl(LP, LIT, PSOC, "Violência no sistema prisional em Ana Paula Maia"),
         cl(LP, LIT, REP, "Frases curtas e narração seca como recurso expressivo")],
        "**Objetivo:** relacionar recursos formais de uma narrativa contemporânea a uma crítica social.\n\n**O que facilita:** a descrição explícita da violência sem motivo.\n\n**O que dificulta:** a expressão \"estado de exceção\" é um conceito que muitos alunos não conhecem; C e D parecem \"simpáticas\" ao tema.\n\n**Dados do INEP:** o banco não traz habilidade com nível de dificuldade calculado para esta questão (habilidade H15 de Linguagens). As resoluções consultadas (Descomplica e Plataforma Assaad) concordam com o gabarito B.",
        "Explique o conceito de estado de exceção (suspensão de direitos pelo próprio Estado) e peça que a turma ache, no trecho, cada sinal de que a lei não vale ali dentro.",
        "Em 2023 o STF reconheceu o \"estado de coisas inconstitucional\" do sistema prisional brasileiro e mandou o governo apresentar um plano para enfrentá-lo.",
        recp("ass24", "obj"),
        fontes(24, ASS24)),
    "25": mc(
        "No trecho do conto \"A mulher do vizinho\", de Fernando Sabino, um delegado ameaça o vizinho de um General, que ele trata como estrangeiro: \"Nunca ouviu falar num troço chamado autoridades constituídas?\", \"Sei como tratar gringos feito o senhor\", \"Morou?\". Então a mulher do vizinho responde no mesmo tom: o marido não é gringo, e ela é brasileira, prima de um Major, sobrinha de um Coronel e **filha de um General**. \"Morou?\" Estarrecido, o delegado só consegue perguntar, humilde: \"**Da ativa, minha senhora?**\"\n\nA pergunta: a representação do discurso intimidador no fragmento é responsável por quê?",
        "O humor vem da virada: o delegado intimida com a autoridade, a mulher responde com a mesma arma (parentes militares e o mesmo \"Morou?\"), e o valentão vira um homem submisso, preocupado só em saber se o general é \"da ativa\". Essa estrutura de piada, com desfecho surpreendente, dá à narrativa um **tom anedótico**. Resposta **B**.",
        {"A": "O delegado é xenófobo, mas a mulher não critica a xenofobia: ela também usa a hierarquia para intimidar. O alvo do humor é a submissão à autoridade, não as ideias xenófobas.",
         "C": "O narrador não esconde seu ponto de vista; ele constrói a cena para o leitor rir do delegado.",
         "D": "A hostilidade existe, mas ela é o meio, não o efeito. O resultado da troca de ameaças é o riso.",
         "E": "O conto mostra relações de poder estereotipadas, mas para **ridicularizá-las**, não para exaltá-las. Atenção: a resolução da Descomplica indicou E; o gabarito oficial do INEP é B."},
        "Quando um texto termina com uma frase surpreendente que vira a situação do avesso, pense em **anedota** (piada).",
        [rec("ass25", "correta", "Plataforma Assaad"), rec("desc25", "E", "Descomplica")],
        [cl(LP, LIT, REP, "Crônica-conto de Fernando Sabino com estrutura de anedota"),
         cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Discurso intimidador e inversão de autoridade")],
        "**Objetivo:** reconhecer o efeito de humor construído pela representação de um discurso.\n\n**O que facilita:** o desfecho \"Da ativa, minha senhora?\" é claramente cômico.\n\n**O que dificulta:** A e E descrevem elementos reais do texto (xenofobia, relações de poder), e o verbo \"exaltar\" em E passa despercebido. O INEP classificou a questão como de dificuldade \"impossível\".\n\n**Divergência:** a resolução da Descomplica aponta E, contra o gabarito oficial B; a da Plataforma Assaad concorda com o gabarito oficial. Esta ficha segue o gabarito oficial." + INEP.format(h="H16", d="impossível", n=792),
        "Leia o trecho em voz alta com dois alunos fazendo o delegado e a mulher. Depois pergunte: em que momento a plateia ri? Por quê?",
        "A expressão \"você sabe com quem está falando?\", estudada pelo antropólogo Roberto DaMatta, continua aparecendo em vídeos virais de abordagens e discussões, o que mostra que o tema do conto segue atual.",
        recp("ass25", "obj"),
        fontes(25, ASS25)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2018, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 16 a 25."""
from base import cl, mc, salvar
from r2018reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar

registrar()
LP, ART = "Língua Portuguesa", "Artes"
LIT = "Estudo do texto literário"
REP = "representação literária: natureza, função, organização e estrutura do texto literário"
SOC = "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção"
OUT = "relações entre literatura, outras artes e outros saberes"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
REG = "uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais"
FUN = "Funções da linguagem e comunicação (complemento)"
DIG = "Estudo dos gêneros digitais"
ARV = "Produção e recepção de textos artísticos"

F = {
    "16": mc(
        "Texto de Lúcia Fróes (*Vertigens*): numa baixada seca, só tufos de capim, uma árvore quase sem folhas que \"abre-se em farrapos de sombra\", uma pedra e o sol que \"explode\". A mulher é magra, ossuda, de \"aridez sufocante\"; \"desapossada e despojada\", sem retratos na memória. \"A mulher esvaziada emudece, se dessangra, se cristaliza, se mineraliza. Já é quase de pedra como a pedra a seu lado.\" No fim, sua sombra se alonga e se enlaça aos farrapos de sombra da árvore.\n\nA pergunta: nessa correlação entre paisagem e personagem, como se configura a condição humana?",
        "A mulher e a paisagem se fundem: a aridez do lugar é também a dela; ela vira pedra como a pedra; sua sombra se enlaça à da árvore. Ela está sozinha (\"único ser nas cercanias\", \"sua sombra somente é que lhe faz companhia\"). A condição humana aparece **amalgamada (fundida) pelo processo comum de desertificação e de solidão**. Resposta **A**.",
        {"B": "Não há fortalecimento: a mulher se esvazia, emudece, se dessangra.",
         "C": "A luz é forte (\"o sol explode\"), mas não há exuberância; tudo é seco e escasso.",
         "D": "O texto diz que ela não tem retratos na memória e não se abate; não há drama de identidade ou origem.",
         "E": "Ela fica quase imóvel, mas o texto não fala de opressão; e a sombra dela ainda se move e se enlaça à árvore."},
        "Liste os adjetivos da paisagem e os da mulher. São os mesmos? Então paisagem e pessoa se misturam.",
        recs(16),
        [cl(LP, LIT, REP, "Fusão entre personagem e paisagem árida em prosa poética"),
         cl(LP, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Gradação (emudece, dessangra, cristaliza, mineraliza)")],
        "**Objetivo:** interpretar a relação entre espaço e personagem num texto literário.\n\n**O que facilita:** a frase \"quase de pedra como a pedra a seu lado\".\n\n**O que dificulta:** o vocabulário de A (\"amalgamada\") e a atração de E, que parece descrever a cena seca."
        + inep(16),
        "Compare o texto com *Vidas secas*, de Graciliano Ramos: como a seca aparece nos personagens?",
        "A desertificação atinge áreas do semiárido brasileiro; o tema aparece em relatórios sobre mudanças climáticas.",
        recsp(16),
        fontes(16)),
    "17": mc(
        "Crônica de Roberto Freire (*O Estado de S. Paulo*, 2006): \"Aconteceu mais de uma vez: ele me abandonou. Como todos os outros. O quinto. A gente já estava junto há mais de um ano. Parecia que dessa vez seria para sempre.\" Só depois o leitor descobre que \"ele\" é **um telefone celular**, perdido num táxi. No fim, o narrador decide passar na papelaria: \"nenhuma das minhas agendinhas de papel jamais me abandonou\".\n\nA pergunta: para atrair o leitor e criar um fio condutor, de que o autor se utiliza?",
        "O começo imita um relato de fim de namoro: \"ele me abandonou\", \"parecia que seria para sempre\", \"dão no pé\". São **frases feitas** de situações amorosas estereotipadas, que criam o clima do texto; depois vem a surpresa de que se trata de um celular. Resposta **C**.",
        {"A": "Há primeira pessoa, mas não é \"mais uma desilusão amorosa\": é a perda de um celular.",
         "B": "Há humor, mas a ironia sobre produtos descartáveis não é o recurso que conduz o texto; o fio condutor é a linguagem de romance.",
         "D": "Há quebra de expectativa, mas ela não serve para ocultar informações; a informação é revelada logo.",
         "E": "Os verbos no passado não aproximam os fatos; e o texto também usa presente e futuro."},
        "Leia o primeiro parágrafo como se fosse sobre um namorado. Quais frases você já ouviu em histórias de amor?",
        recs(17, "A"),
        [cl(LP, LIT, REP, "Crônica humorística: clichês amorosos aplicados ao celular"),
         cl(LP, ARG, "organização e progressão textual", "Fio condutor construído por frases feitas")],
        "**Objetivo:** reconhecer o recurso que estrutura o humor de uma crônica.\n\n**O que facilita:** o leitor percebe que o texto imita um término de namoro.\n\n**O que dificulta:** todas as alternativas descrevem algo presente no texto (primeira pessoa, ironia, quebra de expectativa); só C explica o fio condutor."
        + inep(17),
        "Peça que a turma escreva uma crônica curta tratando um objeto (fone de ouvido, carregador) como um ex-namorado, usando frases feitas.",
        "A dependência do celular (nomofobia) é tema de pesquisas e de leis que restringem o uso em escolas, como a lei federal de 2025 no Brasil.",
        recsp(17),
        fontes(17)),
    "18": mc(
        "Crônica de Martha Medeiros (*O Globo*, 2015), \"Enquanto isso, nos bastidores do universo\": você planeja morar fora, **mas** o universo prepara um amor que faz você criar raízes; você treina para a maratona, **mas** se machuca; vai sem ter o que dizer ao analista e faz a revelação mais bombástica; \"quando achou que estava bela, não arrasou corações. Quando saiu sem maquiagem, chamou a atenção\". Tese: a vida é \"à prova de planejamento\" e alguém troca nosso papel de última hora.\n\nA pergunta: que recurso recorrente sustenta essa tese?",
        "Cada exemplo opõe o que se esperava ao que aconteceu: planejar x amor inesperado; treinar x lesão; estar bela x não arrasar. São **construções de oposição, para enfatizar que as expectativas são afetadas pelo inesperado**. Resposta **D**.",
        {"A": "As estruturas se repetem, mas o texto não fala da velocidade das mudanças, e sim do imprevisto.",
         "B": "O \"você\" aproxima o leitor, mas os fatos não são apresentados como experiências da autora.",
         "C": "O presente é usado, mas para situações hipotéticas, não para \"reais possibilidades de concretização\"; o texto fala justamente do que não se concretiza.",
         "E": "As sequências são narrativas (acontecimentos), não descritivas."},
        "Conte quantas vezes aparece um \"mas\" ou uma ideia de \"esperava X, aconteceu Y\". Esse é o motor do texto.",
        recs(18, "D"),
        [cl(LP, ARG, "organização e progressão textual", "Construções de oposição (expectativa x realidade) em crônica argumentativa"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Exemplificação para sustentar uma tese")],
        "**Objetivo:** identificar a estratégia argumentativa recorrente de um texto.\n\n**O que facilita:** os contrastes são fáceis de ver.\n\n**O que dificulta:** B atrai pelo uso de \"você\"; é preciso perceber que a pergunta é sobre o recurso que sustenta a **tese**."
        + inep(18),
        "Peça que cada aluno escreva três frases no padrão \"Você planejou... mas...\" com situações da própria vida.",
        "A crônica segue um gênero muito lido em jornais e redes; Martha Medeiros é uma das cronistas mais compartilhadas do país.",
        recsp(18),
        fontes(18)),
    "19": mc(
        "Tirinha de A. Branco, \"Ideologia e internet\", em três quadros. 1) \"Nova ética\": \"Você não era blogueiro da oposição?\" \"Coerência é coisa de torcedor, eu sou profissional.\" 2) \"Novas oportunidades\": \"Meme eu cobro X, textão eu cobro Y.\" 3) \"Nova bolha\": \"Viu o preço da opinião na internet?\" \"Tá pela hora da morte.\"\n\nA pergunta: qual é a principal consequência criticada na tirinha?",
        "Nos três quadros, a opinião vira produto: o blogueiro muda de lado por dinheiro, há tabela de preço para meme e textão, e o \"preço da opinião\" sobe como numa bolha de mercado. A crítica é à **comercialização de pontos de vista**. Resposta **D**.",
        {"A": "Memes aparecem, mas como uma das mercadorias vendidas; a crítica não é à criação deles.",
         "B": "O blogueiro é personagem, mas não se critica o crescimento dos blogs.",
         "C": "Não há \"ideias cibernéticas\" dominando; o que domina é o dinheiro.",
         "E": "Não se fala de lojas virtuais; o que se vende é opinião."},
        "Procure as palavras ligadas a dinheiro em cada quadro: \"profissional\", \"cobro\", \"preço\".",
        recs(19),
        [cl(LP, DIG, "a função social das novas tecnologias", "Opinião paga na internet: crítica em tirinha"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Humor e crítica social em tirinha")],
        "**Objetivo:** identificar a crítica central de uma tirinha.\n\n**O que facilita:** os três quadros repetem a mesma ideia.\n\n**O que dificulta:** A e B usam palavras que aparecem nos quadros."
        + inep(19),
        "Discuta publicidade de influenciadores: como saber quando uma opinião foi paga? Mostre a regra de identificar publicidade (#publi).",
        "O Conar e órgãos de defesa do consumidor exigem que influenciadores identifiquem conteúdo pago; o tema ganhou regras novas nos últimos anos.",
        recsp(19),
        fontes(19)),
    "20": mc(
        "Trecho do conto \"Vó, a senhora é lésbica?\", de Natalia Borges Polesso (*Amora*): no almoço de família, o primo Joaquim pergunta à avó o que é lésbica. A narradora, Joana, fica muda: o primo sabia dela e podia contar a todos. \"Senti um calor letal [...] A vergonha estava na minha cara\". Ela pensa na naturalidade com que vive o namoro com Taís, na insegurança de contar à família, e lembra a boca da avó e a da tia Carolina se tocando, \"apesar de todos os impedimentos\". \"Eu quis saber mais [...] mas não consegui perguntar.\"\n\nA pergunta: em que se fundamenta a tensão da cena?",
        "A tensão vem do medo de que o segredo apareça diante de todos e da escolha de calar: Joana fica muda, não pergunta nada, e a família mantém o assunto escondido (inclusive a história da avó com a tia). É a tensão do **silêncio em nome do equilíbrio familiar**. Resposta **B**.",
        {"A": "Não há disputa de poder entre os personagens.",
         "C": "Há medo, mas ninguém faz ameaça de punição; o \"tiro\" é uma imagem do medo de ser exposta.",
         "D": "O conto sugere que a avó viveu algo parecido; a distância entre gerações não é o centro.",
         "E": "Não se fala de regras de conduta para homens e mulheres; o tema é a orientação sexual mantida em segredo."},
        "Note quantas vezes a narradora não fala: \"fiquei muda\", \"não consegui perguntar\". O que esse silêncio protege?",
        recs(20, "B"),
        [cl(LP, LIT, "produção literária e processo social", "Literatura contemporânea e diversidade sexual (Natalia Polesso)"),
         cl(LP, LIT, REP, "Tensão narrativa construída pelo silêncio")],
        "**Objetivo:** identificar a origem da tensão numa narrativa.\n\n**O que facilita:** o texto repete as ideias de silêncio e segredo.\n\n**O que dificulta:** C e D parecem plausíveis (medo; avó x neta). Foi uma das questões mais difíceis da prova, segundo os dados do INEP, talvez por o aluno esperar um conflito aberto."
        + inep(20),
        "Leia o conto completo com a turma (é curto) e discuta como o final muda a leitura do trecho.",
        "*Amora* ganhou o Prêmio Jabuti de 2016; o STF equiparou a homofobia ao crime de racismo em 2019.",
        recsp(20),
        fontes(20)),
    "21": mc(
        "Trecho do Hino Nacional (letra de Osório Duque Estrada): \"Ó Pátria amada, / Idolatrada, / Salve! Salve! [...] O lábaro que ostentas estrelado, / E diga o verde-louro dessa flâmula [...] Mas, se ergues da justiça a clava forte, / Verás que um filho teu não foge à luta\".\n\nA pergunta: por que o uso da norma-padrão no Hino Nacional se justifica?",
        "O hino é um símbolo oficial do país, cantado em cerimônias públicas. Gêneros solenes e oficiais pedem a norma-padrão e linguagem elevada. A justificativa é tratar-se de um **gênero solene de característica protocolar**. Resposta **B**.",
        {"A": "Reverência ao país pode ser expressa em linguagem informal (num samba, por exemplo); o que exige a norma-padrão é a solenidade do gênero.",
         "C": "A ausência de marcas orais é consequência da norma-padrão, não sua justificativa.",
         "D": "A letra é de 1909 e usa vocabulário rebuscado, mas não é de uma fase antiga da língua; e a pergunta é por que se usa a norma-padrão.",
         "E": "O respeito do povo vem do caráter oficial do hino, não justifica a escolha de linguagem."},
        "Em que situações se canta o hino? Formatura, jogo da seleção, cerimônia oficial. Que linguagem essas situações pedem?",
        recs(21, "A"),
        [cl(LP, ASP, REG, "Norma-padrão e gênero solene: o Hino Nacional"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Adequação da linguagem ao gênero protocolar")],
        "**Objetivo:** relacionar a escolha do registro linguístico ao gênero e à situação.\n\n**O que facilita:** todos conhecem o contexto do hino.\n\n**O que dificulta:** A e E falam de respeito e reverência, que parecem justificar a linguagem; é preciso pensar no gênero."
        + inep(21),
        "Faça a \"tradução\" de uma estrofe do hino para o português do dia a dia (lábaro = bandeira; clava = arma) e discuta por que a versão oficial não é escrita assim.",
        "A Lei 5.700/1971 regula o uso dos símbolos nacionais e a execução do hino; desde 2009 (Lei 12.031) as escolas de ensino fundamental devem executá-lo semanalmente.",
        recsp(21),
        fontes(21)),
    "22": mc(
        "Foto da fachada de um supermercado em Foz do Iguaçu (PR), cidade na fronteira com Argentina e Paraguai e com muitos imigrantes. A palavra aparece em seis línguas: \"Supermercado\", \"Supermarket\", \"Supermarkt\", \"Tienda\", em chinês e em árabe.\n\nA pergunta: o que essa fachada revela?",
        "Alguém decidiu quais línguas colocar na fachada para atender aos diferentes povos que vivem na cidade ou passam por ela. Escolher e organizar as línguas no espaço público é **planejamento linguístico no espaço urbano**. Resposta **B**.",
        {"A": "Nenhuma identidade é apagada; várias são mostradas lado a lado.",
         "C": "Placa escrita não tem a ver com tradição oral.",
         "D": "As línguas convivem na fachada; não há disputa.",
         "E": "A fachada é organizada e serve para comunicar; o enunciado não sugere poluição visual."},
        "Quem colocou essas seis línguas na fachada fez uma escolha. Escolha consciente sobre línguas = planejamento.",
        recs(22, "D"),
        [cl(LP, ASP, REG, "Paisagem linguística multilíngue numa cidade de fronteira"),
         cl(LP, "Funções da linguagem e comunicação (complemento)", "Linguagem verbal e não verbal", "Placa comercial como prática de linguagem")],
        "**Objetivo:** reconhecer o multilinguismo como resultado de decisões no espaço público.\n\n**O que facilita:** a foto mostra seis línguas organizadas.\n\n**O que dificulta:** a expressão \"planejamento linguístico\" é técnica; mas foi uma das questões mais fáceis da prova."
        + inep(22),
        "Peça que a turma fotografe placas e letreiros do bairro em outras línguas (inglês, espanhol, línguas indígenas) e discuta para quem foram feitos.",
        "Foz do Iguaçu tem grandes comunidades libanesa e chinesa; o Brasil recebe imigrantes de vários países, como venezuelanos e haitianos.",
        recsp(22),
        fontes(22)),
    "23": mc(
        "Trecho de *A estrela sobe* (1939), de Marques Rebelo. Leniza trabalha numa fábrica colando rótulos e embalando vidros; o trabalho é fastidioso, e as operárias conversam escondido do patrão. \"Nessas conversas intermináveis, de linguagem solta e assuntos crus, Leniza se completou\": as colegas foram \"mestras\", ela perdeu o tom ingênuo, ganhou um \"jogar de corpo que convida\", a voz ficou mais quente, a inteligência mais aguda.\n\nA pergunta: o romance espelha o Rio de Janeiro dos anos 1930. No fragmento, em que o narrador centra esse contexto?",
        "Leniza sai do espaço doméstico para o trabalho na fábrica, típico da cidade que se industrializava. Ali, na convivência com outras mulheres trabalhadoras, ela muda de comportamento, de voz e de modo de pensar. O fragmento mostra o **vínculo entre as transformações urbanas e os papéis femininos**. Resposta **E**.",
        {"A": "O narrador não julga a mulher que trabalha fora; descreve a transformação de Leniza.",
         "B": "As condições de trabalho aparecem (\"não era penoso\", \"fastidioso\"), mas o foco é a mudança de Leniza, e o texto não cita o Estado Novo.",
         "C": "As operárias são de grupos populares, mas o centro do trecho é a transformação da personagem feminina, não o protagonismo popular em geral.",
         "D": "Há \"linguagem solta e assuntos crus\", mas o texto não trata da inclusão de palavrões nos hábitos de linguagem."},
        "Compare Leniza no começo e no fim do trecho. O que mudou nela, e onde isso aconteceu?",
        recs(23, "C"),
        [cl(LP, LIT, SOC, "Romance urbano de 1930: a mulher operária no Rio de Janeiro"),
         cl(LP, LIT, "produção literária e processo social", "Marques Rebelo e a transformação dos papéis femininos")],
        "**Objetivo:** relacionar o fragmento ao contexto social de sua produção.\n\n**O que facilita:** o enunciado aponta o Rio dos anos 1930.\n\n**O que dificulta:** C é parcialmente verdadeira (as operárias são populares), mas não dá conta da mudança de Leniza, que é o foco."
        + inep(23),
        "Peça que a turma pesquise quando as mulheres conquistaram o voto no Brasil (1932) e relacione com a entrada delas nas fábricas e no comércio.",
        "A desigualdade salarial entre homens e mulheres segue em debate; a Lei 14.611/2023 trata da igualdade salarial no Brasil.",
        recsp(23),
        fontes(23)),
    "24": mc(
        "Resumo do artigo acadêmico \"A imagem da negra e do negro em produtos de beleza e a estética do racismo\": \"**Este artigo tem por finalidade** discutir a representação da população negra [...] **Evidencia-se** que a presença de estereótipos negativos nessas imagens dissemina um imaginário racista [...] **sugere-se** que o trabalho antirracismo [...] considere o uso de estratégias para uma 'descolonização estética'\".\n\nA pergunta: no resumo, como se estabelece a função referencial da linguagem?",
        "No gênero acadêmico, o autor some do texto para destacar o objeto de estudo: em vez de \"eu discuto\", \"este artigo tem por finalidade\"; em vez de \"eu mostro\", \"evidencia-se\"; \"sugere-se\". Essa **impessoalidade organiza a objetividade das informações**, marca da função referencial. Resposta **A**.",
        {"B": "\"Imaginário racista\" e \"estética do negro\" são escolhas de vocabulário do tema, mas não explicam a função referencial.",
         "C": "Metáfora é marca da função poética; e \"discurso midiático-publicitário\" não é metáfora.",
         "D": "Há nominalizações, mas elas não são o que garante a função referencial na estrutura do texto; e a questão dá como exemplo as marcas de impessoalidade em A.",
         "E": "Os adjetivos são do tema antirracista; não constroem a função referencial."},
        "Procure no texto se aparece \"eu\" ou \"nós\". Como o autor fala do próprio trabalho sem se mostrar?",
        recs(24, "E"),
        [cl(LP, FUN, "Funções da linguagem", "Função referencial e impessoalidade no resumo acadêmico"),
         cl(LP, ARG, "função sociocomunicativa do gênero", "Gênero resumo de artigo científico")],
        "**Objetivo:** reconhecer as marcas linguísticas da função referencial num gênero acadêmico.\n\n**O que facilita:** os exemplos de A são clássicos de impessoalidade.\n\n**O que dificulta:** o tema (racismo) leva alguns alunos a marcar E ou C, que falam do conteúdo ideológico; a questão é sobre a construção do texto."
        + inep(24),
        "Dê à turma um parágrafo em primeira pessoa (\"Eu pesquisei...\") e peça que reescrevam no padrão acadêmico impessoal.",
        "A representatividade negra na publicidade e nos cosméticos cresceu, mas pesquisas ainda apontam sub-representação e estereótipos.",
        recsp(24),
        fontes(24)),
    "25": mc(
        "Página da adaptação em quadrinhos de *Grande sertão: veredas* (Rodrigo Rosa, 2014). Riobaldo conta: chamaram-no por causa de um bezerro branco, \"erroso\", \"com máscara de cachorro\"; \"determinaram: era o demo\". Uma mão com revólver aparece sob a onomatopeia **PAM!** e o texto: \"Mataram. [...] Senhor tolere, isto é o sertão.\" As imagens são em preto e branco, com manchas escuras, contornos borrados e a figura distorcida do animal.\n\nA pergunta: como se caracteriza a inter-relação de linguagens na representação gráfica?",
        "O desenhista usa recursos das artes visuais (contraste forte de preto e branco, manchas, figura deformada do bezerro, onomatopeia gigante \"PAM!\") para aumentar o impacto do trecho: o medo do \"demo\" e a violência do tiro. As imagens **potencializam a dramaticidade do episódio com recursos das artes visuais**. Resposta **D**.",
        {"A": "A sequência segue a ordem da narrativa (chamaram, viram o bezerro, atiraram); não há quebra de linearidade.",
         "B": "A ilustração não é fiel ou realista; é expressiva e distorcida.",
         "C": "Há formas distorcidas, mas a relação com a \"tensão do romance\" como um todo não é o que a página mostra; o efeito é dramatizar este episódio.",
         "E": "A composição é desequilibrada de propósito, mas não para desconstruir a diagramação do texto literário."},
        "Olhe primeiro para o tamanho do \"PAM!\" e para as manchas pretas. Que sensação elas criam?",
        recs(25),
        [cl(LP, LIT, OUT, "Adaptação de Grande sertão: veredas para os quadrinhos"),
         cl(ART, ARV, "Artes Visuais", "Contraste, mancha e onomatopeia como recursos dramáticos")],
        "**Objetivo:** analisar a relação entre texto literário e linguagem visual numa adaptação.\n\n**O que facilita:** o impacto visual da página é evidente.\n\n**O que dificulta:** C e E usam termos técnicos de arte (desproporcionalidade, desequilíbrio) que descrevem traços reais da imagem."
        + inep(25),
        "Mostre a página e o trecho correspondente do romance; peça que a turma compare o que a imagem acrescenta e o que perde.",
        "Adaptações de clássicos brasileiros em quadrinhos e filmes (como o *Grande sertão* de 2024) aproximam novos leitores das obras.",
        recsp(25),
        fontes(25)),
}

salvar(PROVA, F)

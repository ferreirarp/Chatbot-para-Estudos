#!/usr/bin/env python3
"""ENEM 2016, 3ª aplicação (PPL), 1º dia (caderno 9, branco): fichas das questões 11 a 20 (Ciências Humanas)."""
from base import cl, salvar
from r2016rea_D1_comum import (DIV, FIL, FILC, GEO, GEOC, HIS, NAT, ORG, PROVA, SOC, SOCC, ficha)

F = {
    "11": ficha(
        11, "hidrelétricas no rio Nu, na China",
        "Reportagem de 2013: o governo chinês reavivou planos de construir **usinas hidrelétricas** no curso superior "
        "do **rio Nu**, em Yunnan, área de Patrimônio Mundial da Unesco, entre as mais diversas e frágeis do mundo. "
        "Críticos dizem que o projeto vai **remanejar minorias étnicas** e destruir áreas de desova de peixes ameaçados.\n\n"
        "A pergunta: essa interferência no meio físico é motivada por quê?",
        "Quem \"reavivou os planos\" foi o **governo chinês**. A China depende muito do carvão e investe em "
        "hidrelétricas para **diversificar sua matriz energética** e sustentar o crescimento industrial. Resposta **C**.",
        {"A": "O setor primário (agricultura, mineração) não é citado; o projeto é de geração de energia.",
         "B": "Não há pressão popular no texto; ao contrário, o projeto remove populações.",
         "D": "Hidrelétrica gera eletricidade; não é obra de abastecimento de água potável.",
         "E": "O agente é o Estado, e o texto mostra danos ambientais, não compromisso sustentável."},
        "Quem toma a decisão no texto? E para que serve uma usina hidrelétrica?",
        [cl(GEO, GEOC, "Fontes de energia e matriz energética", "Hidrelétricas na China"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo",
            "Impactos socioambientais de grandes barragens")],
        "identificar o agente e a motivação de uma grande obra hidrelétrica.",
        "o texto diz claramente que foi o governo chinês que reavivou os planos.",
        "B atrai porque hidreletricidade é chamada de energia \"limpa\"; mas o texto não fala em demanda da população.",
        "Compare o rio Nu com Belo Monte: energia para o país e impacto para populações locais.",
        "A China tem a maior capacidade hidrelétrica instalada do mundo, com a usina de Três Gargantas.",
        extra_prof=("usina_hidro",)),
    "12": ficha(
        12, "SNUC e a diversidade das unidades de conservação",
        "Texto sobre a **Lei do SNUC** (Sistema Nacional de Unidades de Conservação): ela nasce do conflito entre a "
        "**exploração ilimitada** dos recursos naturais e a **necessidade de manter as bases naturais** da vida e da "
        "própria economia.\n\n"
        "A pergunta: a diversidade de categorias de unidades de conservação revela um impasse porque o quê?",
        "A lei cria dois grandes grupos: **proteção integral** (parques, estações ecológicas, sem uso direto) e **uso "
        "sustentável** (reservas extrativistas, APAs, com exploração controlada). Essa variedade de categorias "
        "**amplia as possibilidades do termo desenvolvimento sustentável**: cada categoria admite um grau diferente "
        "de uso, e o impasse entre explorar e conservar fica dentro da própria lei. Resposta **B**.",
        {"A": "As unidades de uso sustentável permitem extrativismo, agricultura familiar etc., não só turismo.",
         "C": "Se todas as categorias reforçassem a preservação, não haveria impasse; a lei também permite uso.",
         "D": "Várias categorias admitem áreas privadas e gestão compartilhada; não há \"devolução\" ao poder público.",
         "E": "A lei não prioriza a criação de áreas no espaço rural; há unidades em todo tipo de área."},
        "Lembre dos dois grupos do SNUC: um proíbe o uso direto, o outro permite. O que isso faz com a ideia de "
        "\"sustentável\"?",
        [cl(GEO, NAT, "Origem e evolução do conceito de sustentabilidade", "SNUC: proteção integral e uso sustentável")],
        "relacionar as categorias do SNUC às diferentes leituras do desenvolvimento sustentável.",
        "o texto já apresenta o conflito entre explorar e conservar.",
        "C é a armadilha: parece óbvia para uma lei de conservação, mas não explica o impasse.",
        "Distribua as categorias do SNUC e peça que os alunos as ordenem da mais restritiva à mais permissiva.",
        "Propostas de redução ou recategorização de unidades de conservação na Amazônia reacendem esse mesmo impasse.",
        extra_prof=("snuc", "des_sust")),
    "13": ficha(
        13, "São Tomás de Aquino e a reabilitação de Aristóteles",
        "Texto de Danilo Marcondes: Santo Agostinho fez uma filosofia cristã inspirada em **Platão**; São Tomás "
        "**reabilitou Aristóteles**, até então visto **sob suspeita pela Igreja**, mostrando que era compatível com a "
        "doutrina cristã. Isso abriu caminho para o estudo de Aristóteles e para a **legitimação do interesse pelas "
        "ciências naturais**.\n\n"
        "A pergunta: por que a Igreja impediu por muito tempo a divulgação da obra aristotélica?",
        "Aristóteles parte da **observação da natureza** e explica o mundo por causas naturais (física, biologia). "
        "Essa **valorização da investigação** parecia ameaçar dogmas (por exemplo, a eternidade do mundo contra a "
        "criação). O texto liga Aristóteles ao \"interesse pelas ciências naturais\". Resposta **A**.",
        {"B": "Aristóteles não nega Deus; ele fala de um Primeiro Motor imóvel.",
         "C": "Aristóteles viveu no século IV a.C., antes do cristianismo; não poderia criticar a Igreja.",
         "D": "A obra de Aristóteles é grega, não ligada a religiões orientais.",
         "E": "A política de Aristóteles não é antirreligiosa."},
        "Que interesse, segundo o texto, a leitura de Aristóteles legitimou?",
        [cl(FIL, FILC, "Filosofia medieval", "Tomás de Aquino e Aristóteles"),
         cl(FIL, FILC, "Filosofia da ciência", "Fé e razão na escolástica")],
        "relacionar a desconfiança da Igreja à orientação empírica e naturalista de Aristóteles.",
        "a última frase do texto fala do interesse pelas ciências naturais.",
        "C exige lembrar a cronologia: Aristóteles é muito anterior à Igreja.",
        "Compare a caverna de Platão (o verdadeiro está fora do sensível) com Aristóteles, que estuda o próprio mundo sensível.",
        "A relação entre ciência e fé continua em debate, por exemplo nas discussões sobre o ensino da evolução."),
    "14": ficha(
        14, "Rawls sobre Hobbes e o estado de natureza",
        "Texto de John Rawls sobre **Hobbes**: o argumento não supõe que todos sejam movidos por orgulho e vaidade; o "
        "que o torna assustador é que **pessoas normais, até as mais agradáveis**, podem ser lançadas numa situação "
        "que **resvalará num estado de guerra**.\n\n"
        "A pergunta: que concepção de filosofia política o texto apresenta?",
        "Em Hobbes, sem um poder comum, os homens vivem no **estado de natureza**: todos são iguais, desconfiam uns "
        "dos outros e caem na \"guerra de todos contra todos\". É essa situação que o texto descreve. Resposta **C**.",
        {"A": "Alienação ideológica é conceito do marxismo, não de Hobbes.",
         "B": "\"Microfísica do poder\" é expressão de Michel Foucault (século XX).",
         "D": "O contrato social é a **saída** do estado de natureza; o texto descreve a situação anterior, a guerra.",
         "E": "\"Vontade geral\" é conceito de Rousseau."},
        "O texto descreve a solução (o pacto) ou o problema (a guerra)?",
        [cl(FIL, FILC, "Filosofia política", "Hobbes: estado de natureza"),
         cl(FIL, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX "
            "e XX", "Contratualismo")],
        "identificar o conceito hobbesiano de estado de natureza.",
        "a expressão \"estado de guerra\".",
        "D é a armadilha: contrato social também é de Hobbes, mas é a solução, não o cenário descrito.",
        "Monte uma tabela com Hobbes, Locke e Rousseau: estado de natureza, contrato e governo de cada um.",
        "Situações de colapso da ordem pública (greves de polícia, desastres) costumam ser lidas à luz de Hobbes."),
    "15": ficha(
        15, "Mafalda e o inquilino da consciência",
        "Tirinha da **Mafalda** (Quino): ela entrega o troco à mãe e conta que pensou em ficar com ele para comprar "
        "bala, \"mas não consegui\", tudo por causa do \"maldito **inquilino**\" que começou a dizer que isso é muito "
        "feio, que não se faz. A mãe pergunta: \"Que inquilino?\". Mafalda responde: \"Esse que a gente tem **aqui "
        "dentro**\".\n\n"
        "A pergunta: quem é o inquilino?",
        "O \"inquilino\" mora dentro de Mafalda e diz o que é certo e errado, mesmo sem ninguém olhando. É a "
        "**consciência da obrigação moral**. Resposta **C**.",
        {"A": "Ninguém olhou Mafalda com reprovação; a voz vinha de dentro dela.",
         "B": "Ninguém a obrigou: a mãe nem sabia do plano.",
         "D": "É uma metáfora; não há outra pessoa morando na casa.",
         "E": "Mafalda não fala de medo de castigo, e sim de \"feio\", \"não se faz\"."},
        "Onde mora o inquilino, segundo Mafalda? E o que ele diz a ela?",
        [cl(FIL, FILC, "Ética e moral", "Consciência moral")],
        "reconhecer a consciência moral como instância interna que julga as próprias ações.",
        "\"aqui dentro\" e \"não se faz\".",
        "E atrai quem confunde moral com medo da punição; a tirinha separa as duas coisas.",
        "Discuta: você agiria do mesmo jeito se ninguém pudesse descobrir? (O anel de Giges, de Platão.)",
        "Debates sobre \"cola\" e uso de inteligência artificial em trabalhos escolares retomam a mesma pergunta."),
    "16": ficha(
        16, "Renascença Clube e a afirmação social de negros",
        "Texto \"Flor da negritude\": o **Renascença Clube**, no subúrbio carioca de Lins de Vasconcelos, foi "
        "fundado no início dos anos 1950 por **29 sócios, todos negros**. Buscava criar um espaço em que filhos de "
        "famílias negras bem-sucedidas encontrassem pessoas do mesmo nível social e cultural, para amizade ou "
        "casamento; trajes formais, sedas, luvas e chapéus.\n\n"
        "A pergunta: o que a fundação do clube demonstra?",
        "Negros de classe média eram barrados ou discriminados nos clubes da elite branca. Criar um clube próprio, "
        "elegante, foi uma forma de **afirmação social** e de convivência **livre do preconceito**. Resposta **C**.",
        {"A": "Não há \"inexperiência\": criar o próprio clube foi resposta à exclusão, não imitação ingênua.",
         "B": "O clube é reação ao racismo, que contradiz o mito da democracia racial; não é ignorância dele.",
         "D": "Se essa elite fosse imune ao preconceito, não precisaria de um espaço próprio.",
         "E": "\"Racismo invertido\" é um conceito equivocado; o texto não fala em barrar brancos."},
        "Por que um grupo de negros bem-sucedidos precisaria fundar seu próprio clube nos anos 1950?",
        [cl(SOC, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira",
            "Associativismo negro no pós-abolição"),
         cl(SOC, SOCC, "Relações étnico-raciais", "Mito da democracia racial")],
        "interpretar o associativismo negro como resposta ao preconceito racial.",
        "a ideia de encontrar pessoas \"do mesmo nível social e cultural\".",
        "D e E distorcem a situação: uma nega o preconceito, a outra o inverte.",
        "Pesquise com a turma clubes e associações negras da sua cidade (clubes sociais, escolas de samba, irmandades).",
        "O Renascença Clube ainda existe no Andaraí (Rio) e é conhecido pelo samba e pelos bailes black."),
    "17": ficha(
        17, "Castoriadis e a dimensão simbólica da sociedade",
        "Texto de Cornelius Castoriadis: uma fábrica em que os operários fossem **simples peças de máquina**, "
        "executando cegamente ordens, **pararia em quinze minutos**. O capitalismo só funciona com a contribuição da "
        "**atividade propriamente humana** dos subjugados, que ele ao mesmo tempo tenta reduzir e desumanizar.\n\n"
        "A pergunta: em que consiste a dimensão simbólica da sociedade?",
        "A \"atividade propriamente humana\" é criar **significações e valores**: o trabalhador dá sentido ao que faz, "
        "improvisa, interpreta. Para Castoriadis, a sociedade se institui por um **imaginário** que dá ao mundo um "
        "sentido que vai além da concretude material. Resposta **A**.",
        {"B": "O simbólico não é mero jogo sem efeito; para Castoriadis ele institui a sociedade e pode transformá-la.",
         "C": "\"Interesse mútuo\" é uma relação utilitária, não a criação de sentido.",
         "D": "Persuasão sem compromisso com a verdade descreve a retórica sofista, não o simbólico.",
         "E": "Caridade é uma prática específica; não define a dimensão simbólica."},
        "O que um ser humano faz que uma peça de máquina não faz?",
        [cl(SOC, SOCC, "Trabalho e sociedade", "Castoriadis: imaginário social"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Dimensão simbólica da vida social")],
        "reconhecer a dimensão simbólica (produção de significados) da vida social.",
        "o contraste entre \"peças de máquinas\" e \"atividade propriamente humana\".",
        "o texto é abstrato e a pergunta pede um conceito que ele só sugere; C parece concreta e atrai.",
        "Use a \"operação padrão\" (trabalhar seguindo só o regulamento) como exemplo de como o trabalho depende da iniciativa humana.",
        "A automação e a inteligência artificial reacendem a pergunta sobre o que só o trabalho humano faz."),
    "18": ficha(
        18, "justiça e pluralidade segundo Lyotard",
        "Texto de Kátia Chediak sobre Lyotard: ao pensar a **justiça**, associamos logo equilíbrio, igualdade e "
        "distribuição equitativa, mas as dificuldades aparecem, porque a sociedade é **heterogênea**: muitas culturas "
        "coexistem e surgem diferentes modos de vida e **valores** dentro de uma mesma sociedade.\n\n"
        "A pergunta: como a autora relaciona justiça e pluralidade?",
        "Se há muitas culturas e valores, fica difícil ter um **critério único** de justiça. A pluralidade torna a "
        "justiça **mais complexa e distante de um parâmetro geral**. Resposta **B**.",
        {"A": "O texto diz que a justiça fica mais difícil, não que é impedida de atuar a favor da diversidade.",
         "C": "Princípios fixos e incondicionais são justamente o que a pluralidade põe em dúvida.",
         "D": "Tornar um valor absoluto em todas as sociedades contraria a ideia de pluralidade.",
         "E": "O texto não associa justiça a dominação e controle."},
        "Depois de citar igualdade e equilíbrio, o texto diz que \"logo as dificuldades se mostram\". Por quê?",
        [cl(FIL, FILC, "Filosofia contemporânea", "Lyotard e a pluralidade"),
         cl(FIL, FILC, "Ética e moral", "Justiça numa sociedade plural")],
        "relacionar pluralidade cultural à dificuldade de um critério universal de justiça.",
        "a expressão \"logo as dificuldades se mostram\".",
        "A usa as palavras do texto (complexidade, diversidade) mas tira uma conclusão exagerada (\"impede\").",
        "Debata um caso concreto (uso de símbolos religiosos na escola) e veja como valores diferentes levam a ideias diferentes de justo.",
        "Debates sobre cotas, ações afirmativas e direitos de minorias mostram a dificuldade de um parâmetro único de justiça."),
    "19": ficha(
        19, "renaturalização de rios e gestão por bacias hidrográficas",
        "Texto do blog SOS Rios do Brasil: a **renaturalização de rios e córregos** já é realidade na Europa, no "
        "Japão, na Coreia do Sul e nos EUA; no Brasil as iniciativas ainda são tímidas.\n\n"
        "A pergunta: que unidade territorial a legislação brasileira estabeleceu para a gestão da água?",
        "A **Lei das Águas** (Lei 9.433/1997, Política Nacional de Recursos Hídricos) define a **bacia "
        "hidrográfica** como unidade territorial de planejamento e gestão, com comitês de bacia. Resposta **D**.",
        {"A": "Biomas são grandes conjuntos de vegetação e clima; não são unidade de gestão da água.",
         "B": "Reservas ecológicas são áreas protegidas, não a base da gestão hídrica.",
         "C": "Unidades de relevo não coincidem com o caminho da água.",
         "E": "APAs são categoria do SNUC; a gestão da água se faz por bacia."},
        "Um rio não respeita limites de município ou de estado. Qual recorte segue o caminho da água?",
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Lei das Águas e gestão por bacia hidrográfica")],
        "conhecer a bacia hidrográfica como unidade de gestão da Política Nacional de Recursos Hídricos.",
        "a bacia é a área drenada por um rio, o recorte natural para cuidar dele.",
        "E pode atrair por ser também um instrumento ambiental, mas é de outra lei (SNUC).",
        "Peça aos alunos que descubram em que bacia hidrográfica fica a escola e qual o comitê de bacia responsável.",
        "Projetos de renaturalização e de rios urbanos a céu aberto vêm sendo discutidos em cidades como São Paulo.",
        extra_prof=("mata_ciliar",)),
    "20": ficha(
        20, "Parangolé de Hélio Oiticica",
        "Foto de um **Parangolé**, de Hélio Oiticica: um homem negro, num morro do Rio de Janeiro, veste uma capa de "
        "tecido e juta com a frase \"**incorporo a revolta**\". Inspirada em fantasias de Carnaval, a obra se opunha à "
        "concepção de patrimônio vigente nas décadas de 1960 e 1970.\n\n"
        "A pergunta: em que medida ela se opunha a essa concepção?",
        "O patrimônio oficial valorizava obras duráveis, guardadas em museus. O Parangolé é **efêmero** (só existe "
        "quando alguém o veste e dança), vem da **cultura popular** (samba, Mangueira, Carnaval) e traz uma frase de "
        "**protesto** em plena ditadura. Resposta **A**.",
        {"B": "A obra vem do samba e do Carnaval do morro, não de símbolos ameríndios; e foi feita para o corpo em "
              "movimento, não para exposição.",
         "C": "O Parangolé não é produto de galeria; é uma obra para vestir e dançar.",
         "D": "A ideia de \"identidade brasileira\" baseada na arte popular era justamente a concepção oficial de "
              "patrimônio que a obra contestava.",
         "E": "A obra ia contra as exigências dos museus, não as atendia."},
        "O que o Parangolé tem de diferente de uma estátua de museu? Leia a frase na capa.",
        [cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social",
            "Tropicália e arte de vanguarda nos anos 1960"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Arte efêmera e patrimônio")],
        "relacionar a arte de Oiticica à contestação política e à crítica da noção tradicional de patrimônio.",
        "a frase \"incorporo a revolta\" escrita na capa.",
        "D é a armadilha: Oiticica usa a arte popular, mas contra a ideia oficial de identidade nacional, não a favor dela.",
        "Faça parangolés com tecidos velhos e peça aos alunos que escrevam uma frase de protesto atual.",
        "Obras participativas e performances seguem desafiando museus a guardar o que é efêmero."),
}

salvar(PROVA, F)

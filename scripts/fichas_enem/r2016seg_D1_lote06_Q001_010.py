#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 1º dia (caderno 2, amarelo): fichas das questões 1 a 10 (Ciências Humanas).

Feito em 01/01/2027. Imagens abertas: Q1 (foto da greve), Q6 (os cinco mapas) e Q9 (charge).
Letras lidas no texto das páginas do Descomplica nesta data: as 10 iguais ao gabarito do banco.
Fontes dos fatos que não estão na questão: só páginas abertas e lidas (dicionário EXTRAS abaixo).
Campo `enunciado` no formato novo ("Entendendo a pergunta", regra de 01/01/2027).
"""
from base import cl, mc, novo, salvar
from r2016seg_D1_comum import DESC_IDX, PROVA, fontes, prof, recs, recsp, registrar, topico

for _k, _slug in (
        ("1", "para-alem-de-objetivos-especificos-muitos-movimentos-sociais-interferem-no-contexto-sociopolitico"),
        ("2", "caracteristica-fundamental-e-que-ele-nao-e-mais-somente-um-agricultor-ou-um-pecuarista"),
        ("3", "o-trecho-da-obra-de-sofocles-que-expressa-o-nucleo-da-tragedia-grega-revela-oa"),
        ("4", "imagem-da-relacao-patrao-empregado-geralmente-veiculada-pelas-classes-dominantes-brasileiras"),
        ("5", "diante-dos-fatos-e-da-analise-apresentados-politica-economica-e-demanda-popular-correlacionada"),
        ("6", "em-1967-o-geografo-brasileiro-pedro-pinchas-geiger-propos-uma-divisao-regional-pais-em-regioes"),
        ("7", "lei-das-doze-tabuas-de-meados-seculo-v-c-fixou-por-escrito-um-velho-direito-costumeiro"),
        ("8", "os-androginos-tentaram-escalar-o-ceu-para-combater-os-deuses-no-entanto-os-deuses-em-um-primeiro"),
        ("9", "charge-faz-alusao-intensa-rivalidade-entre-duas-maiores-potencias-seculo-xx"),
        ("10", "nos-textos-sao-apresentados-aspectos-processo-de-ocupacao-de-um-bioma-brasileiro")):
    registrar(_k, _slug)

W = "https://pt.wikipedia.org/wiki/"
EXTRAS = {
    "sind": ("Sindicalização no Brasil (Fundação Leonel Brizola - Alberto Pasqualini)",
             "https://flb-ap.org.br/trabalhismo/sindicalizacao", "artigo"),
    "geia": ("Grupo Executivo da Indústria Automobilística (Wikipédia)",
             W + "Grupo_Executivo_da_Ind%C3%BAstria_Automobil%C3%ADstica", "wikipedia"),
    "jt": ("História da Justiça do Trabalho no Brasil (TRT da 18ª Região)",
           "https://trt18.jus.br/portal/institucional/memoria/historia/historia-jt", "artigo"),
    "sub": ("Subdivisões do Brasil (Wikipédia)", W + "Subdivis%C3%B5es_do_Brasil", "wikipedia"),
    "xii": ("Lei das Doze Tábuas (Wikipédia)", W + "Lei_das_Doze_T%C3%A1buas", "wikipedia"),
    "plebe": ("República Romana: instituições, conflito das ordens e conquista (Digital Title Trace)",
              "https://digitaltitletrace.com/periodo/republica", "artigo"),
    "gm": ("General Motors comemora 100 anos no Brasil (AutoData)",
           "https://autodata.com.br/noticias/2025/01/24/general-motors-comemora-100-anos-no-brasil/83223", "artigo"),
    "andro": ("Andrógino (mitologia) (Wikipédia)", W + "Andr%C3%B3gino_(mitologia)", "wikipedia"),
    "cuba": ("Crise dos mísseis de Cuba (Wikipédia)", W + "Crise_dos_M%C3%ADsseis_de_Cuba", "wikipedia"),
    "seis": ("Guerra dos Seis Dias (Wikipédia)", W + "Guerra_de_1967", "wikipedia"),
    "afg": ("Guerra do Afeganistão, 1979-1989 (Wikipédia)",
            W + "Guerra_do_Afeganist%C3%A3o_(1979%E2%80%931989)", "wikipedia"),
    "cal": ("Efeito da calagem na produção de arroz, feijão, milho e soja em solo de cerrado (artigo científico)",
            "https://doi.org/10.1590/s0100-204x2001001100013", "artigo"),
}
for _ch, (_t, _u, _tp) in EXTRAS.items():
    novo(_ch, _t, _u, _tp)

FOR = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
EST = "Características e transformações das estruturas produtivas"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
FILO, SOCC = "Filosofia: períodos e temas (complemento)", "Sociologia: conceitos e temas (complemento)"
GEOC, HISC = "Geografia: conceitos e população (complemento)", "História: períodos e historiografia (complemento)"


def c(disciplina, conteudo, prefixo, sub):
    return cl(disciplina, conteudo, topico("CH", prefixo), sub)


F = {}


def q(k, enun, correta, dist, dica, classif, objetivo, facilita, dificulta, argumento, sala, atual, extras=()):
    """Monta a ficha da questão k; extras: chaves de EXTRAS usadas nos textos."""
    urls = tuple(EXTRAS[x][1] for x in extras)
    F[k] = mc(enun, correta, dist, dica, recs(k), classif,
              prof(k, objetivo, facilita, dificulta, argumento),
              sala, atual, recsp(k, *extras) if extras else recsp(k), fontes(k) + urls)
    F[k]["pesquisado_em"] = "2027-01-01"


q("1",
  "Pede-se para que as greves de 1979 **contribuíram**, além das reivindicações dos próprios operários. A palavra-chave é \"ultrapassam\": procure um efeito que vai além do salário e atinge a política do país inteiro naquele momento.",
  "Em 1979 o Brasil vivia sob a ditadura militar. Uma greve com multidões, como a da foto, cobrava aumento salarial, mas também desafiava o controle do regime sobre os trabalhadores e abria espaço para a participação política. Por isso essas mobilizações ajudaram o **processo de redemocratização**. Resposta **E**.",
  {"A": "O cartaz mostra trabalhadores exigindo reajuste; a greve não criou políticas que garantissem estabilidade econômica, e nem o texto nem a foto falam disso.",
   "B": "Montadoras estrangeiras já estavam no país muito antes dessas greves: a GM, por exemplo, iniciou a montagem no Brasil em 1925, e a indústria automobilística cresceu com o Plano de Metas, nos anos 1950.",
   "C": "Os sindicatos não precisavam ser legalizados em 1979: a lei os regulava desde muito antes, com destaque para o decreto de 1931.",
   "D": "Os cartazes pedem salário e o fim da exploração, ou seja, direitos ligados ao trabalho, e não programas de assistência do governo."},
  "Que regime governava o Brasil em 1979? O que uma greve enorme significa nesse contexto?",
  [c("História", FOR, "A luta pela conquista de direitos", "Greves operárias de 1979"),
   c("História", HISC, "Ditadura militar", "Redemocratização")],
  "relacionar um movimento social a uma mudança política mais ampla.",
  "o enunciado avisa que o efeito procurado vai além das dimensões imediatas e dá o ano.",
  "C atrai quem associa greve diretamente a sindicato, sem lembrar que os sindicatos já existiam legalmente.",
  "A H13 pede analisar a atuação de movimentos sociais em mudanças nas disputas pelo poder; aqui o passo decisivo é ligar a greve de 1979 ao enfraquecimento do regime.",
  "Comparem os dois cartazes da foto: um fala da greve, outro da exploração. Peçam que a turma separe o objetivo imediato do efeito político.",
  "O direito de greve e a liberdade sindical continuam em debate quando categorias param por salário e condições de trabalho.",
  ("sind", "geia", "gm"))

q("2",
  "Pede-se **o nome** da forma de trabalho descrita, em que a mesma pessoa rural exerce atividades agrícolas e não agrícolas. O próprio nome indica a ideia central: repare que o texto insiste em **várias** atividades combinadas pelo mesmo trabalhador.",
  "O texto diz que o trabalhador rural **combina** agricultura ou pecuária com atividades não agrícolas, como turismo, lazer e prestação de serviços. Essa combinação de várias atividades pela mesma pessoa ou família chama-se **pluriatividade**. Resposta **B**.",
  {"A": "Terceirização é uma empresa contratar outra para executar parte do trabalho; o texto trata de um trabalhador que acumula atividades.",
   "C": "Agronegócio é a cadeia de negócios ligada à produção agropecuária (insumos, produção, indústria, venda); não descreve o trabalho fora da agropecuária.",
   "D": "Cooperativismo é a união de pessoas em cooperativas para produzir ou vender juntas; o texto não fala de cooperativa.",
   "E": "Associativismo é a organização em associações para defender interesses comuns; o texto não descreve nenhum grupo organizado."},
  "O que a palavra \"pluri\" quer dizer?",
  [c("Geografia", EST, "Produção e transformação dos espaços agrários", "Pluriatividade no campo")],
  "reconhecer o conceito de pluriatividade a partir da sua descrição.",
  "o texto define o fenômeno com exemplos claros, e o prefixo da alternativa certa ajuda.",
  "terceirização e agronegócio são palavras familiares quando se fala de campo e serviços.",
  "A H19 pede reconhecer transformações que determinam formas de uso do espaço rural; aqui o passo decisivo é perceber que o rural passou a abrigar também atividades não agrícolas.",
  "Peçam exemplos locais de famílias rurais que também trabalham com turismo, artesanato ou serviços.",
  "Turismo rural e venda direta pela internet são exemplos de atividades que se somam à produção no campo.")

q("3",
  "Pede-se **o que a cena revela** sobre o sentido da tragédia grega. Repare na ordem dos fatos: houve um aviso dos deuses, uma tentativa de evitar o pior e, no fim, a descoberta de Édipo sobre quem ele é.",
  "Um oráculo anunciou que a criança mataria o pai. A mãe mandou matá-la, mas o servidor teve piedade e a entregou a outro homem. Mesmo assim, Édipo descobre que matou quem não deveria e se casou com quem não deveria. A tentativa de fugir falhou: **o destino determinado pelos deuses se cumpriu**. Resposta **E**.",
  {"A": "O trecho não fala de condenação de todos os homens nem de punição eterna: trata do caso de Édipo, que agiu sem saber quem eram os pais.",
   "B": "Não há Estado, tribunal nem pena de prisão no diálogo; o sofrimento vem da descoberta de Édipo.",
   "C": "Édipo de fato investiga, mas o que a cena mostra é a confirmação de um oráculo; a pergunta é o que está no núcleo da tragédia, e não o método da investigação.",
   "D": "Deuses com forma e comportamento humanos é o que significa antropomorfismo; o trecho não descreve os deuses nem os mostra imitando os homens."},
  "Alguém conseguiu impedir o que o oráculo anunciou?",
  [c("História", HISC, "Grécia e Roma antigas", "Tragédia grega e destino")],
  "interpretar um texto teatral antigo como fonte sobre a visão de mundo grega.",
  "o diálogo nomeia o oráculo e mostra que a profecia se cumpriu.",
  "C pode atrair porque Édipo faz muitas perguntas para descobrir a verdade.",
  "A H1 pede interpretar historicamente fontes documentais sobre a cultura; aqui o passo decisivo é ler a cena como expressão da crença grega no destino.",
  "Reconstruam com a turma a sequência oráculo, fuga, descoberta, e discutam onde cada personagem tentou mudar o rumo.",
  "Histórias de profecias que se cumprem justamente pela tentativa de evitá-las continuam em filmes e séries.")

q("4",
  "Pede-se **para que servia** apresentar o patrão como um pai para o trabalhador. \"Veiculada pelas classes dominantes\" significa divulgada por quem mandava: pense no que essa imagem escondia e a quem ela favorecia.",
  "Entre pai e filho esperam-se conselho, obediência e respeito, não disputa por direitos. Ao comparar o emprego à família, os patrões disfarçavam que a relação era **desigual** e que os interesses podiam se chocar. A imagem servia para **esvaziar o conflito**. Resposta **A**.",
  {"B": "Na República Velha não havia Justiça do Trabalho para ser lenta: ela só foi instalada em 1941, no governo Vargas.",
   "C": "A imagem faz o contrário: mistura o espaço da família (privado) com o do trabalho, ao chamar o patrão de \"juiz doméstico\".",
   "D": "As leis trabalhistas eram então poucas, e a consolidação delas (CLT) é de 1943; o texto fala de uma imagem moral, não de como burlar leis.",
   "E": "O texto não trata de dinheiro nem de indenização aos antigos senhores; trata de como o trabalhador deveria se comportar."},
  "Um filho costuma fazer greve contra o pai? O que ganha o patrão com essa comparação?",
  [c("História", HISC, "Brasil República", "Relações de trabalho na República Velha"),
   c("Sociologia", SOCC, "Trabalho e sociedade", "Paternalismo nas relações de trabalho")],
  "analisar como um discurso encobre uma relação de poder desigual.",
  "o texto explica a imagem e o que se esperava em troca: dedicação e respeito.",
  "B e D citam direitos trabalhistas que o aluno associa ao trabalho, mas que são posteriores ou eram raros no período.",
  "A H15 pede avaliar criticamente conflitos sociais na história; aqui o passo decisivo é perceber que a comparação com a família serve para ocultar o conflito entre patrão e empregado.",
  "Peçam exemplos atuais de frases como \"aqui somos uma família\" e discutam o que elas podem encobrir.",
  "O discurso da empresa como família ainda aparece em ambientes de trabalho e é discutido quando se fala de limites e direitos.",
  ("jt", "sind"))

q("5",
  "Pede-se um **par**: primeiro, o que a política de austeridade defende; depois, o que os manifestantes querem. \"Respectivamente\" indica essa ordem. Use o Texto II para saber quem ganha e quem paga a conta.",
  "O Texto II diz que a austeridade diminui os prejuízos do capital financeiro e passa o ônus aos trabalhadores: é a **defesa dos interesses do capital**. A multidão protesta contra cortes de gastos públicos, ou seja, quer a **manutenção de direitos sociais**. Resposta **D**.",
  {"A": "Os textos falam de cortes e de quem paga a conta, e não de controle de dívida interna; os manifestantes não pedem regras dos patrões.",
   "B": "A austeridade descrita protege o capital financeiro, o que não é afrouxar a economia de mercado, e o protesto é contra cortes.",
   "C": "Austeridade é corte de gastos, o oposto de um plano desenvolvimentista (de investimento para fazer a economia crescer); e o protesto não defende ideias neoliberais.",
   "E": "Nenhum dos textos fala em mudar o sistema produtivo nem em acesso ao emprego como pauta da manifestação."},
  "Quem é protegido pela política e o que a multidão teme perder?",
  [c("História", FOR, "Conflitos político-culturais pós-Guerra Fria", "Austeridade e protestos na Grécia"),
   c("Sociologia", SOCC, "Movimentos sociais", "Protesto contra cortes de gastos")],
  "relacionar uma política econômica à reação social que ela provoca.",
  "o Texto II explica quem ganha e quem perde com a austeridade.",
  "as alternativas têm duas partes, e é preciso que ambas estejam certas.",
  "A H22 pede analisar lutas sociais ligadas a mudanças nas políticas públicas; aqui o passo decisivo é ligar os cortes aprovados no parlamento ao protesto por direitos.",
  "Montem um quadro com duas colunas, \"quem ganha\" e \"quem paga\", a partir dos dois textos.",
  "Cortes de gastos públicos seguem gerando debate e protestos em diferentes países.")

q("6",
  "Pede-se **reconhecer o mapa** dos complexos regionais, proposta diferente da divisão oficial. Dois detalhes do texto ajudam: o critério é a formação histórica e a industrialização, e não apenas os limites dos estados.",
  "A proposta de Geiger tem **três** grandes complexos: Amazônia, Nordeste e Centro-Sul, e seus limites podem cortar estados. O único mapa dividido em três grandes áreas desse tipo é o da alternativa **B**.",
  {"A": "Mostra cinco áreas, como as cinco grandes regiões do IBGE (Norte, Nordeste, Centro-Oeste, Sudeste e Sul).",
   "C": "Tem muitas áreas, com contornos irregulares; não corresponde a uma divisão em três grandes complexos.",
   "D": "Mostra uma faixa junto ao litoral e manchas menores no interior, um desenho diferente dos três complexos.",
   "E": "Mostra as divisas dos estados e o Distrito Federal: é o mapa político, que não agrupa o país em complexos."},
  "Quantos complexos regionais há na proposta de Geiger?",
  [c("Geografia", FOR, "Formação territorial brasileira", "Regiões geoeconômicas de Geiger"),
   c("Geografia", GEOC, "Conceitos geográficos", "Critérios de regionalização")],
  "identificar em mapas a regionalização geoeconômica do Brasil.",
  "os mapas diferem muito no número de áreas.",
  "o mapa das cinco regiões do IBGE (A) é o mais conhecido e atrai quem não distingue as duas propostas.",
  "A H6 pede interpretar representações cartográficas; aqui o passo decisivo é comparar o número e o traçado das áreas com o critério do texto.",
  "Sobreponham os mapas A e B e vejam quais estados são cortados pela divisão em complexos.",
  "Diferentes regionalizações são usadas conforme o objetivo: planejamento, estatística ou ensino.",
  ("sub",))

q("7",
  "Pede-se o que a lei **escrita** passou a permitir aos plebeus. O trecho mostra regras duras contra devedores; então o ganho não está no conteúdo dessas regras, mas no fato de elas terem sido fixadas por escrito.",
  "Antes, o direito era de costume e os plebeus ficavam à mercê da interpretação dos patrícios. Com a lei escrita, eles podiam **conhecer as regras** e, a partir delas, **reivindicar mudanças**. Resposta **E**.",
  {"A": "O trecho trata de dívidas não pagas, e não de terras; a Lei das Doze Tábuas não mudou a estrutura agrária.",
   "B": "A lei permitia vender como escravo o devedor, e os plebeus eram justamente os ameaçados pela escravidão por dívidas.",
   "C": "É o contrário: a Lei das Doze Tábuas proibia o casamento entre patrícios e plebeus, proibição revogada depois pela Lei Canuleia.",
   "D": "O acesso dos plebeus a cargos como o de cônsul veio por leis posteriores, como a Licínia Sêxtia, e não por este código."},
  "Qual é a vantagem de uma regra escrita em relação a uma regra que só alguns conhecem?",
  [c("História", FOR, "Cidadania e democracia na Antiguidade", "Lutas plebeias e lei escrita"),
   c("História", HISC, "Grécia e Roma antigas", "Lei das Doze Tábuas")],
  "compreender a importância da lei escrita nas lutas sociais da Roma Antiga.",
  "o texto informa que o código fixou por escrito um direito que era costume.",
  "C e D são conquistas plebeias verdadeiras, mas vieram depois e por outras leis.",
  "A H22 pede analisar lutas sociais e mudanças nas legislações; aqui o passo decisivo é ver o registro escrito como ponto de partida para novas reivindicações.",
  "Perguntem por que faz diferença um regulamento escolar estar publicado e não depender da memória de quem manda.",
  "O acesso de todos ao texto das leis continua sendo condição para cobrar direitos.",
  ("xii", "plebe"))

q("8",
  "Pede-se **a ideia** que a alegoria (uma história que representa um conceito) quer transmitir. Acompanhe o que acontece depois do castigo: o que cada metade sente e o que passa a procurar.",
  "Divididos, os seres passam a sentir **saudade** da metade perdida e tentam unir-se de novo. O desejo nasce de algo que **falta**. No diálogo, esse discurso é do personagem Aristófanes e explica o amor: uma carência que faz parte do ser humano. Resposta **D**.",
  {"A": "O trecho não fala de um bem supremo como objetivo da vida; fala da busca pela metade separada.",
   "B": "As metades se abraçam para voltar a ser um só, e não para obter prazer permanente; o texto fala de saudade.",
   "C": "O mundo das ideias é um tema de Platão, mas este trecho não o menciona: o desejo é por outra metade, não por um ideal inteligível.",
   "E": "Nada no trecho trata de conhecer a si mesmo ou de chegar à verdade."},
  "O que as metades buscam, e por quê?",
  [c("Filosofia", FILO, "Filosofia antiga", "Amor como falta em O banquete")],
  "interpretar uma alegoria filosófica sobre o amor.",
  "o próprio trecho fala em metades separadas com saudade uma da outra.",
  "C atrai quem responde pela teoria mais famosa de Platão em vez de ler o trecho.",
  "A H3 pede associar manifestações culturais do presente a seus processos históricos; aqui o passo decisivo é entender o mito antigo que ajuda a explicar a ideia de amor como busca de completude.",
  "Peçam que a turma ligue o mito à expressão \"cara-metade\" e discutam se o amor precisa partir de uma falta.",
  "A imagem da \"cara-metade\" aparece em canções e filmes sobre relacionamentos.",
  ("andro",))

q("9",
  "Pede-se o episódio de **maior tensão** entre as duas potências. A charge mostra uma queda de braço entre líderes sentados sobre bombas, e a data na legenda é a pista principal.",
  "Os dois líderes, dos Estados Unidos e da União Soviética, medem forças sentados sobre bombas de hidrogênio, com botões de disparo ao alcance. A data, outubro de 1962, é a da **crise dos mísseis em Cuba**, quando a instalação de mísseis soviéticos na ilha deixou o mundo muito perto de uma guerra nuclear. Resposta **C**.",
  {"A": "A Guerra do Vietnã não colocou os dois líderes frente a frente numa ameaça nuclear direta, como a charge de outubro de 1962 mostra.",
   "B": "O Muro de Berlim foi erguido em 1961, antes da data da charge, e a tensão mostrada é a de uma possível guerra nuclear.",
   "D": "A prova escreve \"Guerra dos Sete Dias\"; o nome usual é Guerra dos Seis Dias. Ela aconteceu em junho de 1967, entre Israel e países árabes.",
   "E": "A União Soviética entrou no Afeganistão em dezembro de 1979, muitos anos depois."},
  "O que aconteceu em outubro de 1962?",
  [c("História", FOR, "Geopolítica e conflitos entre os séculos", "Guerra Fria e crise dos mísseis")],
  "interpretar uma charge sobre a Guerra Fria e situá-la no tempo.",
  "a legenda traz mês e ano, e as bombas trazem os nomes dos países.",
  "quem ignora a data pode escolher outro conflito famoso da Guerra Fria.",
  "A H7 pede identificar significados das relações de poder entre nações; aqui o passo decisivo é ler a queda de braço e as bombas como a disputa nuclear entre as duas potências.",
  "Peçam que a turma liste os elementos da charge (braços, bombas, botões, suor) e diga o que cada um representa.",
  "O risco de uso de armas nucleares volta ao debate em momentos de tensão entre potências.",
  ("cuba", "seis", "afg"))

q("10",
  "Pede-se uma **tecnologia que corrija** o problema natural apontado nos textos. Localize qual é a limitação do solo do Cerrado no Texto I: a resposta precisa agir exatamente sobre ela.",
  "O problema é a **acidez** (pH baixo) do solo. A **calagem** é a aplicação de calcário, que eleva o pH e fornece cálcio e magnésio, permitindo cultivos como o de soja. Resposta **A**.",
  {"B": "Hidroponia é cultivar em água com nutrientes, sem usar solo; não corrige o solo do Cerrado.",
   "C": "Terraceamento são degraus ou curvas no terreno para conter a erosão em áreas inclinadas; não altera o pH.",
   "D": "Cultivo orgânico é produzir sem agrotóxicos nem adubos sintéticos; o nome não indica uma técnica para corrigir a acidez.",
   "E": "Rotação de culturas é alternar plantas na mesma área, o que ajuda a conservar o solo, mas não é a técnica de correção da acidez."},
  "O que se aplica a um solo ácido para aumentar o pH?",
  [c("Geografia", EST, "Produção e transformação dos espaços agrários", "Correção de solos no Cerrado"),
   c("Geografia", AMB, "Os grandes domínios da vegetação", "Cerrado")],
  "relacionar uma limitação natural a uma tecnologia agrícola.",
  "o Texto I nomeia o problema (solo ácido, baixo pH).",
  "rotação de culturas e terraceamento também são boas práticas de manejo, mas resolvem outros problemas.",
  "A H28 pede relacionar tecnologias a impactos socioambientais; aqui o passo decisivo é ligar a correção do solo à expansão da soja no Cerrado.",
  "Conversem sobre o que a correção do solo permitiu produzir e o que a expansão agrícola mudou no Cerrado.",
  "O avanço da agricultura no Cerrado é discutido junto com a conservação da vegetação e da água.",
  ("cal",))

salvar(PROVA, F)

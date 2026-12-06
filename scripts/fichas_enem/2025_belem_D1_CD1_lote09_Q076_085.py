#!/usr/bin/env python3
"""ENEM 2025, aplicação especial de Belém, 1º dia (caderno 1, azul): questões 76 a 85 (Ciências Humanas)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_belem_D1_CD1"
FIL, HIS, GEO, SOC = "Filosofia", "História", "Geografia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
GLOB = "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais"
INEP = "https://download.inep.gov.br/enem/provas_e_gabaritos/2025_PV_impresso_D3_CD1.pdf"
MEMO = "https://www.memorizevestibular.com/blog/questoes/enem-2025-belem/dia-1-questao-{n}"
HPM = "https://hplusmed.com.br/resolve/enem/2025/belem/questao-{n}/"
HPM_IDX = "https://hplusmed.com.br/resolve/enem/2025/belem/"
PFN_CAT = "https://profinho.com.br/blog/category/resolucao-de-questoes-enem/"
PFN83 = "https://profinho.com.br/blog/questao/humanas/enem-2025-para/dia-1-questao-83"

novo("hpm_idx", "Aplicação de Belém resolvida: gabarito e lista de questões", HPM_IDX, "comentario")
novo("pfn_cat", "Questões do ENEM resolvidas: Linguagens e Humanas (índice)", PFN_CAT, "comentario")
for n in (77, 80, 82, 83, 84, 85):
    novo(f"memo{n}", f"Questão {n}: resolução passo a passo", MEMO.format(n=n), "comentario")
for n in (77, 79, 83, 84, 85):
    novo(f"hpm{n}", f"Questão {n} resolvida e comentada", HPM.format(n=n), "comentario")
novo("pfn83", "Questão 83: o reconhecimento do modelo construtivo (comentário)", PFN83, "comentario")
novo("igreja_al", "Igreja Católica na América Latina (evangelização colonial)", "https://pt.wikipedia.org/wiki/Igreja_Cat%C3%B3lica_na_Am%C3%A9rica_Latina", "wikipedia")
novo("missoes", "História das missões cristãs", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_das_miss%C3%B5es_crist%C3%A3s", "wikipedia")
novo("valladolid", "Controvérsia de Valladolid", "https://pt.wikipedia.org/wiki/Controv%C3%A9rsia_de_Valladolid", "wikipedia")
novo("burnout", "Síndrome de burnout (inclui a leitura de Byung-Chul Han)", "https://pt.wikipedia.org/wiki/S%C3%ADndrome_de_Burnout", "wikipedia")
novo("economia_atencao", "Economia da atenção", "https://pt.wikipedia.org/wiki/Economia_da_aten%C3%A7%C3%A3o", "wikipedia")
novo("memoria_col", "Memória coletiva", "https://pt.wikipedia.org/wiki/Mem%C3%B3ria_coletiva", "wikipedia")
novo("historiografia", "Historiografia", "https://pt.wikipedia.org/wiki/Hist%C3%B3ria_da_Hist%C3%B3ria", "wikipedia")
novo("lugares_memoria", "Lugares de memória", "https://pt.wikipedia.org/wiki/Lugares_de_mem%C3%B3ria", "wikipedia")
novo("mov_social", "Movimento social", "https://pt.wikipedia.org/wiki/Movimentos_sociais", "wikipedia")
novo("econ_solidaria", "Economia solidária", "https://pt.wikipedia.org/wiki/Economia_solid%C3%A1ria", "wikipedia")
novo("desregulamentacao", "Desregulamentação", "https://pt.wikipedia.org/wiki/Desregulamenta%C3%A7%C3%A3o", "wikipedia")
novo("privatizacao_br", "Privatização no Brasil", "https://pt.wikipedia.org/wiki/Privatiza%C3%A7%C3%A3o_no_Brasil", "wikipedia")
novo("collor", "Fernando Collor", "https://pt.wikipedia.org/wiki/Presidente_Collor", "wikipedia")
novo("contrato_social", "Contrato social (contratualismo)", "https://pt.wikipedia.org/wiki/Contratualismo", "wikipedia")
novo("estado_natural", "Estado natural (estado de natureza)", "https://pt.wikipedia.org/wiki/Estado_natural", "wikipedia")
novo("rousseau", "Jean-Jacques Rousseau", "https://pt.wikipedia.org/wiki/Rosseau", "wikipedia")
novo("escassez_chips", "Escassez global de chips entre 2020 e 2023", "https://pt.wikipedia.org/wiki/Escassez_global_de_chips_entre_2020_e_2023", "wikipedia")
novo("toyotismo", "Sistema Toyota de Produção (toyotismo e just-in-time)", "https://pt.wikipedia.org/wiki/Sistema_Toyota_de_Produ%C3%A7%C3%A3o", "wikipedia")
novo("pos_fordismo", "Pós-fordismo", "https://pt.wikipedia.org/wiki/P%C3%B3s-fordismo", "wikipedia")
novo("bioclimatica", "Arquitetura bioclimática", "https://pt.wikipedia.org/wiki/Arquitetura_bioclim%C3%A1tica", "wikipedia")
novo("resfriamento", "Resfriamento passivo", "https://pt.wikipedia.org/wiki/Resfriamento_passivo", "wikipedia")
novo("genero_binario", "Gênero binário", "https://pt.wikipedia.org/wiki/G%C3%AAnero_bin%C3%A1rio", "wikipedia")
novo("curriculo_oculto", "Currículo oculto", "https://pt.wikipedia.org/wiki/Curr%C3%ADculo_oculto", "wikipedia")
novo("dessalinizacao", "Dessalinização", "https://pt.wikipedia.org/wiki/Dessaliniza%C3%A7%C3%A3o", "wikipedia")
novo("osmose", "Osmose inversa", "https://pt.wikipedia.org/wiki/Osmose_inversa", "wikipedia")

F = {
    "76": mc(
        "O historiador Serge Gruzinski explica que, para o europeu do Renascimento, **religião e política eram inseparáveis**. Integrar politicamente os povos indígenas exigia **cristianizá-los**, porque a fé era o que unia súditos tão diferentes do imperador Carlos V (flamengos, mouros de Granada, bascos). E o cristianismo da época era um **modo de vida**: incluía educação, moral, arte, sexualidade, alimentação, casamento e o ritmo do tempo.\n\nA pergunta: como esses argumentos levaram à incorporação do Novo Mundo ao Velho Mundo?",
        "Converter os indígenas não era só ensinar uma crença: era impor **todo um jeito europeu de viver** (casamento, calendário, alimentação, moral, educação). Integrar a América ao império significou **fortalecer práticas ocidentais** sobre as sociedades indígenas. Resposta **B**.",
        {"A": "O texto não fala de leis penais; fala de religião como modo de vida.",
         "C": "Não há menção a enaltecer as classes dominantes; o foco é a cristianização como forma de integração.",
         "D": "O comércio foi importante na colonização, mas o texto trata da dimensão religiosa e cultural.",
         "E": "A cristianização impunha padrões europeus (como o casamento cristão); não reconhecia relações inter-raciais."},
        "Quando o texto diz que a religião era \"um modo de vida\", a conversão significa impor **costumes**, não só crenças.",
        [rec("igreja_al", "correta"), rec("missoes", "dica"), rec("valladolid", "E"), rec("pfn_cat", "analise", "Profinho")],
        [cl(HIS, DIV, "A Conquista da América", "Cristianização como imposição de práticas ocidentais aos indígenas"),
         cl(HIS, HISC, "Idade Moderna", "Religião e política no Império de Carlos V")],
        "**Objetivo:** compreender a evangelização como instrumento de integração política e cultural na colonização.\n\n**O que facilita:** a lista de dimensões da vida que o cristianismo abrangia.\n\n**O que dificulta:** D (práticas mercantis) é um conteúdo verdadeiro sobre a colonização, mas não é o que o texto discute.\n\n**Dados do INEP:** habilidade H7; nível difícil. Não foram encontradas resoluções comentadas desta questão; um índice do Profinho a descreve como \"cristianização e dominação colonial\" e o gabarito B aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Peça que os alunos listem práticas indígenas que os missionários tentaram mudar (casamento, nomes, nudez, moradia, calendário) e discutam o que isso tem a ver com dominação política.",
        "A relação entre missões religiosas e povos indígenas segue em debate no Brasil, inclusive sobre a atuação de grupos missionários junto a povos isolados.",
        recp("igreja_al", "missoes"),
        (PFN_CAT, HPM_IDX, INEP)),
    "77": mc(
        "Numa entrevista, o filósofo **Byung-Chul Han** diz que o smartphone não é uma coisa, mas um \"infômata\": algo que produz e processa **informações**. E as informações são o contrário dos apoios que dão tranquilidade à vida: vivem do **estímulo da surpresa** e nos afogam num \"turbilhão de atualidade\".\n\nA pergunta: segundo o texto, o que a ampliação da conectividade promove?",
        "Se as informações não dão apoio, vivem de surpresas e nos jogam num turbilhão, o efeito sobre a pessoa é **perder o foco e o rumo**: atenção espalhada, sem base estável. Resposta **D**: dispersão e desorientação pessoal.",
        {"A": "Polarização é um efeito social discutido em outros contextos, mas o texto fala da experiência individual.",
         "B": "O texto não vê autonomia; vê a pessoa submersa nas informações.",
         "C": "Um turbilhão é o contrário de organização e controle do tempo.",
         "E": "Produtividade não é citada; o texto aponta efeitos negativos sobre a pessoa."},
        "Imagens como **turbilhão** e **submergir** indicam perda de controle e de direção.",
        [rec("memo77", "correta", "Memorize Vestibular"), rec("hpm77", "analise", "Hplusmed"), rec("burnout", "dica"), rec("economia_atencao", "A")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Byung-Chul Han: smartphone, informação e dispersão"),
         cl(SOC, SOCC, "Ciência, tecnologia e sociedade", "Efeitos da hiperconectividade na atenção")],
        "**Objetivo:** interpretar a crítica de um filósofo contemporâneo à vida conectada.\n\n**O que facilita:** as imagens do texto são fortes e negativas.\n\n**O que dificulta:** A é um tema conhecido sobre redes sociais, mas não está no trecho.\n\n**Dados do INEP:** habilidade H20; nível fácil.",
        "Proponha um desafio: cada aluno registra quantas vezes pegou o celular em uma hora de estudo. Discuta a ideia de Han de que a informação nos tira o \"chão\".",
        "A restrição ao uso de celulares nas escolas brasileiras, a partir de 2025, foi justificada também por efeitos sobre a atenção e a concentração dos estudantes.",
        recp("burnout", "economia_atencao"),
        (MEMO.format(n=77), HPM.format(n=77), INEP)),
    "78": mc(
        "O texto diferencia **memória** e **história**. A memória é vivida pelas pessoas em grupo, está sempre mudando, mistura lembrança e esquecimento, pode ser manipulada e é um fenômeno do **presente**. A história é a **reconstrução sempre problemática e incompleta** do que já passou; é uma **representação do passado**.\n\nA pergunta: o que a escrita da história exige?",
        "Se a história é **reconstrução** do passado, o historiador precisa **recompor** aquilo que foi vivido em outro tempo, sabendo que essa recomposição será sempre parcial e sujeita a revisão. Resposta **E**: recompor o tempo experimentado.",
        {"A": "Ratificar (confirmar) documentos seria aceitá-los sem crítica; o texto diz que a reconstrução é \"problemática\".",
         "B": "A história não detalha \"verdades antigas\"; ela reconstrói de forma incompleta.",
         "C": "Reforçar a lembrança é próprio da **memória**, que o texto distingue da história.",
         "D": "Afirmar o acontecimento descrito, sem questionar, contraria a ideia de reconstrução problemática."},
        "Memória = **vivida** no presente. História = **reconstrução crítica** do passado.",
        [rec("memoria_col", "correta"), rec("historiografia", "dica"), rec("lugares_memoria", "C"), rec("hpm_idx", "analise", "Hplusmed")],
        [cl(HIS, HISC, "Historiografia e fontes históricas", "Distinção entre memória e história"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Memória coletiva e escrita da história")],
        "**Objetivo:** distinguir memória e história e reconhecer o trabalho do historiador.\n\n**O que facilita:** o texto define os dois conceitos.\n\n**O que dificulta:** as alternativas usam verbos parecidos (ratificar, afirmar, reforçar, recompor); exige atenção à ideia de reconstrução crítica.\n\n**Dados do INEP:** habilidade H4; nível difícil. Não foram encontradas resoluções comentadas desta questão; o gabarito E aparece no índice da aplicação publicado pela Hplusmed. A resolução acima é própria.",
        "Peça que dois alunos contem o mesmo episódio da escola de memória e depois comparem com registros (fotos, atas, mensagens). Discuta: o que a memória lembra e esquece? O que os documentos mostram e não mostram?",
        "Datas comemorativas, monumentos e museus são \"lugares de memória\": mostram como sociedades escolhem o que lembrar, tema estudado pelos historiadores.",
        recp("memoria_col", "historiografia"),
        (HPM_IDX, INEP)),
    "79": mc(
        "O texto descreve uma **associação de produtores familiares** do bairro La Quebrada, em Moreno (Argentina). Formada em 1998, começou com uma horta para dez famílias, com ferramentas de um programa público; depois se formalizou para conseguir mais recursos. A associação se relaciona com organizações que se identificam como parte de um **território comum** e de uma **história compartilhada**.\n\nA pergunta: que característica têm os participantes desse movimento?",
        "O que une o grupo não é partido, religião ou diploma: é pertencer ao **mesmo território** e à **mesma trajetória**. Essa afinidade cultural sustenta a organização coletiva, que busca recursos e voz junto ao poder público, construindo poder a partir da base. Resposta **A**: afinidade cultural na construção de um projeto de poder popular.",
        {"B": "Religião não aparece no texto.",
         "C": "Formação acadêmica não é citada; são produtores familiares.",
         "D": "Não há cartilha nem atividade pedagógica descrita.",
         "E": "Nenhum partido é mencionado, nem filiação socialista."},
        "Procure no texto **o que une** o grupo. Aqui: território comum e história compartilhada.",
        [rec("hpm79", "correta", "Hplusmed"), rec("mov_social", "dica"), rec("econ_solidaria", "analise")],
        [cl(SOC, SOCC, "Movimentos sociais", "Movimento territorial de produtores familiares na periferia"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Identidade territorial e organização coletiva")],
        "**Objetivo:** reconhecer a base identitária e territorial de um movimento social.\n\n**O que facilita:** os distratores trazem elementos ausentes do texto.\n\n**O que dificulta:** a expressão \"projeto de poder popular\" pode parecer forte demais para quem não liga organização coletiva a poder.\n\n**Dados do INEP:** habilidade H10; nível fácil.",
        "Pesquise com a turma hortas comunitárias, cooperativas ou associações de moradores da cidade. Como começaram? O que une seus participantes?",
        "Hortas comunitárias em periferias urbanas brasileiras ganharam força como estratégia contra a insegurança alimentar e de organização dos moradores.",
        recp("mov_social", "econ_solidaria"),
        (HPM.format(n=79), INEP)),
    "80": mc(
        "O texto diz que, nos anos 1990, o **liberalismo** se implantou com força no Brasil a partir do **governo Collor**, combinando discurso liberal radical e **abertura da economia**, sob a ideia de que uma política **menos intervencionista** seria a chave do desenvolvimento. Antes, essa doutrina encontrava resistência nos movimentos sociais e sindicais dos anos 1980.\n\nA pergunta: que estratégia esse modelo defende?",
        "Se o modelo quer **menos Estado** na economia, ele defende tirar regras e controles do mercado, inclusive do mercado financeiro. Isso é a **desregulamentação do sistema financeiro**. Resposta **E**.",
        {"A": "Expandir serviços públicos aumenta o papel do Estado, o contrário do modelo descrito.",
         "B": "O modelo liberal tende a flexibilizar, e não ampliar, os direitos trabalhistas.",
         "C": "A tendência foi o contrário: privatização de estatais.",
         "D": "O liberalismo defende reduzir, e não aumentar, encargos sobre empresas."},
        "\"Menos intervencionista\" = menos Estado: privatizar, abrir, desregulamentar.",
        [rec("memo80", "correta", "Memorize Vestibular"), rec("desregulamentacao", "dica"), rec("privatizacao_br", "C"), rec("collor", "enunciado")],
        [cl(HIS, HISC, "Redemocratização e Nova República", "Governo Collor e a implantação do neoliberalismo"),
         cl(HIS, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Desregulamentação e abertura econômica")],
        "**Objetivo:** identificar estratégias do neoliberalismo dos anos 1990.\n\n**O que facilita:** as alternativas A a D vão claramente contra a ideia de \"menos Estado\".\n\n**O que dificulta:** saber que desregulamentar o sistema financeiro é uma medida típica desse modelo.\n\n**Dados do INEP:** habilidade H15; nível difícil.",
        "Faça um quadro \"mais Estado × menos Estado\" com medidas econômicas (privatizar, estatizar, abrir importações, criar tarifas, desregulamentar, regular) e peça que os alunos classifiquem as do governo Collor.",
        "O debate entre regulação e desregulação do sistema financeiro reaparece a cada crise econômica, como a de 2008, causada em parte pela falta de controle sobre bancos.",
        recp("desregulamentacao", "privatizacao_br"),
        (MEMO.format(n=80), HPM_IDX, INEP)),
    "81": mc(
        "Dois textos de filósofos contratualistas sobre o **estado de natureza** (a vida humana antes da sociedade política):\n- **Hobbes:** a diferença entre os homens não é grande o bastante para que um reivindique algo que o outro não possa também desejar; por isso, se dois querem a mesma coisa, tornam-se inimigos.\n- **Rousseau:** nada é mais meigo que o homem no estado primitivo; ele se defende do mal, mas a **piedade natural** o impede de fazer mal aos outros sem motivo.\n\nA pergunta: que traço dos homens no estado de natureza os dois textos apresentam?",
        "As conclusões são opostas (Hobbes vê guerra; Rousseau, mansidão), mas os dois partem da mesma ideia: no estado de natureza **ninguém é naturalmente superior** aos outros. Em Hobbes, essa igualdade explica a disputa. Em Rousseau, todos vivem na mesma condição simples, e a desigualdade só surge com a sociedade (tema do próprio livro citado, sobre a origem da desigualdade). O traço comum é a **condição de igualdade**. Resposta **C**.",
        {"A": "A autopreservação aparece nos dois, mas em Rousseau ela é moderada pela piedade e não é o ponto que o trecho de Hobbes destaca; é a armadilha mais forte da questão.",
         "B": "Inocência aparece só em Rousseau; Hobbes descreve inimizade.",
         "D": "A propriedade, para Rousseau, surge **depois**, com a sociedade; não é traço do estado de natureza.",
         "E": "\"Vontade de poder\" é conceito de Nietzsche, não dos contratualistas."},
        "Em comparações entre autores que discordam, procure o **ponto de partida comum**, não as conclusões.",
        [rec("estado_natural", "correta"), rec("contrato_social", "dica"), rec("rousseau", "D"), rec("pfn_cat", "analise", "Profinho")],
        [cl(FIL, FILC, "Filosofia moderna", "Hobbes e Rousseau: igualdade no estado de natureza"),
         cl(FIL, FILC, "Filosofia política", "Contratualismo")],
        "**Objetivo:** comparar as concepções de estado de natureza de dois contratualistas e encontrar o traço comum.\n\n**O que facilita:** o texto de Hobbes fala diretamente da pouca diferença entre os homens.\n\n**O que dificulta:** é uma das questões mais difíceis da prova. A (autopreservação) está presente nos dois textos e atrai muito; o trecho de Rousseau não usa a palavra \"igualdade\", que precisa ser inferida.\n\n**Dados do INEP:** habilidade H1; nível \"impossível\", o mais alto da escala. Não foram encontradas resoluções comentadas desta questão; um índice do Profinho a descreve como \"a igualdade no estado de natureza\". A resolução acima é própria.",
        "Monte uma tabela com Hobbes, Locke e Rousseau: como é o estado de natureza, por que se faz o contrato, que governo resulta. Destaque o que os três têm em comum.",
        "As teorias do contrato social estão na base das ideias de soberania popular e de Constituição presentes nas democracias atuais.",
        recp("estado_natural", "contrato_social"),
        (PFN_CAT, HPM_IDX, INEP)),
    "82": mc(
        "A reportagem da BBC fala do \"**armagedom dos chips**\": no fim de 2020, faltavam microprocessadores no mundo, e a indústria automobilística, cujos carros novos usam mais de 100 chips cada, não conseguia produzir.\n\nA pergunta: com que modelo produtivo essa crise se relaciona?",
        "Hoje um carro é montado com peças feitas por **muitas empresas em vários países**, entregues na hora certa e com estoques mínimos. Os chips vêm de poucos fabricantes, sobretudo na Ásia. Quando esse elo falha, toda a cadeia para. A crise revela a vulnerabilidade da **fragmentação da produção**. Resposta **E**.",
        {"A": "O modelo atual trabalha com **estoques reduzidos** (just-in-time); por isso a falta de chips parou as fábricas.",
         "B": "A padronização não explica a dependência de fornecedores distantes.",
         "C": "O avanço tecnológico aumenta o uso de chips, mas a crise vem de como a produção está organizada.",
         "D": "O modelo atual terceiriza cada vez **mais**, não menos."},
        "Crise em uma peça que para indústrias no mundo todo = sinal de **cadeia produtiva fragmentada e global**.",
        [rec("memo82", "correta", "Memorize Vestibular"), rec("escassez_chips", "enunciado"), rec("toyotismo", "A"), rec("pos_fordismo", "dica")],
        [cl(GEO, PROD, GLOB, "Escassez de chips e fragmentação das cadeias produtivas globais"),
         cl(GEO, PROD, "Diferentes formas de organização da produção", "Just-in-time e estoques mínimos")],
        "**Objetivo:** relacionar uma crise de abastecimento à organização global da produção.\n\n**O que facilita:** a ideia de que uma peça faltando para a produção inteira.\n\n**O que dificulta:** A e D pedem saber como funciona o modelo flexível (estoques baixos, terceirização alta).\n\n**Dados do INEP:** habilidade H19; nível difícil.",
        "Peça que os alunos olhem a etiqueta de um celular ou tênis e pesquisem de onde vêm suas partes. Monte no quadro um mapa da cadeia produtiva e discuta o que acontece se um país parar.",
        "A escassez de chips (2020-2023) levou EUA e União Europeia a lançar programas para produzir semicondutores em seus territórios e reduzir a dependência da Ásia.",
        recp("escassez_chips", "toyotismo"),
        (MEMO.format(n=82), HPM_IDX, INEP)),
    "83": mc(
        "A **Casa do Pomar do Cafezal**, no Aglomerado da Serra (Belo Horizonte), ganhou um prêmio internacional de arquitetura. É uma construção simples, de cerca de 70 m², em terreno inclinado, feita com materiais próprios da periferia, com \"implantação adequada e atenção à **iluminação e ventilação**, resultando em um espaço com **qualidade ambiental**\".\n\nA pergunta: em relação à ambiência urbana, por que o modelo foi reconhecido?",
        "Boa iluminação natural e **ventilação cruzada** deixam a casa fresca e agradável sem gastar energia com ar-condicionado. Em casas de periferia, muitas vezes quentes e abafadas, isso faz grande diferença. O projeto foi reconhecido por **garantir o conforto térmico**. Resposta **E**.",
        {"A": "Permeabilidade do solo tem a ver com infiltração de chuva no terreno; o texto fala do conforto dentro da casa.",
         "B": "Não há menção a árvores ou paisagismo.",
         "C": "Drenagem não é citada.",
         "D": "Ventilação e luz natural tendem a **reduzir** o consumo de energia, não a mantê-lo."},
        "\"Iluminação e ventilação\" + \"qualidade ambiental\" dentro de uma casa → **conforto térmico**.",
        [rec("hpm83", "correta", "Hplusmed"), rec("memo83", "analise", "Memorize Vestibular"), rec("pfn83", "D", "Profinho"), rec("bioclimatica", "dica"), rec("resfriamento", "A")],
        [cl(GEO, ORG, "Vida urbana", "Arquitetura na periferia: conforto térmico com ventilação e luz natural"),
         cl(GEO, AMB, "As questões ambientais contemporâneas", "Construção sustentável e eficiência energética")],
        "**Objetivo:** relacionar soluções arquitetônicas à qualidade ambiental urbana.\n\n**O que facilita:** o texto cita explicitamente ventilação e iluminação.\n\n**O que dificulta:** A e C são temas urbanos conhecidos (enchentes), mas não aparecem no texto.\n\n**Dados do INEP:** habilidade H26; nível fácil.",
        "Peça que os alunos avaliem a sala de aula: onde estão as janelas, se há ventilação cruzada, se a luz natural basta. Proponham melhorias simples e de baixo custo.",
        "Com ondas de calor mais frequentes, o conforto térmico de moradias populares virou tema de saúde pública nas grandes cidades brasileiras.",
        recp("bioclimatica", "resfriamento"),
        (HPM.format(n=83), MEMO.format(n=83), PFN83, INEP)),
    "84": mc(
        "A historiadora Guacira Lopes Louro mostra que a escola produzia um \"**corpo escolarizado**\": o jeito de sentar, andar e segurar o caderno distinguia o **menino** da **menina**. As escolas femininas dedicavam horas a treinar trabalhos manuais, formando jovens \"prendadas\", capazes de delicados trabalhos de agulha e pintura.\n\nA pergunta: em que padrão social a escola se baseava?",
        "A escola ensinava comportamentos diferentes e separados para meninos e meninas, como se só existissem dois modelos fixos de ser: o masculino e o feminino, cada um com seus gestos e tarefas. Isso é a reprodução de **papéis binários** de gênero. Resposta **A**.",
        {"B": "As diferenças não vinham de aptidões físicas naturais; eram **treinadas** pela escola.",
         "C": "Não há critério de mérito: as tarefas eram definidas pelo sexo, não pelo desempenho.",
         "D": "O foco é o corpo e as \"prendas\", não a formação intelectual.",
         "E": "O texto mostra o contrário: os comportamentos são **produzidos** pela escola, não inatos."},
        "Se o texto diz que a escola \"produzia\" comportamentos, eles **não** são naturais. Pense em construção social de gênero.",
        [rec("hpm84", "correta", "Hplusmed"), rec("memo84", "E", "Memorize Vestibular"), rec("genero_binario", "dica"), rec("curriculo_oculto", "analise")],
        [cl(SOC, SOCC, "Gênero e sexualidade", "Escola e produção de papéis de gênero binários"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Currículo oculto e disciplina dos corpos")],
        "**Objetivo:** reconhecer a escola como produtora de diferenças de gênero.\n\n**O que facilita:** a oposição menino × menina e o treino das \"prendas\".\n\n**O que dificulta:** quase nada; E é o distrator mais forte para quem não lê o verbo \"produzir\".\n\n**Dados do INEP:** habilidade H11; nível fácil.",
        "Pergunte aos alunos se ainda existem na escola regras diferentes para meninos e meninas (uniforme, fila, esportes, brincadeiras). Discuta o conceito de currículo oculto.",
        "Debates sobre igualdade de gênero na escola, como a participação de meninas em esportes e em ciências, seguem presentes nas políticas educacionais.",
        recp("genero_binario", "curriculo_oculto"),
        (HPM.format(n=84), MEMO.format(n=84), INEP)),
    "85": mc(
        "O texto, da Companhia de Água e Esgoto do Ceará (Cagece), diz que, para enfrentar as secas cíclicas, o estado construiu reservatórios, canais e transposições que levam água do **interior** para a região metropolitana de **Fortaleza**. Mas, com as incertezas climáticas atuais, a empresa precisa criar **alternativas** que fortaleçam a matriz hídrica, já que Fortaleza depende muito da água de bacias distantes.\n\nA pergunta: que estratégia manteria o abastecimento de Fortaleza sem comprometer a água do interior?",
        "Fortaleza fica **no litoral**: tem ao lado uma enorme quantidade de água, só que salgada. Retirar o sal dessa água (**dessalinização**) cria uma fonte nova, que não depende dos rios e açudes do interior. Resposta **D**.",
        {"A": "Ampliar redes distribui melhor a água, mas não cria nova fonte; continua dependendo do interior.",
         "B": "Produção de energia não resolve o abastecimento de água potável.",
         "C": "Novos desvios fluviais tiram ainda **mais** água do interior.",
         "E": "Tratar resíduos sólidos (lixo) é importante, mas não aumenta a oferta de água."},
        "O comando pede uma solução **sem tirar água do interior**. Pense na fonte que a capital tem ao lado: o mar.",
        [rec("hpm85", "correta", "Hplusmed"), rec("memo85", "analise", "Memorize Vestibular"), rec("dessalinizacao", "dica"), rec("osmose", "B")],
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Dessalinização como alternativa à escassez hídrica em Fortaleza"),
         cl(GEO, ORG, "Vida urbana", "Abastecimento de água de regiões metropolitanas")],
        "**Objetivo:** propor uma solução de abastecimento adequada às condições geográficas de uma metrópole litorânea do Semiárido.\n\n**O que facilita:** a restrição do comando (não comprometer o interior) elimina A e C.\n\n**O que dificulta:** é preciso lembrar que Fortaleza é litorânea e conhecer a dessalinização.\n\n**Dados do INEP:** habilidade H19; nível difícil.",
        "Discuta vantagens e desvantagens da dessalinização (custo, energia, descarte de salmoura) comparando com cisternas, reúso de água e transposição. Peça que os alunos montem um \"plano hídrico\" para a sua cidade.",
        "A dessalinização por osmose reversa já é usada no Nordeste para tratar água salobra de poços, e grandes usinas de dessalinização de água do mar vêm sendo planejadas em capitais litorâneas.",
        recp("dessalinizacao", "osmose"),
        (HPM.format(n=85), MEMO.format(n=85), INEP)),
}

salvar(PROVA, F)

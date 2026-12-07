#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 26 a 35."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D1_CD1"
LP, EF = "Língua Portuguesa", "Educação Física"
TXT = "Estudo do texto"
MOD = "modos de organização da composição textual"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
PSOC = "produção literária e processo social"
ART = "articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado ao momento de sua produção"
CONT = "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira"
REPR = "representação literária: natureza, função, organização e estrutura do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
FUN = "Funções da linguagem e comunicação (complemento)"
PC = "Estudo das práticas corporais"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/primeiro-dia/{s}/"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/1dia/enem2022_1dia.pdf"
ASS27 = "https://plataformaassaad.com.br/questao-27-caderno-azul-do-enem-2022-linguagens/"

novo("obj", "Resolução comentada do 1º dia do ENEM 2022 (Curso Objetivo, PDF)", OBJ, "comentario")
SLUG = {
    26: "nesse-texto-predomina-funcao-poetica-da-linguagem-entretanto-funcao-emotiva-pode-ser",
    27: "articulacao-entre-os-elementos-verbais-e-os-nao-verbais-texto-tem-como-proposito-desencadear",
    28: "o-movimento-de-recuperacao-da-lingua-patxoha-assume-um-carater-identitario-peculiar-na-medida-em-que",
    29: "no-relato-da-visita-de-duas-mulheres-ricas-uma-vidente-no-morro-castelo-ironia-um-dos-trac",
    30: "no-trecho-romance-naturalista-forma-como-o-narrador-julga-comportamentos-e-emocoes-das-persona",
    31: "os-recursos-composicionais-que-inserem-obra-no-chamado-romance-de-30-da-literatura-brasileira",
    32: "o-texto-sobre-os-chamados-nativos-digitais-traz-informacoes-com-funcao-de",
    33: "o-recurso-linguistico-que-permite-o-machado-de-assis-considerar-o-capitulo-de-memorias-postumas",
    34: "historia-da-pratica-mountainboard-representa-uma-das-principais-marcas-das-atividades-de",
    35: "no-texto-ao-refletir-sobre-atividade-de-cronista-autora-questiona-caracteristicas-genero-cr",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Resolução da questão {n} (Descomplica)", DESC.format(s=s), "comentario")
novo("ass27", "Questão 27 de Linguagens: resolução comentada (Plataforma Assaad)", ASS27, "comentario")
novo("funcoes", "Funções da linguagem", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%B5es_da_linguagem", "wikipedia")
novo("ling_inclusiva", "Linguagem inclusiva", "https://pt.wikipedia.org/wiki/Linguagem_inclusiva", "wikipedia")
novo("transgressao", "Transgressão de gênero (papéis de gênero esperados)", "https://pt.wikipedia.org/wiki/Genderfuck", "wikipedia")
novo("ufrgs_palavra", "Palavra é chave que abre caminho (UFRGS, sobre línguas indígenas)", "https://www.ufrgs.br/sextante/palavra-e-chave-que-abre-caminho/", "artigo")
novo("estilo_machado", "Estilo de Machado de Assis (inclui a ironia)", "https://pt.wikipedia.org/wiki/Estilo_de_Machado_de_Assis", "wikipedia")
novo("machado", "Machado de Assis", "https://pt.wikipedia.org/wiki/Joaquim_M%C2%AA_de_Assis", "wikipedia")
novo("guidinha", "Dona Guidinha do Poço (romance de Manuel de Oliveira Paiva)", "https://pt.wikipedia.org/wiki/Dona_Guidinha_do_Po%C3%A7o", "wikipedia")
novo("marica", "Marica Lessa (caso real que inspirou o romance)", "https://pt.wikipedia.org/wiki/Marica_Lessa", "wikipedia")
novo("sbp_telas", "Manual de orientação Menos telas, mais saúde (Sociedade Brasileira de Pediatria, PDF)", "https://sbp.com.br/fileadmin/user_upload/_22246c-ManOrient_-__MenosTelas__MaisSaude.pdf", "apostila")
novo("guia_telas", "Guia sobre usos de dispositivos digitais por crianças e adolescentes (Governo Federal, PDF)", "https://www.gov.br/secom/pt-br/assuntos/uso-de-telas-por-criancas-e-adolescentes/guia/250108_guia-de-telas_sobre-usos-de-dispositivos-digitais_versaoweb.pdf", "apostila")
novo("cronica", "Crônica (gênero)", "https://pt.wikipedia.org/wiki/Cr%C3%B4nica_(g%C3%AAnero)", "wikipedia")
novo("verbete", "Verbete", "https://pt.wikipedia.org/wiki/Verbete", "wikipedia")


def fontes(n, *extra):
    return (DESC.format(s=SLUG[n]),) + tuple(extra) + (OBJ,)


F = {
    "26": mc(
        "Na canção \"Assentamento\", de Chico Buarque, o eu lírico anda sem rumo pela cidade (\"Zanza daqui / Zanza pra acolá\"), diz que \"**A cidade não mora mais em mim**\" e chama os companheiros para voltar ao campo: \"Vamos embora / Ver o capim / Ver o baobá\". Fala da terra que agora dá cana, caqui, inhame \"onde só vento se semeava outrora\" e termina chamando: \"Ó Manuel, Miguilim / Vamos embora\".\n\nA pergunta: no texto predomina a função poética. Em que verso aparece a função emotiva?",
        "A função emotiva (ou expressiva) é a que põe em destaque o **emissor**: seus sentimentos e opiniões, quase sempre com marcas de 1ª pessoa. Em \"A cidade não mora mais em **mim**\", o eu lírico revela o que sente: o desligamento afetivo da cidade. Resposta **C**.",
        {"A": "\"Zanza pra acolá\" descreve um movimento (andar sem rumo), sem marca de 1ª pessoa nem expressão direta de sentimento.",
         "B": "\"Fim de feira, periferia afora\" descreve um lugar e um momento; é imagem, não expressão do emissor.",
         "D": "\"Onde só vento se semeava outrora\" descreve a terra antes do assentamento, no passado; o foco é o referente, não quem fala.",
         "E": "É a armadilha. \"Ó Manuel, Miguilim\" é um **vocativo**, um chamado ao interlocutor; isso marca a função **conativa** (apelativa), centrada no receptor."},
        "Para achar a função emotiva, procure **eu/me/mim/meu** + sentimento. Vocativos (\"Ó Manuel\") e ordens (\"Vamos embora\") indicam função conativa.",
        [rec("funcoes", "correta"), rec("desc26", "E", "Descomplica")],
        [cl(LP, FUN, "Funções da linguagem", "Função emotiva × conativa numa canção"),
         cl(LP, LIT, GEN, "Canção de Chico Buarque: êxodo da cidade para o campo")],
        "**Objetivo:** identificar a função emotiva num texto em que predomina a função poética.\n\n**O que facilita:** só um verso tem pronome de 1ª pessoa.\n\n**O que dificulta:** E (vocativo) atrai quem confunde \"emoção do texto\" com função emotiva.\n\n**Dados do INEP:** habilidade H19 de Linguagens; dificuldade na faixa \"para não zerar\" (nota equivalente 444).",
        "Monte com a turma um quadro das seis funções de Jakobson e peça que classifiquem cada verso da canção. Discuta por que um texto pode ter várias funções ao mesmo tempo.",
        "A canção foi composta para o projeto de Sebastião Salgado sobre o Movimento dos Trabalhadores Rurais Sem Terra; o tema da reforma agrária e dos assentamentos segue no debate político brasileiro.",
        recp("funcoes", "obj"),
        fontes(26)),
    "27": mc(
        "A campanha tem duas imagens. Na primeira, uma mulher ao volante e a frase \"Mulher ao volante, ~~perigo constante~~.\" com as palavras \"perigo constante\" **riscadas** e substituídas por \"tem estrada para andar\". Na segunda, um homem com uma lágrima desenhada e a frase \"Os homens ~~não~~ choram.\" com o \"não\" **riscado**.\n\nA pergunta: que efeito a articulação entre palavras e imagens quer provocar?",
        "As frases são ditos machistas conhecidos (mulher dirige mal, homem não chora). A campanha os **risca** e os reescreve, enquanto as imagens mostram o contrário do estereótipo: a mulher dirigindo bem, o homem chorando. O objetivo é provocar a **revisão de representações estereotipadas de gênero**. Resposta **B**.",
        {"A": "É o contrário: a campanha nega distinções (mulheres dirigem; homens choram), não as reforça.",
         "C": "A campanha não propõe medidas concretas de prevenção; ela atua nas ideias, mostrando que os ditos populares estão errados.",
         "D": "Ratificar é confirmar. A campanha risca os ditos justamente para **não** confirmar esses comportamentos.",
         "E": "A campanha retoma frases prontas para **rejeitá-las**, não para retomar opiniões sobre diversidade."},
        "O **risco** sobre as palavras é um recurso visual de negação. Pergunte: o que foi riscado e o que entrou no lugar?",
        [rec("ass27", "correta", "Plataforma Assaad"), rec("transgressao", "analise"), rec("desc27", "C", "Descomplica")],
        [cl(LP, FUN, "Linguagem verbal e não verbal", "Palavras riscadas e imagens contra estereótipos de gênero"),
         cl(LP, ARG, "relação entre usos e propósitos comunicativos", "Campanha que desconstrói ditos machistas")],
        "**Objetivo:** relacionar elementos verbais e não verbais ao propósito de uma campanha.\n\n**O que facilita:** os ditos populares são muito conhecidos e o risco é evidente.\n\n**O que dificulta:** C e E têm vocabulário próximo do tema (sexismo, diversidade).\n\n**Dados do INEP:** habilidade H21 de Linguagens; dificuldade fácil (nota equivalente 522).",
        "Peça que a turma liste outros ditos populares estereotipados (\"lugar de mulher é na cozinha\", \"homem não chora\", \"isso é coisa de menina\") e faça cartazes riscando e reescrevendo, no mesmo estilo da campanha.",
        "A ideia de que \"homem não chora\" aparece nos debates sobre saúde mental masculina, e piadas sobre mulheres ao volante seguem circulando nas redes, apesar de não terem base em dados.",
        recp("ling_inclusiva", "obj"),
        fontes(27, ASS27)),
    "28": mc(
        "A reportagem \"As línguas silenciadas do Brasil\" conta que o professor Txaywa Pataxó estudou por que a língua **patxôhã** quase desapareceu: perseguições, como o \"Fogo de 1951\", queimaram aldeias e espalharam os pataxós, obrigados a abandonar a língua. Décadas depois, eles voltaram à antiga terra e começaram a **recuperar a língua**. Os filhos de Sameary Pataxó já são fluentes, e ela diz: \"**É a nossa identidade.** Você diz quem você é por meio da sua língua.\"\n\nA pergunta: por que o movimento de recuperação do patxôhã tem um caráter identitário?",
        "Os pataxós foram forçados a deixar a língua para escapar da perseguição. Recuperá-la é, ao mesmo tempo, **resistir** como povo (afirmar \"quem você é\") e **guardar a memória** cultural que quase se perdeu. O movimento **conjuga o ato de resistência étnica à preservação da memória cultural**. Resposta **B**.",
        {"A": "A perseguição é contada no texto, mas como **causa** do quase desaparecimento. O caráter identitário está no que o movimento faz agora: recuperar a língua.",
         "C": "Txaywa estuda na UFMG, mas o movimento é da comunidade, na aldeia, com crianças e professores; não é um projeto acadêmico.",
         "D": "O retorno à terra aconteceu **antes** e foi o que permitiu iniciar a recuperação; o movimento não é o que estimula o retorno.",
         "E": "O patxôhã já é contado entre as línguas indígenas; recuperá-lo não aumenta o número de línguas."},
        "Quando a pergunta fala em **identidade**, procure no texto a fala de quem vive a situação: aqui, \"Você diz quem você é por meio da sua língua\".",
        [rec("ufrgs_palavra", "analise"), rec("desc28", "correta", "Descomplica")],
        [cl(LP, TXT, LEIT, "Reportagem sobre a recuperação da língua patxôhã"),
         cl("História", DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Língua indígena, resistência e memória dos pataxós")],
        "**Objetivo:** reconhecer o sentido identitário de um movimento de revitalização linguística.\n\n**O que facilita:** a fala \"É a nossa identidade\".\n\n**O que dificulta:** A é forte porque a perseguição ocupa boa parte do texto.\n\n**Dados do INEP:** habilidade H20 de Linguagens; dificuldade mediana (nota equivalente 597).",
        "Pergunte quantas línguas indígenas os alunos acham que existem no Brasil e compare com os números do texto (274 segundo o IBGE; mais de mil antes de 1500). Discuta o que se perde quando uma língua morre.",
        "A ONU declarou 2022-2032 a Década Internacional das Línguas Indígenas. Escolas indígenas no Brasil têm direito ao ensino na língua materna, garantido pela Constituição e pela LDB.",
        recp("ufrgs_palavra", "obj"),
        fontes(28)),
    "29": mc(
        "No trecho de *Esaú e Jacó*, de Machado de Assis, duas senhoras ricas, Natividade e Perpétua, sobem o Morro do Castelo para consultar a cabocla Bárbara. Ela é \"uma **criaturinha leve e breve**, saia bordada, chinelinha no pé\", com um raminho de arruda no cabelo (\"Já vai nisto um pouco de sacerdotisa\"). Mas \"o mistério estava nos **olhos**\": opacos e, ao mesmo tempo, \"lúcidos e agudos\", tão compridos e agudos \"que entravam pela gente abaixo, **revolviam o coração** e tornavam cá fora\".\n\nA pergunta: no relato da visita, em que consiste a ironia machadiana?",
        "O narrador monta um contraste: o corpo é miúdo e simples (\"leve e breve\", chinelinha), mas os olhos são penetrantes, capazes de ler as pessoas por dentro. A \"sacerdotisa\" é uma moça singela que, ao mesmo tempo, sabe muito bem o que faz. A ironia está no **misto de singeleza e astúcia dos gestos da personagem**. Resposta **D**.",
        {"A": "As roupas de Bárbara são descritas, mas como parte do retrato dela; não há ironia sobre o modo de vestir dos moradores do morro.",
         "B": "O trecho não trata de dinheiro nem de oportunidades de renda; foca o aspecto e o olhar da cabocla.",
         "C": "O mistério está nos olhos de Bárbara, não nas clientes. As senhoras é que ficam fascinadas.",
         "E": "Há ambiguidade em Bárbara, mas a questão pede em que consiste a ironia **no relato**, e ela está no contraste da personagem, não num interesse geral do narrador."},
        "Ironia machadiana costuma surgir de um **contraste**: o que a personagem parece × o que ela é. Compare o corpo de Bárbara com os olhos dela.",
        [rec("estilo_machado", "correta"), rec("desc29", "analise", "Descomplica")],
        [cl(LP, LIT, REPR, "Ironia machadiana na construção da cabocla Bárbara"),
         cl(LP, LIT, PSOC, "Esaú e Jacó: senhoras ricas e a vidente do Morro do Castelo")],
        "**Objetivo:** reconhecer o efeito irônico na caracterização de uma personagem machadiana.\n\n**O que facilita:** a descrição dos olhos é longa e marcante.\n\n**O que dificulta:** a linguagem do século XIX (\"airoso\", \"solidéu\", \"borla\") e alternativas que citam elementos do trecho (roupa, mistério).\n\n**Dados do INEP:** habilidade H15 de Linguagens; dificuldade difícil (nota equivalente 630).",
        "Peça que os alunos façam duas colunas: \"o que Bárbara parece\" e \"o que Bárbara é\", com palavras do texto. Depois leiam o capítulo inteiro (está em domínio público) para ver como a consulta termina.",
        "O Morro do Castelo, onde se passa a cena, foi demolido em 1922 na reforma urbana do Rio de Janeiro; o romance é de 1904 e se passa no fim do Império.",
        recp("estilo_machado", "machado", "obj"),
        fontes(29)),
    "30": mc(
        "No trecho de *Dona Guidinha do Poço*, de Manuel de Oliveira Paiva, a senhora Margarida distribui as tarefas da família do compadre Silveira. Ela não tinha filhos e os desejava, por isso tratava bem as crianças e as mães. O narrador comenta: \"Não era isso uma **sentimentalidade cristã**, uma ternura, era o **egoísta e cru instinto da maternidade**, obrando por mera **simpatia carnal**.\"\n\nA pergunta: a forma como o narrador julga os comportamentos das personagens femininas revela influência de que pensamento?",
        "O narrador nega que a bondade de Margarida venha da fé ou da ternura e a explica por um **instinto** do corpo (\"instinto da maternidade\", \"simpatia carnal\"). Isso é típico do Naturalismo, que olhava o ser humano como um animal movido por forças biológicas. É a influência do pensamento **científico, que considera o ser humano um fenômeno biológico**. Resposta **C**.",
        {"A": "Há divisão de tarefas no trecho, mas a pergunta é sobre como o narrador **julga emoções**, e ali ele fala de instinto, não de trabalho.",
         "B": "As pessoas escravizadas (\"As negras\") aparecem recebendo ordens; não há busca de igualdade.",
         "D": "O narrador **nega** a explicação religiosa: \"Não era isso uma sentimentalidade cristã\".",
         "E": "O narrador também nega a explicação afetiva: \"não era... uma ternura\"."},
        "Quando o narrador **nega** uma explicação e põe outra no lugar (\"não era X, era Y\"), a resposta está no Y. Aqui: instinto, carne, biologia.",
        [rec("guidinha", "enunciado"), rec("desc30", "correta", "Descomplica")],
        [cl(LP, LIT, ART, "Determinismo biológico no Naturalismo"),
         cl(LP, LIT, CONT, "Naturalismo × Romantismo na visão da mulher")],
        "**Objetivo:** reconhecer marcas do Naturalismo no julgamento das personagens pelo narrador.\n\n**O que facilita:** as expressões \"instinto\" e \"simpatia carnal\".\n\n**O que dificulta:** exige conhecer o Naturalismo; A e B usam elementos sociais presentes no trecho.\n\n**Dados do INEP:** habilidade H15 de Linguagens; dificuldade difícil (nota equivalente 646).",
        "Compare o trecho com uma descrição romântica de mãe (por exemplo, em José de Alencar) e peça que os alunos listem as diferenças de vocabulário. Apresente as ideias científicas do século XIX que influenciaram o Naturalismo (darwinismo, determinismo).",
        "O romance, escrito em 1892, só foi publicado em 1952 e se baseia num caso real do Ceará, o de Marica Lessa.",
        recp("guidinha", "marica", "obj"),
        fontes(30)),
    "31": mc(
        "No trecho de *A bagaceira*, de José Américo de Almeida, o narrador descreve os retirantes da seca de 1898 como \"esqueletos redivivos, com o aspecto terroso e o fedor das covas podres\", fantasmas que andavam \"trôpegos e trêmulos\", olhando para trás, sem saber aonde iam. Fala dos braços finos até os joelhos, das barrigas inchadas pela alimentação tóxica e conclui: \"Não tinham sexo, nem idade, nem condição nenhuma. **Eram os retirantes. Nada mais.**\"\n\nA pergunta: que recursos inserem a obra no Romance de 30?",
        "O Romance de 30 (ou regionalismo de 30) mostra os problemas sociais do Nordeste, como a seca e a miséria, de forma **direta e crua**. O trecho faz isso: corpos esqueléticos, cheiro de cova, barrigas inchadas, gente reduzida a \"retirantes\". É o **desenho cru da realidade dramática dos retirantes**. Resposta **A**.",
        {"B": "O espaço é claro (o sertão da seca de 1898). O que se generaliza são as **pessoas** (sem sexo, idade ou condição), não o espaço.",
         "C": "Não há análise do que os personagens pensam ou sentem; o narrador os vê de fora, como um grupo.",
         "D": "O narrador não faz discurso político nem fala de desigualdades diretamente; a denúncia vem da própria descrição.",
         "E": "Não há contemplação lírica da paisagem; o foco são os corpos dos retirantes."},
        "No Romance de 30, procure: tema social (seca, miséria, migração) + linguagem direta, sem idealizar. Alternativas que falam de lirismo ou psicologia apontam para outras tendências.",
        [rec("desc31", "correta", "Descomplica")],
        [cl(LP, LIT, CONT, "Romance de 30: A bagaceira e o retrato da seca"),
         cl(LP, LIT, PSOC, "Retirantes da seca de 1898 na literatura")],
        "**Objetivo:** reconhecer características do Romance de 30 num trecho narrativo.\n\n**O que facilita:** a descrição é muito forte e concreta.\n\n**O que dificulta:** D (engajamento político) parece adequado ao Romance de 30 em geral, mas não aparece no trecho.\n\n**Dados do INEP:** habilidade H16 de Linguagens; dificuldade fácil (nota equivalente 549).",
        "Compare o trecho com *Vidas secas* (Graciliano Ramos) e *O Quinze* (Rachel de Queiroz), também sobre a seca, e com o quadro *Retirantes*, de Candido Portinari.",
        "*A bagaceira* (1928) é considerado o marco inicial do Romance de 30. A seca e a migração nordestina seguem temas atuais com as mudanças climáticas no semiárido.",
        recp("obj"),
        fontes(31)),
    "32": mc(
        "O texto é um **Manual de orientação**, \"o primeiro guia prático da Sociedade Brasileira de Pediatria para ajudar pais e pediatras no desafio de educar nativos digitais\". Em \"Trabalho de base\", traz recomendações **por idade**: **até 2 anos**, a criança não deve ser exposta passivamente às telas, sobretudo nas refeições e até 2 horas antes de dormir; **de 2 a 5 anos**, no máximo 1 hora por dia, com proteção contra a violência virtual; **até 10 anos**, acesso controlado e nada de TV ou computador no quarto.\n\nA pergunta: com que função o texto traz essas informações?",
        "O texto é dividido em **faixas etárias**, e para cada uma há ações específicas (o que evitar, quanto tempo, onde usar). A função é **propor ações específicas para cada etapa da infância**. Resposta **A**.\n\n*Nativos digitais* são as pessoas que já nasceram num mundo com internet e telas.",
        {"B": "É um **manual de orientação** de uma sociedade médica: ele recomenda, não impõe regras obrigatórias \"à risca\".",
         "C": "Há só uma menção a efeitos (crianças pequenas não separam fantasia de realidade). O foco do texto são as recomendações, não a explicação dos efeitos.",
         "D": "Não há rituais; há limites de tempo e de lugar.",
         "E": "É vago demais e perde o traço principal do texto: a divisão por idade."},
        "Em textos instrucionais, observe **como a informação está organizada** (aqui, em faixas etárias). A função costuma estar ligada a essa organização.",
        [rec("sbp_telas", "analise"), rec("desc32", "correta", "Descomplica")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Manual de orientação organizado por faixa etária"),
         cl(LP, DIG, "a função social das novas tecnologias", "Uso de telas por crianças: recomendações da SBP")],
        "**Objetivo:** reconhecer a função de um texto instrucional.\n\n**O que facilita:** a divisão visual em três idades.\n\n**O que dificulta:** B e E parecem descrever um manual em geral; é preciso notar a divisão por idade e o tom de recomendação.\n\n**Dados do INEP:** habilidade H3 de Linguagens; dificuldade mediana (nota equivalente 571).",
        "Peça que os alunos comparem o próprio uso de telas na infância com as recomendações e criem uma versão do manual para adolescentes (13 a 17 anos).",
        "Em 2025, o Brasil aprovou lei que restringe o uso de celulares nas escolas e o Governo Federal lançou um guia sobre o uso de dispositivos digitais por crianças e adolescentes.",
        recp("sbp_telas", "guia_telas", "obj"),
        fontes(32)),
    "33": mc(
        "No capítulo \"Notas\" de *Memórias póstumas de Brás Cubas*, Machado de Assis escreve um único período com uma longa lista: \"Soluços, lágrimas, casa armada, veludo preto nos portais, um homem que veio vestir o cadáver, outro que tomou a medida do caixão, caixão, essa, tocheiros, convites, convidados [...], padre e sacristão, rezas, [...] o fechar do caixão, a prego e martelo [...], o rodar do coche, o rodar dos carros, um a um...\" E fecha: \"Isto que parece um simples **inventário** eram notas que eu havia tomado para um capítulo triste e vulgar que não escrevo.\"\n\nA pergunta: que recurso linguístico permite considerar o capítulo um inventário?",
        "Um *inventário* é uma lista de bens ou itens. O capítulo é feito de uma **enumeração**: um item atrás do outro, separados por vírgulas, de objetos (veludo, caixão, tocheiros) e de fatos (vestir o cadáver, fechar o caixão, o rodar do coche). Resposta **A**.",
        {"B": "Há uma certa frieza, mas o que caracteriza um inventário é ser uma **lista**; linguagem objetiva sozinha não faz inventário.",
         "C": "O período é longo, mas um período longo pode ser uma narração ou um argumento; o que o torna inventário é a lista de itens.",
         "D": "Os tempos verbais não definem o inventário; muitos itens nem têm verbo.",
         "E": "O vocabulário de funeral é o **assunto**. Um texto sobre enterro pode ser narrado sem ser inventário."},
        "Pergunte: **o que é** um inventário? (uma lista). Depois procure o recurso que faz lista: a enumeração.",
        [rec("desc33", "correta", "Descomplica")],
        [cl(LP, TXT, MOD, "Enumeração: o capítulo-inventário de Brás Cubas"),
         cl(LP, LIT, GEN, "Experimentação formal em Memórias póstumas de Brás Cubas")],
        "**Objetivo:** identificar o recurso linguístico que define a forma do capítulo.\n\n**O que facilita:** a palavra \"inventário\" está no próprio texto.\n\n**O que dificulta:** C e E descrevem coisas verdadeiras sobre o trecho (é longo, fala de funeral), mas não o recurso que o torna inventário.\n\n**Dados do INEP:** habilidade H1 de Linguagens; dificuldade mediana (nota equivalente 604).\n\n*Observação:* no banco de dados, o fim do enunciado (\"como inventário é a\") aparece repetido; o texto da questão não é afetado.",
        "Peça que os alunos escrevam um \"capítulo-inventário\" sobre um dia de escola, só com uma lista de coisas e ações, e depois uma versão narrada. Discuta o efeito de cada uma.",
        "*Memórias póstumas de Brás Cubas* (1881) é obra em domínio público, disponível gratuitamente no portal Domínio Público; o livro ganhou nova onda de leitores fora do Brasil após viralizar em redes sociais em 2024.",
        recp("machado", "obj"),
        fontes(33)),
    "34": mc(
        "O texto conta que o **mountainboard** foi criado na Califórnia por praticantes de snowboard que **sentiam falta de praticar nos períodos sem neve**. Eles inventaram uma prancha parecida com a de neve, com eixos resistentes, alças para os pés e quatro pneus com câmara de ar. Assim, o esporte passou a ser possível em **grama, terra, pedras, asfalto e areia**, e até em trilhas.\n\nA pergunta: que marca das atividades de aventura a história do mountainboard representa?",
        "Sem neve, os praticantes **adaptaram** o equipamento para levar o esporte a outros terrenos. Inventar uma prática nova a partir de outra, para usar novos espaços, é a **criatividade para adaptações a novos espaços**. Resposta **D**.",
        {"A": "O texto cita um circuito nacional, mas a origem do esporte não tem a ver com competição; tem a ver com vontade de praticar.",
         "B": "O esporte nasceu de improviso e adaptação, não de padrões técnicos definidos.",
         "C": "Não há menção a regras; o texto fala de equipamento e terrenos.",
         "E": "É o contrário: o mountainboard pode ser praticado em vários tipos de terreno e em trilhas."},
        "Leia a **origem** contada no texto: quem criou, por que e como. A característica pedida costuma estar nesse \"por que\" e \"como\".",
        [rec("desc34", "correta", "Descomplica")],
        [cl(EF, PC, "práticas corporais e autonomia", "Esportes de aventura: criação e adaptação do mountainboard"),
         cl(EF, PC, "possibilidades de vivência crítica e emancipada do lazer", "Práticas de aventura em diferentes terrenos")],
        "**Objetivo:** reconhecer uma característica das práticas corporais de aventura.\n\n**O que facilita:** o texto conta a adaptação passo a passo e lista os terrenos.\n\n**O que dificulta:** quase nada; foi das questões mais fáceis da prova.\n\n**Dados do INEP:** habilidade H11 de Linguagens; dificuldade na faixa \"para não zerar\" (nota equivalente 440).",
        "Desafie a turma a inventar uma prática de aventura adaptada ao espaço da escola (pátio, escada, quadra), com equipamento simples e regras de segurança.",
        "Práticas de aventura ganharam espaço na BNCC de Educação Física e nos Jogos Olímpicos (skate, surfe e escalada estrearam em Tóquio 2020).",
        recp("obj"),
        fontes(34)),
    "35": mc(
        "Em \"Ser cronista\", Clarice Lispector diz que só tinha escrito romances e contos antes de escrever para o *Jornal do Brasil*. Ela se pergunta o que é uma crônica (um relato? uma conversa?) e nota que, sabendo que escreve para o jornal, \"aberto facilmente por todo o mundo\", seu modo de escrever muda. E questiona: \"**Ser mais leve só porque o leitor assim o quer? Divertir? Fazer passar uns minutos de leitura?**\" Nos livros, diz ela, quer \"a comunicação profunda\"; no jornal \"apenas falo com o leitor\". E conclui: \"não estou contente\".\n\nA pergunta: que característica do gênero crônica a autora questiona?",
        "Clarice se incomoda com o que o jornal espera da crônica: um texto **leve**, rápido, para \"fazer passar uns minutos de leitura\", sem a profundidade que ela busca nos livros. Ela questiona a **brevidade no tratamento da temática**. Resposta **C**.",
        {"A": "A crônica é uma conversa **próxima** com o leitor, e Clarice até reclama de estar ficando \"pessoal demais\". Ela não questiona uma relação distanciada.",
         "B": "Vários núcleos narrativos são próprios do romance; a crônica costuma ter um só foco.",
         "D": "Descrição minuciosa de personagens também não é traço da crônica, e o texto não fala disso.",
         "E": "É o contrário: o jornal é aberto a **todos**; quem tem público exclusivo é o livro, \"que só é aberto por quem realmente quer\"."},
        "Procure as **perguntas** que a autora faz a si mesma. Elas mostram o que a incomoda: ser leve, divertir, ocupar \"uns minutos\".",
        [rec("cronica", "correta"), rec("desc35", "analise", "Descomplica")],
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Crônica de jornal: leveza e brevidade"),
         cl(LP, LIT, GEN, "Metalinguagem: Clarice Lispector reflete sobre ser cronista")],
        "**Objetivo:** identificar a característica de gênero questionada numa crônica metalinguística.\n\n**O que facilita:** as perguntas sobre leveza e \"minutos de leitura\".\n\n**O que dificulta:** foi a questão de maior nota da prova de Linguagens. A palavra \"brevidade\" não aparece no texto e precisa ser inferida de \"leve\" e \"uns minutos\"; E inverte a comparação jornal × livro.\n\n**Dados do INEP:** habilidade H1 de Linguagens; dificuldade \"impossível\", a faixa mais alta da escala (nota equivalente 751).",
        "Leia com a turma uma crônica de Clarice no *Jornal do Brasil* (reunidas em *A descoberta do mundo*) e um conto dela. Compare tamanho, tom e profundidade, e discuta se a crônica perde algo por ser breve.",
        "A crônica migrou do jornal impresso para blogs, newsletters e redes sociais, onde a pressão por textos curtos e rápidos é ainda maior.",
        recp("cronica", "obj"),
        fontes(35)),
}

salvar(PROVA, F)

#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 2º dia: Linguagens, questões 105 a 109.

Letras resolvidas às cegas: 105 B, 106 A, 107 C, 108 C, 109 C; iguais ao gabarito e ao Descomplica.
Imagens abertas: Q105 (os dois quadros do Texto II) e Q108.
"""
from r2016seg_D2_lc import *  # noqa: F401,F403

q("105", "mama-africa-minha-mae-e-mae-solteira-e-tem-que-fazer-mamadeira-todo-dia-alem-de-trabalhar",
  "Pede-se **o que a canção e a pesquisa destacam ao mesmo tempo**. A resposta precisa valer para os dois textos: teste cada alternativa primeiro na letra da canção e depois nos números do IBGE, observando o que se diz sobre as mulheres.",
  "Na canção, Mama África é **mãe solteira** e, além de cuidar do filho, trabalha \"como empacotadeira\". Na pesquisa, mulheres são responsáveis por 37,3% das famílias, e em 62,7% dos lares o rendimento delas ajuda no sustento da casa. Os dois textos mostram a **responsabilidade das mulheres no sustento das famílias**. Resposta **B**.",
  {"A": "Nem a canção nem os dados falam em preocupação com o mercado de trabalho; mostram mulheres que já trabalham ou ajudam no sustento.",
   "C": "A pesquisa cita uniões reconstituídas, mas não diz que as mulheres se empenham em refazer o casamento, e a canção apresenta uma mãe solteira.",
   "D": "O cuidado com o filho aparece na canção, mas a pesquisa trata do número de filhos, não da dedicação a eles.",
   "E": "As tarefas do dia a dia aparecem na canção (mamadeira, cuidar do neném), mas os dados do IBGE não falam delas."},
  "Que informação sobre as mulheres aparece tanto nos versos quanto nos números?",
  [c(LP, FUN, "Intertextualidade", "Comparação entre canção e dados de pesquisa")],
  "relacionar um tema comum a uma canção e a um infográfico.",
  "a canção cita o emprego e a pesquisa cita o rendimento das mulheres.",
  "D e E são verdadeiras para a canção, mas não para a pesquisa.",
  "A H22 pede relacionar temas em diferentes textos; aqui o passo decisivo é achar a ideia presente na canção e também nos números.",
  "Montem um quadro com duas colunas, canção e pesquisa, e marquem o que aparece em ambas.",
  "Dados sobre famílias chefiadas por mulheres continuam presentes no debate sobre trabalho e cuidado.")

q("106", "o-acervo-museu-da-lingua-portuguesa-e-o-nosso-idioma-um-patrimonio-imaterial-que-nao-pode-ser",
  "Pede-se **a ideia que serve de base** para considerar importante um museu da língua (pressuposto é o que se toma como certo antes do argumento). O texto liga a preservação do idioma a algo maior; descubra o que a língua faz por quem a fala.",
  "O texto diz que a língua portuguesa é \"reconhecidamente importante para a **preservação de nossa identidade cultural**\". Valorizá-la num museu faz sentido porque a língua ajuda a formar socialmente quem a usa: é um **instrumento de constituição social de seus usuários**. Resposta **A**.",
  {"B": "O texto fala do nosso idioma como um todo; não menciona divulgar o português padrão.",
   "C": "A escola não aparece no texto.",
   "D": "A tecnologia é o modo como este museu expõe o conteúdo, não uma exigência para o contato com a norma-padrão.",
   "E": "O texto cita recursos interativos do museu, mas não diz que eles melhoram as brincadeiras dos falantes com a língua."},
  "Por que vale a pena preservar um idioma, segundo o texto?",
  [c(LP, ARG, "papéis sociais e comunicativos", "Língua como patrimônio e identidade")],
  "reconhecer a língua como patrimônio ligado à identidade.",
  "a expressão identidade cultural aparece no próprio texto.",
  "a palavra tecnologia pode levar a D ou E, que tratam do meio e não da razão.",
  "A H20 pede reconhecer o patrimônio linguístico na preservação da identidade; aqui o passo decisivo é ligar o museu ao papel social da língua.",
  "Peçam que a turma liste palavras da família ou da região que mereceriam estar num museu da língua.",
  "Iniciativas de registro de línguas e modos de falar seguem ligadas à valorização da identidade de grupos.")

q("107", "descobrimento-abancado-escrivaninha-em-sao-paulo-na-minha-casa-da-rua-lopes-chaves-de-sopetao",
  "Pede-se **com que finalidade** o poema repensa a ideia de Brasil a partir de um \"descobrimento\". Observe quem fala, onde está, em quem de repente pensa e o que o último verso afirma sobre os dois.",
  "O eu que fala está à escrivaninha, em São Paulo, e se lembra de um homem \"lá no norte\", que trabalha com borracha. São vidas muito diferentes, e o poema termina dizendo: \"Esse homem é **brasileiro que nem eu**\". O poema reconhece pessoas e modos de vida diversos como parte do país: **defende a diversidade social e cultural brasileira**. Resposta **C**.",
  {"A": "Não há referência a indígenas nem a um passado a resgatar; o homem do norte é apresentado no presente.",
   "B": "O poema não menciona portugueses nem colonização; o descobrimento é o do eu que fala, que se dá conta do outro.",
   "D": "Há duas regiões no poema, mas nenhuma proposta de integrá-las; o foco é reconhecer o outro como brasileiro.",
   "E": "O norte situa o homem, mas os versos não exaltam a região nem apresentam suas qualidades."},
  "O que o último verso diz sobre duas pessoas que vivem de modos tão diferentes?",
  [c(LP, LIT, "processos de formação literária e de formação nacional", "Modernismo e identidade nacional")],
  "reconhecer no poema um valor ligado à identidade nacional.",
  "o último verso explicita a relação entre o eu e o homem do norte.",
  "a menção ao norte pode levar a E, e o título pode levar a A ou B.",
  "A H17 pede reconhecer valores permanentes no patrimônio literário; aqui o passo decisivo é ver no verso final o reconhecimento do outro como igualmente brasileiro.",
  "Peçam um texto curto em que cada aluno fale de um brasileiro com vida muito diferente da sua.",
  "O reconhecimento da diversidade continua no centro dos debates sobre identidade nacional.")

q("108", "na-campanha-publicitaria-ha-uma-tentativa-de-sensibilizar-o-publico-alvo-visando-leva-lo-doacao",
  "Pede-se **como a campanha argumenta** para convencer alguém a doar sangue. Leia juntos a pergunta em destaque, a resposta que vem logo depois e a frase dentro da gota, e só então observe o que as informações sobre a jovem fazem.",
  "A campanha pergunta \"Para doar sangue você precisa conhecer a pessoa?\", apresenta a Bianca e conclui \"**Seja para quem for**, seja doador\". A pergunta com resposta leva o leitor a refletir: não é preciso conhecer quem recebe. O texto **critica a prática de escolher para quem doar**. Resposta **C**.",
  {"A": "As informações mostram gostos comuns (livros, música, futebol, cinema); não a apresentam como diferente dos jovens da sua idade.",
   "B": "É o contrário: \"Seja para quem for\" defende doar sem conhecer o doente.",
   "D": "Não há contradição: a imagem e as frases apresentam uma jovem de 15 anos com gostos próprios e que tem leucemia.",
   "E": "O apelo não se limita à expressão da jovem nem a pessoas com leucemia: fala em milhares de pessoas que precisam de doação."},
  "O que a frase dentro da gota responde à pergunta do começo?",
  [c(LP, ARG, "relação entre usos e propósitos comunicativos", "Estratégia argumentativa em campanha de doação")],
  "identificar a estratégia de convencimento de uma campanha.",
  "a pergunta, a resposta e a frase da gota estão em destaque.",
  "a foto e a doença podem levar a A ou E, que param na comoção.",
  "A H24 pede reconhecer estratégias para convencer o público; aqui o passo decisivo é ver a pergunta e a resposta conduzindo à ideia de doar para qualquer pessoa.",
  "Comparem esta campanha com outra de doação e listem o que cada uma usa para convencer.",
  "Bancos de sangue continuam fazendo campanhas para atrair doadores regulares.")

q("109", "o-ultimo-longa-de-carlao-acompanha-operaria-silmara-que-vive-com-o-pai-um-ex-presidiario",
  "Pede-se **de que forma o trecho critica** o amor dos contos de fada. O texto fala de um filme: compare o que Silmara espera da vida, e por que espera isso, com o que ela constata depois.",
  "Silmara, \"ciente de sua beleza\", acredita que terá destino diferente do das colegas. Depois constata que \"o romantismo dos contos de fada tem **perna curta**\". A crítica está na **ilusão de que a beleza garantiria melhor sorte na vida e no amor**. Resposta **C**.",
  {"A": "O trecho situa Silmara como operária da periferia, mas não descreve a realidade das operárias em geral.",
   "B": "Nos contos de fada o esperado é o final feliz; o texto opõe as decepções a esse modelo, não as compara a ele.",
   "D": "O texto não fala de fantasias de quem está apaixonado em geral, e sim da expectativa de uma personagem apoiada na beleza.",
   "E": "A intensidade dos sentimentos não é descrita no trecho."},
  "No que Silmara se apoia para achar que seu destino será diferente?",
  [c(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Posição crítica em texto sobre um filme")],
  "reconhecer a posição crítica de um texto sobre um filme.",
  "a expressão perna curta deixa clara a crítica.",
  "A pode atrair quem se prende à condição social da personagem.",
  "A H4 pede reconhecer posições críticas aos usos das linguagens; aqui o passo decisivo é ver o texto questionando o ideal de amor que os contos de fada transmitem.",
  "Peçam que comparem o destino de uma personagem de conto de fada com o de uma personagem de filme atual.",
  "Filmes e séries seguem revendo o modelo de final feliz dos contos tradicionais.")

gravar()

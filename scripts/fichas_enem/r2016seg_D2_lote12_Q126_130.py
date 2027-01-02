#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 2º dia: Linguagens, questões 126 a 130.

Letras resolvidas às cegas: 126 C, 127 D, 128 A, 129 E, 130 B. Nenhuma divergiu do gabarito nem do Descomplica.
Imagens abertas: 126 e 127.
"""
from r2016seg_D2_lc import *  # noqa: F401,F403

q("126", SLUG["126"],
  "A propaganda da **SOS Mata Atlântica** une frases e uma imagem em que duas copas de árvore formam um desenho conhecido. Pede-se **como se relacionam** esses recursos verbais (palavras) e não verbais (imagem): veja o que se perderia sem um deles.",
  "As duas copas desenham um par de **pulmões**, e as frases perguntam **\"Quer continuar a respirar?\"** e mandam **\"Comece a preservar\"**. A imagem liga floresta a respiração; as palavras dão o recado. A relação **é fundamental para compreender a mensagem**. Resposta **C**.",
  {"A": "A peça não explica as ações da entidade; ela defende a preservação.",
   "B": "Texto e imagem se completam, sem contraste.",
   "D": "Os dois apontam para o mesmo tema, não para desenvolvimentos diferentes.",
   "E": "Nada afirma que acabar com o desmatamento basta."},
  "Que órgão a forma das árvores lembra, e a que pergunta isso responde?",
  [c(LP, FUN, "Linguagem verbal e não verbal", "Propaganda ambiental")],
  "relacionar texto e imagem numa propaganda.",
  "o formato de pulmões é muito reconhecível.",
  "E exagera o que o cartaz afirma.",
  "A H21 pede reconhecer recursos verbais e não verbais usados para mudar comportamentos; aqui o passo decisivo é perceber que a imagem e as frases só fazem o sentido completo juntas.",
  "Cubram a imagem e depois o texto e perguntem o que cada um diz sozinho.",
  "Campanhas ambientais continuam a ligar floresta e saúde.")

q("127", SLUG["127"],
  "O texto de **Millôr Fernandes** conta cenas em que o sentido muda a cada frase, e o narrador usa expressões como **refiro-me** e **isto é**. Pede-se **para que servem** essas expressões: veja o que o leitor entende antes delas e o que passa a entender depois.",
  "Ele diz **\"só havia a bola sete na mesa. De modo que a mastiguei\"** e corrige: **\"Refiro-me à refeição\"**; diz **\"deu-me na cara. Um beijo, digo\"**. Cada expressão desfaz a primeira leitura e conserta o que se entendeu: serve para **retificar** (corrigir). Resposta **D**.",
  {"A": "Não reforçam o que foi dito; mudam o sentido.",
   "B": "Não negam uma afirmação para opor ideias; esclarecem a que ela se referia.",
   "C": "Não é para dar destaque a algo já claro.",
   "E": "Não resumem o que foi dito."},
  "Depois de cada expressão, você mantém ou muda o que tinha entendido?",
  [c(LP, PORT, "uso dos recursos linguísticos em processo de coesão", "Paráfrase e retificação")],
  "identificar a função de expressões que reorientam a leitura.",
  "o humor mostra logo o engano seguido de correção.",
  "quem lê paráfrase como repetição marca A ou E.",
  "A H18 pede identificar elementos que fazem o texto progredir e se organizar; aqui o passo decisivo é ver que cada expressão refaz o sentido anterior.",
  "Peçam que a turma escreva frases ambíguas e as corrija com isto é ou digo.",
  "Na fala do dia a dia, quer dizer e digo cumprem esse papel.")

q("128", SLUG["128"],
  "Na crônica de **Verissimo**, Xavier sai com uma moça bem mais jovem. Pede-se **de onde vem o humor** na conversa do casal: preste atenção às palavras que cada um usa e, sobretudo, à forma como ela se dirige a ele.",
  "Ela responde **\"Depois, tio\"**: tio é um modo de chamar um adulto mais velho, que estraga o clima amoroso, e a palavra **\"ficou em cima da mesa\"**. O humor vem do **registro inadequado para uma conversa romântica**. Resposta **A**.",
  {"B": "Eles não discutem a relação; ficam em silêncio.",
   "C": "As opiniões dos amigos são sobre o namoro, não sobre palavras escolhidas.",
   "D": "Xavier tenta usar chocante e fica em dúvida, mas não há distorção intencional de gírias.",
   "E": "O efeito vem principalmente da resposta dela, que o trata como mais velho, não das cantadas dele."},
  "Que palavra ficou entre os dois o resto da noite?",
  [c(LP, PORT, "uso dos recursos linguísticos em relação ao contexto", "Registro e variação etária"), c(LP, LIT, "representação literária", "Humor na crônica")],
  "relacionar o humor ao registro de linguagem usado numa interação.",
  "a palavra tio é repetida e comentada pelo narrador.",
  "a gíria chocante pode desviar para D.",
  "A H25 pede identificar marcas linguísticas que singularizam variedades sociais e de registro; aqui o passo decisivo é ver que o vocativo não combina com a situação.",
  "Troquem a palavra final por outra e discutam o que acontece com o humor.",
  "Gírias mudam de geração para geração e continuam marcando idades.")

q("129", SLUG["129"],
  "O trecho transcreve a **fala** de uma pessoa que conta como os pais se conheceram. Pede-se **a relação de sentido** na justificativa: veja a frase que traz **porque** e compare a ideia particular sobre o casal com a ideia geral que vem depois.",
  "A pessoa diz que o casal **\"brigaram... é lógico... porque todo relacionamento tem uma briga\"**. Brigaram é um **fato** daquele casal; todo relacionamento tem uma briga é uma **generalização** usada para justificá-lo. Resposta **E**.",
  {"A": "A frase geral não é efeito da briga: ela explica por que a briga é normal.",
   "B": "A ordem é o contrário de premissa e conclusão: primeiro vem o fato, depois a ideia geral.",
   "C": "Não há meio para atingir um objetivo.",
   "D": "A segunda frase diz que brigar é comum, não que a briga foi exceção."},
  "Qual frase fala só desse casal e qual fala de todos?",
  [c(LP, PORT, "uso dos recursos linguísticos em processo de coesão", "Justificativa na fala: fato e generalização")],
  "analisar a relação de sentido entre duas ideias unidas por porque.",
  "a palavra todo marca a generalização.",
  "porque costuma lembrar causa, o que leva a A.",
  "A H18 pede identificar elementos que organizam o texto e fazem o tema avançar; aqui o passo decisivo é ver a passagem do particular para o geral.",
  "Procurem em falas gravadas justificativas do mesmo tipo.",
  "Justificar um caso pessoal com uma regra geral é comum em conversas.")

q("130", SLUG["130"],
  "O texto **Do amor à pátria**, de Vinícius de Moraes, diz que há uma pátria diferente da dos versos grandiosos. Pede-se **o que torna essa representação peculiar**: compare **Não à pátria amada de verdes mares bravios** com o que vem depois de **mas**.",
  "O autor recusa a pátria grandiosa (\"verdes mares bravios\", \"berço esplêndido\") e prefere **\"uma outra mais íntima, pacífica e habitual\"**, da infância, dos sofrimentos, das canções e dos filhos. Os elementos são **intimistas e subjetivos**. Resposta **B**.",
  {"A": "O texto afasta justamente o tom grandioso e eloquente.",
   "C": "A pátria íntima não é ingênua nem parada: inclui crescer, sofrer e criar.",
   "D": "Há recusa do tom solene, mas o texto não ironiza a pátria: declara amor a uma outra.",
   "E": "A terra aparece ligada às lembranças, não como natureza que explica tudo."},
  "Que coisas pessoais compõem a pátria que o autor prefere?",
  [c(LP, LIT, "elementos de continuidade e ruptura", "Nacionalismo intimista em Vinícius de Moraes")],
  "perceber como um texto renova o tema da pátria.",
  "a palavra íntima aparece no texto.",
  "a recusa inicial faz pensar em ironia (D).",
  "A H17 pede reconhecer valores permanentes no patrimônio literário nacional; aqui o passo decisivo é ver o amor à pátria reescrito como memória pessoal.",
  "Comparem o trecho com um texto que exalte a pátria em tom grandioso.",
  "A pergunta sobre o que faz alguém se sentir em casa continua atual para quem migra.")

gravar()

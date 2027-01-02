#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 2º dia: Linguagens, questões 121 a 125.

Letras resolvidas às cegas: 121 E, 122 C, 123 C, 124 E, 125 C. Nenhuma divergiu do gabarito nem do Descomplica.
Imagem aberta: 122.
"""
from r2016seg_D2_lc import *  # noqa: F401,F403

q("121", SLUG["121"],
  "O texto ensina **como escrever na internet**, com regras sobre maiúsculas e **emoticons** (carinhas feitas com sinais do teclado). Pede-se **o que essas regras são ou fazem**: repare para que servem, segundo o próprio texto, e a quem se dirigem.",
  "As regras evitam que letras maiúsculas pareçam grito e que um tom de brincadeira seja confundido com raiva, em um ambiente **\"no qual só há texto\"**. São **recomendações sobre recursos de comunicação que facilitam a convivência na internet**. Resposta **E**.",
  {"A": "O texto não fala de aceitação internacional nem de obrigação; são recomendações de etiqueta.",
   "B": "Não são normas ortográficas da escrita padrão.",
   "C": "Os emoticons são apresentados como ajuda que logo se integra às conversas, não como algo difícil.",
   "D": "Nada se diz sobre comunicação entre línguas diferentes."},
  "Que problema cada regra procura evitar?",
  [c(LP, DIG, "os recursos linguísticos e os gêneros digitais", "Etiqueta na comunicação escrita digital")],
  "reconhecer a finalidade de regras de comunicação na internet.",
  "o texto explica o motivo de cada regra.",
  "A parece plausível por causa da palavra regra.",
  "A H29 pede identificar as tecnologias de comunicação pela análise de suas linguagens; aqui o passo decisivo é ver como o meio só de texto pede recursos próprios para expressar tom e emoção.",
  "Peçam que a turma crie três regras para o grupo da sala e justifiquem cada uma.",
  "Emojis cumprem hoje função parecida com a dos emoticons.")

q("122", SLUG["122"],
  "A **carta** agradece o trabalho de consultores. Pede-se **o que o uso da norma-padrão** (a variedade formal da língua) representa nesse contexto: note quem escreve, a quem, sobre que assunto e expressões como **Prezado Senhor** e **Atenciosamente**.",
  "É uma carta de um diretor a uma consultoria, com vocativo, assunto, linguagem cuidada e despedida formal. A norma-padrão **expressa o formalismo próprio do gênero e dá profissionalismo à relação**. Resposta **C**.",
  {"A": "A exigência não se limita ao mundo financeiro, e a carta pede o registro formal.",
   "B": "A linguagem é formal, mas clara e sem excesso de enfeites.",
   "D": "O texto é fácil de entender: agradece o trabalho e envia cumprimentos.",
   "E": "A linguagem não serve para exibir o estudo do remetente."},
  "Que tipo de relação existe entre quem escreve e quem recebe?",
  [c(LP, ARG, "papéis sociais e comunicativos", "Carta comercial e registro formal")],
  "relacionar a norma-padrão ao gênero e à situação de comunicação.",
  "os elementos de carta formal são visíveis.",
  "E reduz a formalidade a mostra de escolaridade.",
  "A H27 pede reconhecer os usos da norma-padrão em diferentes situações; aqui o passo decisivo é ligar o registro à relação profissional.",
  "Reescrevam a carta como mensagem a um amigo e comparem o que muda.",
  "E-mails de trabalho mantêm muitas dessas marcas de formalidade.")

q("123", SLUG["123"],
  "O anúncio de chocolate quer convencer o leitor e faz isso em forma de **convite**. Pede-se **que recurso da língua** marca esse convite: procure a palavra que se dirige diretamente ao leitor e pede uma ação.",
  "O texto começa com **\"Descubra e aproveite\"**, dois verbos no **imperativo** (modo usado para convidar, pedir ou ordenar). É ele que marca o convite ao leitor. Resposta **C**.",
  {"A": "Quando introduz o momento em que o chocolate se quebra, não faz convite.",
   "B": "Irresistível qualifica o recheio, mas não convida o leitor a agir.",
   "D": "Paixão aparece na apresentação da empresa, não no convite.",
   "E": "Acariciando descreve a sensação; ajuda a seduzir, mas não é a marca do convite."},
  "Que palavras pedem que você faça alguma coisa?",
  [c(LP, PORT, "uso dos recursos linguísticos em relação ao contexto", "Imperativo na publicidade")],
  "identificar a marca linguística do convite num anúncio.",
  "o texto abre com o imperativo.",
  "as outras alternativas também são recursos reais de sedução.",
  "A H24 pede reconhecer estratégias argumentativas para convencer o público; aqui o passo decisivo é separar o convite dos recursos que apenas descrevem.",
  "Peçam que a turma ache anúncios com imperativos e substitua o verbo para ver o efeito.",
  "Anúncios continuam usando imperativos como experimente e aproveite.")

q("124", SLUG["124"],
  "O texto apresenta o **Google Art**, que permite visitar museus pela internet. Pede-se **o que a prática permite aos usuários**: leia com cuidado quantas obras de cada museu têm altíssima resolução e o que acompanha todas as obras.",
  "O texto diz que **cada museu escolheu uma única obra** para ser fotografada em altíssima resolução e que as obras vêm **acompanhadas de metadados** (dados sobre a obra: título, artista, data, dimensões e coleções). O usuário pode **ver algumas obras em altíssima resolução e obter informações sobre elas**. Resposta **E**.",
  {"A": "O veículo foi usado para fotografar o interior; o usuário não o dirige.",
   "B": "Os usuários veem e criam coleções; não reproduzem obras.",
   "C": "Os usuários criam coleções, não obras de arte.",
   "D": "O texto fala de lugares como o MoMA e outros museus importantes, não de todos os museus do mundo, e a altíssima resolução é de uma obra por museu."},
  "Quantas obras de cada museu receberam a foto gigante?",
  [c(LP, DIG, "a função social das novas tecnologias", "Visita virtual a museus")],
  "verificar, em texto informativo, o que uma tecnologia permite.",
  "os exemplos de museus e os dados numéricos organizam o texto.",
  "D generaliza com todos; C troca coleções por obras.",
  "A H30 pede relacionar tecnologias ao desenvolvimento das sociedades e ao conhecimento que produzem; aqui o passo decisivo é ver o acesso a obras e a informações sobre elas.",
  "Visitem um museu virtual e registrem o que se consegue saber sobre uma obra.",
  "Muitos museus oferecem hoje acervos na internet.")

q("125", SLUG["125"],
  "O texto fala de **sarcopenia**, a perda de massa e força dos músculos com a idade. Pede-se **que prática de exercício** traz os resultados mais rápidos para retardar o quadro: pense em qual delas trabalha mais diretamente a força muscular.",
  "O problema é a perda de massa e de força. Entre as opções, o exercício voltado a **força e aumento dos músculos**, com cargas, é a **musculação**. Resposta **C**.",
  {"A": "A hidroginástica exercita o corpo na água, mas o foco principal não é a carga progressiva sobre os músculos.",
   "B": "O alongamento melhora a flexibilidade, não a massa muscular.",
   "D": "A corrida trabalha principalmente a resistência do coração e dos pulmões.",
   "E": "A dança traz benefícios variados, sem foco na carga para ganhar massa."},
  "Qual exercício é feito para ganhar força com carga?",
  [c("Educação Física", "Estudo das práticas corporais", "exercício físico e saúde", "Musculação e sarcopenia")],
  "relacionar uma perda física à prática corporal indicada.",
  "a palavra músculos aponta para o trabalho de força.",
  "outras práticas também fazem bem à saúde, o que gera hesitação.",
  "A H9 pede reconhecer as manifestações corporais como originárias de necessidades cotidianas; aqui o passo decisivo é partir da necessidade de manter a força para escolher a prática.",
  "Conversem sobre que atividades do dia a dia pedem força e como ela se mantém com a idade.",
  "O cuidado com a força muscular em idosos é tema comum de saúde.",
  extra="**Observação sobre o item:** o texto não diz qual exercício; a resposta depende do conhecimento de Educação Física.")

gravar()

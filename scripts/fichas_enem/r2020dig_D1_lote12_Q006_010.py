#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Linguagens, questões 6 a 10.

Letras resolvidas às cegas: 6 D, 7 E, 8 B, 9 B, 10 B; iguais ao banco e ao Descomplica. Imagem aberta: 8.
"""
from r2020dig_D1_lc import *  # noqa: F401,F403

q("6",
  "O texto apresenta o romance **It** e está no site de uma **livraria**. Pede-se **a função social** dele: o que quer levar o leitor a fazer. Considere juntos o resumo cheio de suspense, a menção à **nova edição** e o lugar de publicação.",
  "O texto resume o enredo sem contar o fim, cria suspense, anuncia o **\"clássico de Stephen King em nova edição\"** e vem do site de uma livraria (a fonte indica a Livraria Cultura). O conjunto serve para levar o leitor a **adquirir a obra** no site. Resposta **D**.",
  {"A": "O resumo conta parte da história, mas como meio de despertar interesse pelo livro.",
   "B": "Não há descrição detalhada nem interpretação proposta; o enredo é apresentado por alto.",
   "C": "Falta uma avaliação crítica com argumentos; o único juízo é chamar a obra de clássico.",
   "E": "O leitor não é convidado a defender a obra em um debate."},
  "Quem publica um resumo em site de livraria espera o quê de quem lê?",
  [c(LP, ARG, "função sociocomunicativa do gênero", "Sinopse comercial de livro")],
  "reconhecer a função de uma sinopse a partir do suporte e da linguagem.",
  "a fonte é o site de uma livraria e o texto cita a nova edição.",
  "A descreve o que o texto faz na maior parte, mas não a finalidade.",
  "A H3 pede relacionar informações considerando a função social dos sistemas de comunicação; aqui o passo decisivo é ligar a sinopse ao site que vende o livro.",
  "Comparem uma sinopse de loja com uma resenha crítica do mesmo livro.",
  "Livrarias e plataformas seguem usando sinopses para atrair compradores.")

q("7",
  "O texto é uma **resenha** do primeiro filme do grupo Porta dos Fundos. Pede-se um trecho com marca da **função avaliativa**, isto é, em que o autor julga. Procure **adjetivos** e expressões que revelem opinião, e não apenas informação.",
  "No trecho **\"A produção do filme maluco conta com o ótimo elenco do Porta dos Fundos\"**, o adjetivo **ótimo** é um julgamento do resenhista sobre os atores (e **maluco** também qualifica o filme). Os outros trechos informam. Resposta **E**.",
  {"A": "É a ficha técnica: título, direção, duração, país e ano.",
   "B": "Informa a estreia e o público, sem julgar o filme.",
   "C": "Apresenta quem está no enredo.",
   "D": "Conta um ponto da história."},
  "Em qual trecho há uma palavra que outra pessoa poderia contestar?",
  [c(LP, ARG, "função sociocomunicativa do gênero", "Resenha e marcas de opinião"),
   c(LP, PORT, "uso dos recursos linguísticos em relação ao contexto", "Adjetivos avaliativos")],
  "distinguir informação de avaliação em uma resenha.",
  "ótimo é um juízo evidente.",
  "a resenha tem outros juízos fora das alternativas, o que pode confundir.",
  "A H1 pede identificar recursos expressivos como elementos que caracterizam os sistemas de comunicação; aqui o passo decisivo é ver o adjetivo como marca da resenha.",
  "Peçam que a turma troque ótimo por outro adjetivo e observe como o juízo muda.",
  "Resenhas em vídeo e em texto seguem orientando escolhas de filmes.")

q("8",
  "A peça imita uma **embalagem de remédio** com verbete de dicionário para falar de **amor** e termina pedindo a **adoção** de um cão. Pede-se **para que serve** essa mistura de gêneros: observe as indicações do suposto remédio.",
  "O amor aparece como remédio **genérico** e **\"milagroso\"**, indicado para **solidão, carência afetiva, falta de comunicação**, e o convite final é **\"Adote um cão do canil municipal\"**. A mistura apresenta o que a pessoa ganha ao adotar: **realça as vantagens de se adotar um cão**. Resposta **B**.",
  {"A": "Fidelidade não é citada em nenhuma parte.",
   "C": "O aviso de dependência é uma brincadeira de bula para falar do apego, que aparece como ponto favorável.",
   "D": "A peça quer provocar a adoção e não informa que haja interesse das pessoas.",
   "E": "As carências listadas são de quem adota; a peça não descreve a falta que os cães sentem."},
  "As indicações da bula são problemas de quem: da pessoa ou do cão?",
  [c(LP, FUN, "Intertextualidade", "Bula e verbete em campanha de adoção"),
   c(LP, ARG, "relação entre usos e propósitos comunicativos", "Persuasão em campanha")],
  "analisar a mistura de gêneros como recurso de persuasão.",
  "a adoção aparece escrita no rodapé.",
  "E parece plausível porque é comum campanhas falarem do abandono.",
  "A H4 pede reconhecer posições críticas aos usos sociais das linguagens; aqui o passo decisivo é ver o uso de bula e dicionário com outro fim, o de convencer a adotar.",
  "Criem uma bula para outra causa e expliquem cada campo.",
  "Campanhas de adoção de animais seguem comuns em municípios.",
  extra="**Observação sobre o item:** o verbo realçar vantagens se apoia nas indicações da bula; o texto não lista vantagens com essa palavra.")

q("9",
  "O texto analisa uma **revista feminina** e o público que ela imagina. Pede-se **que tipo de feminilidade** a prática de exercícios ajuda a construir ali. Repare no que se diz entre parênteses sobre as **mulheres da revista** e no mercado afetivo.",
  "As leitoras imaginadas são **\"jovens e heterossexuais\"**, voltadas à **\"disputa no mercado afetivo masculino\"**, e os exercícios aparecem ligados ao embelezamento. Há um modelo dominante que dita como ser mulher: **feminilidade hegemônica, que normatiza a heterossexualidade e a jovialidade**. Resposta **B**.",
  {"A": "A revista fala de saúde e beleza, mas para um único perfil; não há pluralidade.",
   "C": "O texto não mostra corpos de formas variadas.",
   "D": "Há padronização, mas o texto não fala em autonomia das mulheres.",
   "E": "A revista responde às expectativas de consumo atuais; não as desconsidera."},
  "A revista mostra muitos tipos de mulher ou um só?",
  [c(EF, CORPO, "mitos e verdades sobre os corpos", "Padrões de feminilidade na mídia")],
  "analisar como a mídia constrói um padrão de feminilidade.",
  "o parêntese diz quem são as mulheres da revista.",
  "a palavra hegemônica precisa ser entendida como dominante.",
  "A H9 pede reconhecer manifestações corporais como originárias de necessidades de um grupo social; aqui o passo decisivo é ver o exercício ligado às expectativas de um grupo específico.",
  "Comparem capas de revistas e anotem idade e tipo de corpo das pessoas mostradas.",
  "Os padrões de corpo divulgados nas redes seguem em discussão.")

q("10",
  "O texto de **Lya Luft** reflete sobre consumo e modo de viver. Pede-se **o que os segundos dois-pontos introduzem**. Localize a frase sobre **sapato e roupa** e leia o que vem logo depois do sinal, comparando com o que vem antes.",
  "Na frase **\"Sapato e roupa simbolizam bem mais do que isso que são: representam uma escolha de vida, uma postura interior\"**, o que vem depois dos dois-pontos diz **o que** eles simbolizam. É uma **explicação sobre a simbologia de sapatos e roupas**. Resposta **B**.",
  {"A": "A opinião sobre jeans e mocassins está na frase anterior, sem dois-pontos.",
   "C": "Não há conclusão sobre otimismo e realidade depois do sinal.",
   "D": "O trecho depois do sinal não compara ostentação e conforto.",
   "E": "A troca do primeiro parágrafo não é retomada nesse ponto; o assunto é o sentido das roupas."},
  "A parte depois do sinal responde a qual pergunta sobre a parte anterior?",
  [c(LP, "Gramática da língua portuguesa (complemento)", "Sintaxe e pontuação", "Dois-pontos explicativos"),
   c(LP, PORT, "uso dos recursos linguísticos em processo de coesão", "Pontuação e progressão do texto")],
  "identificar a função dos dois-pontos na progressão do texto.",
  "o enunciado já explica o primeiro uso, que serve de contraste.",
  "E pode ser escolhida por quem associa roupas à troca do primeiro parágrafo.",
  "A H18 pede identificar elementos que concorrem para a progressão temática e a organização do texto; aqui o passo decisivo é ver que o sinal abre a explicação da ideia anterior.",
  "Peçam que a turma reescreva a frase trocando os dois-pontos por um conectivo.",
  "O consumo consciente segue em debate.")

gravar()

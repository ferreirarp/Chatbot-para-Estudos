#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Inglês, questões 1 a 5.

Letras resolvidas às cegas: 1 C, 2 A, 3 D, 4 D, 5 E; iguais ao banco e ao Descomplica. Imagens abertas: 1, 4 e 5.
"""
from r2020dig_D1_lc import *  # noqa: F401,F403

q("1-ingles",
  "O texto é de uma **organização** que atua no Zimbábue. Pede-se **para que** ela trabalha, tendo como público crianças órfãs e vulneráveis. Procure as palavras ligadas a **food** (alimento) e às pessoas que recebem ajuda.",
  "O texto diz que a GOAL trabalha para **\"improve access to food\"** (melhorar o acesso a alimentos) de famílias e crianças vulneráveis, distribui rações mensais e dá apoio de **\"food security\"** (segurança alimentar). Isso é **contribuir para a redução da fome**. Resposta **C**.",
  {"A": "A distribuição de comida e de grãos não é incentivo à agricultura orgânica, que não aparece no texto.",
   "B": "Órfãos são citados como público prioritário, mas não há nada sobre adoção.",
   "D": "Habitação não é mencionada; as necessidades básicas aparecem ligadas a alimento e grãos.",
   "E": "A escola primária é citada para falar das crianças que recebem ajuda, não de formação de professores."},
  "O que a organização entrega todos os meses às famílias?",
  [ce(EN, GLOBAL, "Objetivo de uma ação humanitária")],
  "reconhecer o objetivo de uma organização a partir de um texto em inglês.",
  "a palavra food aparece várias vezes.",
  "E pode atrair quem lê só a expressão primary school.",
  "A H5 pede associar vocábulos e expressões ao tema; aqui o passo decisivo é ligar food, rations e hunger ao combate à fome.",
  "Peçam que a turma sublinhe todas as palavras do campo de alimentação antes de ler as alternativas.",
  "A insegurança alimentar segue sendo tema de organizações e de programas públicos.")

q("2-ingles",
  "O texto apresenta o novo **editor-chefe** da **Vogue** britânica e exemplos do que ele já fez. Pede-se **para que** se espera que a revista contribua. Observe o tipo de assunto que esses trabalhos misturam com a moda.",
  "Os exemplos unem moda e temas sociais: um ensaio com **\"ethnically diverse models\"** (modelos de etnias diversas), um vídeo sobre imigração e a frase de que o editor quer a moda como **\"a force for social change\"** (uma força de mudança social). Espera-se a **integração da moda a questões sociais e raciais**. Resposta **A**.",
  {"B": "Naomi Campbell é modelo contratada para a equipe; não há concursos.",
   "C": "O texto defende diversidade, e não padronização de desfiles.",
   "D": "Não se fala em levar a moda a países pouco retratados.",
   "E": "A origem jamaicana descreve duas contratadas e serve ao objetivo de diversificar a equipe; não vira prioridade de assunto."},
  "Que causa os três exemplos do editor têm em comum?",
  [ce(EN, GLOBAL, "Moda e diversidade")],
  "inferir uma expectativa a partir de exemplos em inglês.",
  "a palavra diversity aparece no título e no fim.",
  "E usa um detalhe verdadeiro e o amplia demais.",
  "A H8 pede reconhecer a produção cultural em língua estrangeira como representação da diversidade; aqui o passo decisivo é ver a revista como espaço de diversidade racial e social.",
  "Comparem capas de revistas de moda e discutam quem aparece nelas.",
  "A presença da diversidade na moda e na mídia segue em debate.")

q("3-ingles",
  "O enunciado destaca a palavra **rarity** (raridade) e pede **o que o texto aborda** com ela. Veja de onde se diz que a peça é uma raridade e a pergunta do título sobre as **mulheres**.",
  "Uma montagem só com mulheres **\"it's a rarity in theatre\"** (é uma raridade no teatro), e a reportagem pergunta por que as mulheres são **\"underrepresented\"** (pouco representadas) em todos os níveis. O texto destaca a **escassez de representação feminina no meio teatral**. Resposta **D**.",
  {"A": "O problema não é o público, e sim a presença de mulheres no meio teatral.",
   "B": "Roteiros de autoria feminina não são mencionados.",
   "C": "Não há menção a diretores que rejeitem personagens femininas.",
   "E": "O texto não julga o desempenho das atrizes; fala de quantas chegam a ocupar espaço."},
  "A palavra underrepresented fala de quantidade ou de qualidade?",
  [ce(EN, VOC, "Vocabulário e tema: representação feminina")],
  "associar um vocábulo em inglês ao tema do texto.",
  "o título já traz a pergunta central.",
  "E confunde pouca presença com pouco valor.",
  "A H5 pede associar vocábulos e expressões ao tema; aqui o passo decisivo é ligar rarity a underrepresented.",
  "Peçam que a turma procure créditos de peças ou filmes e conte quem ocupa cada função.",
  "A participação das mulheres em cargos de destaque segue em discussão em várias áreas.")

q("4-ingles",
  "O **anúncio** de uma companhia de água usa um banco de praça ao qual **falta quase todo o assento**. Pede-se **o objetivo** da empresa. Leia a frase na placa e relacione-a com o que foi retirado do banco.",
  "A placa diz **\"Use only what you need\"** (use só o que você precisa), assinada pela Denver Water. O banco tem assento para uma só pessoa, como quem usa apenas o necessário. A mensagem é **conscientizar sobre a necessidade de otimizar o consumo**. Resposta **D**.",
  {"A": "O banco é o suporte da mensagem; a empresa não oferece espaço publicitário.",
   "B": "A falta de partes do banco é proposital, e a frase não pede cuidado com o patrimônio.",
   "C": "O anúncio não fala em custo de publicidade.",
   "E": "Não há indício de vandalismo; o corte no banco faz parte da criação."},
  "Quantas pessoas cabem no banco, e o que isso tem a ver com a frase?",
  [ce(EN, GLOBAL, "Anúncio: texto e objeto"), c(LP, FUN, "Linguagem verbal e não verbal", "Banco como parte do anúncio")],
  "relacionar frase e objeto para identificar o objetivo de um anúncio.",
  "a assinatura Denver Water indica o assunto: água.",
  "quem vê só o banco quebrado pode pensar em vandalismo.",
  "A H7 pede relacionar um texto em língua estrangeira à sua função e ao uso social; aqui o passo decisivo é ver a peça como campanha de consumo consciente.",
  "Peçam que a turma crie outro objeto urbano que transmita a mesma frase.",
  "Campanhas de uso consciente da água costumam voltar em períodos de estiagem.")

q("5-ingles",
  "O texto imagina **mulheres** nas notas de dólar e, depois, lembra a **wage gap** (diferença salarial). Pede-se **o que o autor indica** com essa ideia. Veja o **valor impresso** na nota da imagem e o dado sobre o que as mulheres ganham.",
  "O texto diz que, por causa da diferença salarial, **\"a dollar for a woman is not the same as a dollar for a man\"** (um dólar para uma mulher não é o mesmo que para um homem) e cita 77 centavos por dólar. A nota da imagem traz **15.40**, que é 77% de 20. A nota com rosto de mulher **valeria menos** que a de um homem. Resposta **E**.",
  {"A": "O texto cita feministas para falar do tamanho da diferença salarial, sem prever luta pela ideia.",
   "B": "O presidente chamou a ideia de boa; não se fala em limitar a impressão.",
   "C": "A internet aparece como lugar das fantasias dos leitores, não de votação.",
   "D": "Há nomes citados, mas nenhuma disputa de seleção é descrita."},
  "Por que a nota da imagem vale 15.40 em vez de 20?",
  [ce(EN, GLOBAL, "Diferença salarial entre mulheres e homens")],
  "relacionar texto e imagem para entender uma crítica.",
  "a frase sobre o dólar da mulher responde quase diretamente.",
  "o número na nota exige ligar 15,40 aos 77 centavos.",
  "A H6 pede usar o inglês para ter acesso a informações e culturas; aqui o passo decisivo é entender a ironia sobre a desigualdade salarial.",
  "Calculem 77% de outras notas e discutam o que o anúncio visual quer provocar.",
  "A diferença de salários entre mulheres e homens segue sendo tema de pesquisas e leis.")

gravar()

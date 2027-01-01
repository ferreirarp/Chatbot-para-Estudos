#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 1º dia: Humanas, questões 31 a 35.

Letras resolvidas às cegas: 31 B, 32 C, 33 A, 34 B, 35 B; iguais ao banco. Imagem aberta: Q32.
32 a 35: iguais também ao Descomplica. A 31 não tem página no índice do Descomplica; usada a resolução do Memorize
Vestibular (achada em busca, letra B vista no texto).
"""
from r2016seg_D1_hum import *  # noqa: F401,F403

MEM = "https://memorizevestibular.com/blog/questoes/enem-2016-reaplicacao/dia-1-questao-20"
lote({"32": "interpretacao-da-imagem-demonstra-que-distribuicao-de-paises-onde-se-dirige-lado-direito",
      "33": "ninguem-delibera-sobre-coisas-que-nao-podem-ser-de-outro-modo-nem-sobre-que-lhe-e-impossivel-faz",
      "34": "o-movimento-negro-unificado-mnu-distingue-se-teatro-experimental-negro-ten-por-sua-critica",
      "35": "presenca-de-uma-corrente-migratoria-por-si-nao-explica-condicao-de-vida-dos-imigrantes"},
     {"mem31": ("Resolução da questão de Bobbio, ENEM 2016, 2ª aplicação (Memorize Vestibular)", MEM, "comentario")})
registrar("31", outra=("Resolução da questão de Bobbio, ENEM 2016, 2ª aplicação (Memorize Vestibular)", MEM, "comentario"))

q("31",
  "Pede-se **em que se fundamenta** a sociedade democrática, segundo Bobbio. O texto fala em unificar o que é idêntico e em eliminar discriminações aos poucos. Identifique o que os seres humanos passam a ser reconhecidos como tendo em comum.",
  "Para Bobbio, a igualdade de direitos resulta de eliminar discriminações e reconhecer uma **natureza humana comum**, acima de sexo, raça ou religião. Todos passam a ser vistos como parte de uma **mesma categoria**, a de seres humanos. Resposta **B**.",
  {"A": "O texto não fala em disciplinar a sociedade por normas; fala em reconhecer a igualdade.",
   "C": "Não há referência à falta de limites impostos pela ordem pública.",
   "D": "O processo descrito é de avanço nos direitos, e não de perda de esperança no ser humano.",
   "E": "Segurança não é mencionada; o centro do trecho é a igualdade de direitos."},
  "O que há de igual entre pessoas de sexos, raças e religiões diferentes?",
  [c("Filosofia", FILO, "Filosofia política", "Igualdade e direitos fundamentais em Bobbio"),
   c("Sociologia", SOCC, "Poder, Estado e cidadania", "Democracia")],
  "compreender a igualdade como base da democracia.",
  "a última frase do texto diz o que há de comum entre os seres humanos.",
  "a linguagem abstrata e a palavra \"diversificação\" no início podem desviar a leitura.",
  "A H24 pede relacionar cidadania e democracia; aqui o passo decisivo é ver que direitos iguais supõem reconhecer todos como iguais.",
  "Listem direitos que já foram negados a algum grupo e depois estendidos a todos.",
  "Ampliações de direitos a grupos antes excluídos continuam em discussão em vários países.",
  alunos=("mem31",))

q("32",
  "Pede-se **de quem era a influência** nas áreas marcadas no mapa. Atenção à legenda: as áreas escuras são aquelas em que o motorista se senta à direita. Localize essas áreas e pense em que império esteve presente nelas.",
  "As áreas escuras incluem as Ilhas Britânicas, a Índia, o sul e o leste da África e a Austrália, regiões que foram dominadas ou influenciadas pela **Inglaterra**. A coincidência é em grande parte, e não total: o Japão, por exemplo, também aparece. Resposta **C**.",
  {"A": "A Índia aparece entre as áreas escuras, mas ela própria esteve sob domínio inglês e não explica o conjunto.",
   "B": "A Austrália está no grupo por herança do mesmo domínio; não foi ela que o espalhou.",
   "D": "A Indonésia é um dos países marcados, mas não dominou os demais.",
   "E": "A África do Sul também foi área de domínio britânico, e não o centro da influência."},
  "Que país europeu mantinha colônias na Índia, na África e na Oceania?",
  [c("História", FOR, "Geopolítica e conflitos entre os séculos", "Herança do Império Britânico"),
   c("Geografia", REP, "Projeções cartográficas", "Leitura de mapa temático")],
  "relacionar um costume atual a uma antiga área de influência.",
  "o mapa destaca poucas áreas, quase todas ligadas ao mesmo império.",
  "A, B e E são lugares visíveis no mapa e atraem quem procura um país pintado em vez da potência que o dominou.",
  "A H7 pede identificar significados das relações de poder entre nações; aqui o passo decisivo é ver no mapa as marcas deixadas pelo domínio britânico.",
  "Procurem outras heranças coloniais visíveis hoje, como idioma, esportes e sistema de medidas.",
  "Padrões adotados por antigas potências ainda influenciam produtos e infraestrutura.")

q("33",
  "Pede-se **o que distingue a ética**, como saber prático, dos outros saberes. Acompanhe o que Aristóteles descarta (ciência e arte, no sentido de técnica) e o que ele afirma sobre deliberar, isto é, pensar antes de escolher.",
  "Aristóteles diz que a ética não é ciência (pois lida com o que pode ser diferente) nem técnica (pois agir não é produzir). Resta uma capacidade **raciocinada de agir** sobre o que é bom ou mau, escolhendo depois de deliberar. Resposta **A**.",
  {"B": "O texto diz que a sabedoria prática não pode ser ciência, então não segue padrões científicos.",
   "C": "A sabedoria prática não é só conhecer o que importa; é uma capacidade de agir.",
   "D": "O texto diz que ela não é arte (técnica), porque agir e produzir são coisas diferentes.",
   "E": "Deliberar aqui é um ato de quem age; o texto não fala de democracia nem de política estabelecida."},
  "Deliberamos sobre o que não pode mudar?",
  [c("Filosofia", FILO, "Filosofia antiga", "Sabedoria prática em Aristóteles"),
   c("Filosofia", FILO, "Ética e moral", "Deliberação e escolha")],
  "caracterizar a ética aristotélica como saber prático.",
  "o próprio trecho elimina ciência e técnica.",
  "B e D retomam as duas opções que o texto rejeita.",
  "A H23 pede analisar a importância dos valores éticos; aqui o passo decisivo é perceber que a ética trata de escolher bem com a razão.",
  "Tragam um dilema do cotidiano e listem o que está e o que não está ao alcance da escolha.",
  "Decisões que não se resolvem só com cálculo, como as de saúde, pedem esse tipo de julgamento.")

q("34",
  "Pede-se **o que o MNU pretendia** ao se afastar do TEN. Contraste as duas posições do texto diante da identidade nacional e veja que ideia o MNU decide combater como uma de suas principais bandeiras.",
  "O MNU combate a **democracia racial**, o mito de que o Brasil não é racista, porque ele serviria para sustentar a opressão. Rejeitar o mito é **denunciar que o racismo continua** nas relações sociais. Resposta **B**.",
  {"A": "O texto diz que a igualdade formal já estava na lei e que ela, junto com o mito, ajudava a esconder a desigualdade; decretar de novo não era o objetivo.",
   "C": "O MNU critica uma igualdade só no papel, e não a igualdade entre negros e brancos.",
   "D": "O movimento condena qualquer tipo de assimilação.",
   "E": "A miscigenação como marca nacional é o discurso híbrido que o MNU critica."},
  "Se alguém diz que não há racismo, o que o movimento quer mostrar?",
  [c("Sociologia", SOCC, "Relações étnico-raciais", "Crítica ao mito da democracia racial"),
   c("Sociologia", SOCC, "Movimentos sociais", "Movimento negro no Brasil")],
  "comparar estratégias de dois momentos do movimento negro.",
  "o texto nomeia o que o MNU combate.",
  "E descreve a posição criticada e pode atrair quem troca as duas organizações.",
  "A H10 pede reconhecer a dinâmica dos movimentos sociais; aqui o passo decisivo é perceber a mudança de estratégia entre 1944 e 1978.",
  "Montem um quadro com as posições do TEN e do MNU a partir do texto.",
  "O debate sobre racismo e políticas de ação afirmativa retoma essas posições.")

q("35",
  "Pede-se **que movimento migratório** o texto descreve e o que ele reflete. A última frase diz de onde as pessoas saem, para onde vão e em que situação passam a viver. O autor lembra que há causas econômicas por trás.",
  "O texto fala de pessoas **deslocadas do campo para as cidades**, obrigadas a viver em condições diferentes. É o êxodo rural, que levou muita gente aos centros urbanos e produziu o **inchaço das grandes cidades**. Resposta **B**.",
  {"A": "O deslocamento é do campo para a cidade, e não motivado por mais empregos no campo.",
   "C": "Trocas de lugar por ciclos naturais, como estações, são migrações sazonais; o texto não fala disso.",
   "D": "Ir e voltar todo dia para o trabalho é o movimento pendular.",
   "E": "Viver em deslocamento constante é nomadismo; o texto descreve uma mudança para a cidade."},
  "Como se chama a saída de pessoas do campo para a cidade?",
  [c("Geografia", EST, "A industrialização brasileira, a urbanização", "Êxodo rural")],
  "identificar o êxodo rural e seu efeito urbano.",
  "a última frase descreve o deslocamento com clareza.",
  "D e C são tipos de migração que o aluno pode confundir.",
  "A H11 pede identificar registros de práticas de grupos sociais no tempo e no espaço; aqui o passo decisivo é reconhecer o deslocamento campo-cidade descrito.",
  "Peçam que os alunos perguntem em casa de onde vieram pais e avós.",
  "As cidades brasileiras ainda lidam com efeitos desse crescimento rápido, como falta de moradia.")

gravar()

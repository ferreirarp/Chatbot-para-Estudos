#!/usr/bin/env python3
"""ENEM 2016, 2ª aplicação, 1º dia: Humanas, questões 36 a 40.

Letras resolvidas às cegas: 36 C, 37 E, 38 A, 39 A, 40 E; iguais ao banco e ao Descomplica. Imagens abertas: Q37 e Q40.
"""
from r2016seg_D1_hum import *  # noqa: F401,F403

lote({"36": "conviccoes-religiosas-dos-escravos-eram-entretanto-colocadas-duras-provas-quando-de-sua-chegada",
      "37": "o-processo-ambiental-ao-qual-charge-faz-referencia-tende-se-agravar-em-funcao-doa",
      "38": "em-antes-de-partir-uma-cuidadora-especializada-em-doentes-terminais",
      "39": "thomas-hobbes-e-john-locke-importantes-teoricos-contratualistas-discutiram-aspectos-ligados",
      "40": "forma-de-organizacao-interna-da-industria-citada-gera-seguinte-consequencia-para-mao-de-obra"},
     {"locke": ("O pensamento político de John Locke: comparação com Hobbes (Brasil Escola, monografias)",
                "https://monografias.brasilescola.uol.com.br/filosofia/o-pensamento-politico-de-john-locke.htm", "artigo")})

q("36",
  "Pede-se **para que servia o sincretismo** (a mistura de elementos de religiões diferentes) do ponto de vista dos escravizados. O texto informa que eles eram batizados à força e obrigados a seguir a religião dos senhores. Pense no que queriam proteger.",
  "Obrigados a aceitar o catolicismo, os africanos associaram orixás a santos. Assim podiam cultuar o que era seu sob uma aparência permitida, **preservando as crenças e a ligação com o sagrado**. Resposta **C**.",
  {"A": "O texto fala de uma imposição sofrida, e não de um esforço para entender a religião europeia.",
   "B": "Não há referência à busca de aceitação entre os convertidos.",
   "D": "A associação entre orixás e santos aproximou elementos, mas o objetivo descrito não era unir culturas, e sim resistir à imposição.",
   "E": "Os santos funcionavam como correspondentes dos orixás; a finalidade não era passar a adorá-los."},
  "Se um culto é proibido, como continuar a praticá-lo sem chamar atenção?",
  [c("História", DIV, "História cultural dos povos africanos", "Sincretismo religioso e resistência"),
   c("História", HISC, "Brasil Colônia", "Escravidão e religiosidade")],
  "reconhecer o sincretismo como forma de resistência cultural.",
  "o texto diz que o batismo era obrigatório.",
  "D descreve um efeito de mistura que pode ser tomado como objetivo.",
  "A H3 pede associar manifestações culturais do presente a processos históricos; aqui o passo decisivo é ligar as associações entre orixás e santos à escravidão.",
  "Conversem sobre festas locais em que santos e orixás são celebrados na mesma data, com respeito às crenças dos alunos.",
  "Religiões de matriz africana ainda sofrem intolerância, o que mantém o tema atual.")

q("37",
  "Pede-se **o que agrava** o processo mostrado, ou seja, uma causa de piora, e não um efeito. Observe o desenho do planeta em forma de cubo que derrete e a legenda \"enxugando gelo\", expressão para um esforço que não adianta.",
  "A charge trata do **aquecimento global**. \"Enxugando gelo\" sugere ações que não dão resultado. O problema tende a piorar quando os países **não se entendem** sobre os acordos climáticos, porque as emissões não são reduzidas como precisariam. Resposta **E**.",
  {"A": "A desertificação pode ser agravada pelo aquecimento, mas a charge não pergunta por ela, e ela não é o que faz o aquecimento piorar.",
   "B": "A subida do nível do mar é consequência do derretimento, e não a causa da piora.",
   "C": "Controlar de fato os gases poluentes reduziria o problema.",
   "D": "Usar mais fontes alternativas ajuda a diminuir as emissões."},
  "Qual alternativa é causa de piora, e não resultado nem solução?",
  [c("Geografia", AMB, "As questões ambientais contemporâneas", "Aquecimento global e acordos climáticos")],
  "distinguir causa, consequência e solução de um problema ambiental.",
  "C e D são claramente soluções.",
  "B atrai quem liga o gelo derretendo ao mar subindo sem reparar que se pede o agravante.",
  "A H30 pede avaliar relações entre preservação e degradação da vida no planeta; aqui o passo decisivo é ligar a falta de acordo político à continuidade do aquecimento.",
  "Classifiquem as cinco alternativas em causa, consequência ou solução.",
  "Conferências do clima continuam marcadas por divergências sobre metas e financiamento.")

q("38",
  "Pede-se **em que se baseiam** os dois padrões morais comparados, na ordem: primeiro o dos arrependimentos de hoje, depois o dos imaginados para o passado. Agrupe as frases de cada época e veja a quem cada uma dá importância.",
  "Os arrependimentos atuais falam de amigos, sentimentos e vida própria: giram em torno da **satisfação pessoal**. Os imaginados para o passado falam de pátria, Deus e patrimônio para a família: **valores tradicionais**. Resposta **A**.",
  {"B": "Não há comparação entre culturas nem diálogo entre religiões (é o sentido de ecumênico).",
   "C": "Os pacientes não falam em paz espiritual, e os valores do passado não são liberais.",
   "D": "O primeiro grupo lamenta justamente ter trabalhado demais, e não há culto a líderes.",
   "E": "Engajamento político não descreve os arrependimentos atuais, que são sobre a vida pessoal."},
  "Os arrependimentos de hoje são sobre si ou sobre a pátria e Deus?",
  [c("Filosofia", FILO, "Ética e moral", "Mudança dos valores morais")],
  "comparar valores morais de épocas diferentes.",
  "o texto apresenta as frases em dois blocos bem separados.",
  "é preciso respeitar a ordem pedida por \"respectivamente\".",
  "A H23 pede analisar a importância dos valores éticos; aqui o passo decisivo é perceber que a referência moral passou de obrigações coletivas e tradicionais para a realização pessoal.",
  "Peçam que a turma escreva, sem se identificar, o que não quer lamentar no futuro e agrupem os valores.",
  "Debates sobre excesso de trabalho e saúde mental retomam essa mudança de prioridades.")

q("39",
  "Pede-se como **Hobbes** entende o estado de natureza, isto é, a vida humana imaginada sem governo. O Texto I compara o poder do governante a um monstro bíblico muito forte. Pense no que seria tão grave para exigir esse poder.",
  "Para Hobbes, sem um poder acima de todos, cada um é ameaça para o outro: há uma **guerra de todos contra todos**, com insegurança e medo de morrer de forma violenta. Por isso as pessoas aceitam o governo forte, o Leviatã. Resposta **A**.",
  {"B": "Essa descrição, com direitos naturais como vida, liberdade e propriedade, corresponde à posição de Locke, de quem a pergunta quer diferenciar Hobbes.",
   "C": "A ideia de menoridade a ser superada por exigência moral não é a explicação de Hobbes para o estado de natureza.",
   "D": "Hobbes não explica o estado de natureza pelo pecado original.",
   "E": "Um estado feliz que a civilização destrói é o oposto do quadro que Hobbes descreve."},
  "Sem nenhuma autoridade, Hobbes imagina paz ou conflito?",
  [c("Filosofia", FILO, "Filosofia política", "Estado de natureza em Hobbes e Locke")],
  "diferenciar as concepções de estado de natureza dos contratualistas.",
  "o Texto I já aponta a necessidade de um poder muito grande.",
  "B traz uma teoria verdadeira, mas do outro autor.",
  "A H14 pede comparar pontos de vista sobre instituições; aqui o passo decisivo é contrastar a visão de Hobbes com a de Locke.",
  "Simulem uma situação sem regras e discutam se a turma tende ao conflito ou à cooperação.",
  "Discussões sobre segurança e limites do poder do Estado retomam esses autores.",
  ("locke",))

q("40",
  "Pede-se **a consequência para o trabalhador** da organização mostrada na tirinha. Leia a fala do personagem que vai se aposentar: o que ele ainda não sabe depois de trinta anos na mesma linha de montagem.",
  "Na linha de montagem, cada pessoa repete uma pequena tarefa. O personagem passou 30 anos sem saber o que estava fabricando: o trabalhador **não conhece as etapas da produção** nem o produto final. Resposta **E**.",
  {"A": "A tirinha não fala de horas de trabalho por dia.",
   "B": "A repetição sem saber o que se faz não indica trabalho de melhor qualidade.",
   "C": "O personagem ficou trinta anos na linha, o que não sugere troca constante de cargo.",
   "D": "Acidentes e prevenção não aparecem."},
  "O que o operário só vai descobrir ao caminhar até o fim da linha?",
  [c("Geografia", EST, "Diferentes formas de organização da produção", "Linha de montagem e divisão do trabalho"),
   c("Sociologia", SOCC, "Trabalho e sociedade", "Alienação na produção em série")],
  "reconhecer os efeitos da produção em linha sobre o trabalhador.",
  "a fala do personagem é direta.",
  "a questão depende só de ler a tirinha com atenção.",
  "A H16 pede identificar registros sobre técnicas na organização do trabalho; aqui o passo decisivo é ler a tirinha como registro da divisão de tarefas.",
  "Montem em grupo um objeto simples em etapas separadas e perguntem o que cada um soube do todo.",
  "Tarefas fragmentadas também existem em trabalhos por aplicativo e em centrais de atendimento.")

gravar()

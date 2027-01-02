#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Linguagens, questões 41 a 45.

Letras resolvidas às cegas: 41 D, 42 A, 43 A, 44 C, 45 A; iguais ao banco e ao Descomplica. Imagens abertas: 41, 42 e 45.
"""
from r2020dig_D1_lc import *  # noqa: F401,F403

q("41",
  "A **campanha** de trânsito brinca com o verbo **capotar**, que na fala comum também significa adormecer. Pede-se **como** ela contribui para reduzir acidentes. Leia o texto menor e note a quem ele dá a tarefa de se cuidar.",
  "A peça diz **\"Capotar só se for na cama\"**, avisa que o motorista cansado ou sob efeito de remédio **\"acaba dormindo onde não deve\"** e pede **\"durma bem\"** antes da estrada. Ela **atribui ao motorista a responsabilidade pela segurança**. Resposta **D**.",
  {"A": "Não há proibição de remédios; o alerta é sobre dirigir sob o efeito deles.",
   "B": "O conselho é dormir bem antes de viajar, sem dicas para reduzir o cansaço como objetivo central.",
   "C": "Capotar é usado no sentido de dormir, sem atribuir a capotagem a direção perigosa.",
   "E": "Velocidade não aparece."},
  "Quem a campanha quer que tome uma atitude antes de viajar?",
  [c(LP, FUN, "Linguagem verbal e não verbal", "Trocadilho com capotar")],
  "reconhecer o objetivo de uma campanha com jogo de palavras.",
  "o texto menor explica o alerta.",
  "o duplo sentido de capotar leva a C.",
  "A H2 pede usar os conhecimentos sobre linguagens para resolver problemas sociais; aqui o passo decisivo é ver a campanha como ação contra acidentes por sono.",
  "Criem outro trocadilho para um alerta de trânsito.",
  "Dirigir com sono segue sendo tema de campanhas.")

q("42",
  "O **anúncio** traz uma mão com o mapa e uma lista de **atitudes** do dia a dia. Pede-se **a que problema** ele se liga. Leia a frase do topo e veja o que as ações da lista têm em comum.",
  "O título pede **\"ajudar a preservar o planeta\"** e a lista junta água, lixo reciclável, gordura no ralo, carro e sacola. O problema que reúne tudo é a **falta de cuidado com o meio ambiente**. Resposta **A**.",
  {"B": "Os cata-ventos aparecem no desenho, mas as ações não tratam de fontes de energia.",
   "C": "Há várias dicas sobre água, mas a lista vai além dela.",
   "D": "A poluição é só um dos efeitos evitados.",
   "E": "A reciclagem é uma das oito ações."},
  "Qual alternativa cabe todas as ações da lista?",
  [c(LP, ARG, "função sociocomunicativa do gênero", "Campanha ambiental")],
  "identificar o tema geral de uma lista de ações.",
  "o título nomeia o planeta.",
  "C e E descrevem partes verdadeiras.",
  "A H2 pede usar os conhecimentos sobre linguagens para resolver problemas sociais; aqui o passo decisivo é ligar ações pontuais a um problema maior.",
  "Escolham duas ações da lista e planejem como aplicá-las na escola.",
  "A preservação ambiental segue em campanhas e políticas.")

q("43",
  "O texto fala de **robôs** em redes sociais no debate político. Pede-se **por causa de que** uso é difícil identificá-los. Procure o que o estudo diz sobre o jeito desses robôs se apresentarem e **imitarem** as pessoas.",
  "O estudo diz que os robôs **\"buscam imitar o comportamento humano e se passar como tal\"**. Para se passar por gente, usam a linguagem que as pessoas usam: **linguagens comuns**. Resposta **A**.",
  {"B": "Usar várias redes não explica por que não se percebe que é um robô.",
   "C": "As notícias falsas são efeito da ação dos robôs, não o disfarce.",
   "D": "Opiniões políticas qualquer pessoa pode ter; não é o que os esconde.",
   "E": "A falsa impressão de apoio a figuras públicas é objetivo, não a razão da dificuldade de identificação."},
  "O que um robô precisa fazer para parecer uma pessoa?",
  [c(LP, DIG, "a caracterização dos interlocutores", "Robôs em redes sociais")],
  "identificar o que torna uma tecnologia difícil de reconhecer.",
  "a frase sobre imitar humanos é direta.",
  "informações falsas é expressão marcante do texto.",
  "A H29 pede identificar as tecnologias de comunicação pela análise de suas linguagens; aqui o passo decisivo é ver a imitação da fala humana.",
  "Analisem mensagens suspeitas e listem sinais de automação.",
  "Contas automatizadas seguem preocupando nas eleições.")

q("44",
  "No trecho de **Fogo morto**, **Seu Lula** passa a mandar no engenho após a morte da senhora. Pede-se **a reação a que** o sofrimento dos escravizados é intensificado. Veja a ordem sobre as **rezas** e o que o feitor passa a fazer.",
  "Seu Lula exige ave-marias e proíbe a reza a **Cosme e Damião**: **\"Aquilo era feitiçaria\"**. Em seguida o feitor passa a castigar sem piedade. O sofrimento cresce com a **privação de crenças e práticas rituais**. Resposta **C**.",
  {"A": "Os gritos são o tom das instruções ao feitor, sem ser o centro do sofrimento.",
   "B": "D. Mariquinha é citada pela morte, e o texto não fala de saudade.",
   "D": "É D. Amélia quem recebe os pedidos de proteção; o texto não a culpa pela imposição.",
   "E": "A fama do lugar é consequência da maldade, não causa."},
  "O que os trabalhadores deixam de poder fazer?",
  [c(LP, LIT, "articulações entre os recursos expressivos", "Religiosidade e violência no engenho")],
  "reconhecer a violência contra práticas culturais em um romance.",
  "a proibição aparece antes dos castigos.",
  "o chicote chama mais atenção que a proibição das rezas.",
  "A H17 pede reconhecer valores humanos presentes no patrimônio literário; aqui o passo decisivo é ver a perda da liberdade de crença como parte da opressão.",
  "Discutam a liberdade religiosa a partir do trecho.",
  "A intolerância contra religiões de matriz africana segue sendo denunciada.",
  extra="**Observação sobre o item:** a pergunta liga o sofrimento à reação a uma prática; os castigos vêm depois da ordem no texto, sem ligação causal expressa.")

q("45",
  "O poema **(repartição)** compara o trabalho de escritório a uma máquina e mexe na **disposição** das palavras na página. Pede-se **para que** serve esse arranjo visual. Veja os trechos com palavras **grudadas** e outros com letras **espaçadas**.",
  "Há palavras coladas (**\"sem tempo\"**, **\"repetindo os mesmos\"**) e letras espalhadas (**\"um por um\"**), e os homens aparecem **inúteis**, como máquinas, sem laços. O arranjo expressa a **desumanização e a perda de identidade**. Resposta **A**.",
  {"B": "Há repetição de tarefas, mas o tom é de denúncia, não de ironia.",
   "C": "A burocracia aparece, e o arranjo atinge as pessoas, além das tarefas.",
   "D": "A alienação do funcionário é parte do quadro, mas o poema vai até a perda do humano.",
   "E": "A palavra inúteis aparece, e o poema não julga os trabalhadores como inúteis em si; descreve o que o trabalho faz deles."},
  "O que acontece com os homens do poema comparados às máquinas?",
  [c(LP, LIT, "associações entre concepções artísticas", "Poesia visual sobre o trabalho"), c(LP, TEXTO, "modos de organização", "Disposição gráfica e sentido")],
  "relacionar a forma visual ao sentido do poema.",
  "as palavras grudadas saltam aos olhos.",
  "B, C e D descrevem aspectos presentes.",
  "A H16 pede relacionar concepções artísticas e procedimentos de construção; aqui o passo decisivo é ligar o espaçamento das letras à perda de identidade.",
  "Reescrevam uma frase mudando o espaçamento e comentem o efeito.",
  "O desgaste no trabalho repetitivo segue sendo discutido.")

gravar()

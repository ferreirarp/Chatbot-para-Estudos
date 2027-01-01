#!/usr/bin/env python3
"""ENEM 2020 digital, 1º dia: Humanas, questões 86 a 90.

Letras resolvidas às cegas: 86 A, 87 D, 88 E, 89 D, 90 B; iguais ao banco e ao Descomplica. Imagem aberta: Q89.
"""
from r2020dig_D1_hum import *  # noqa: F401,F403

lote({"86": "texto-de-modo-geral-para-regiao-norte-o-fato-contundente-e-expansao-dos-padroes-motivados-pe",
      "87": "ao-mesmo-tempo-que-novas-tecnologias-inseridas-no-universo-trabalho-estao-provocando-profundas",
      "88": "no-aluir-das-paredes-no-ruir-das-pedras-no-esfacelar-barro-havia-um-longo-gemido-era-o-gemido",
      "89": "com-base-no-mapa-area-com-maior-suscetibilidade-natural-ocorrencia-de-erosao-no-brasil-e-oa",
      "90": "chamando-o-reporter-de-cidadao-em-1904-o-preto-acapoeirado-justificava-revolta-era-para-nao"})

q("86",
  "Pede-se **em que se baseia cada um** dos dois modelos do campo na Região Norte, na ordem dos textos. O primeiro fala de expansão da pecuária e grandes rebanhos; o segundo, de uma lavoura simples nas várzeas, para consumo local.",
  "O Texto I mostra a pecuária em grande escala, voltada ao mercado, que avança pelo interior do Pará. O Texto II mostra lavoura rudimentar para consumo local, completada com pesca e extração: é **subsistência**. O par é **mercado de exportação e subsistência**. Resposta **A**.",
  {"B": "Agroecologia é um modo de produzir com cuidados ambientais definidos; os textos não descrevem isso, e a grande pecuária não é agricultura familiar.",
   "C": "Arrendamento é o aluguel da terra, que não é citado; e o agronegócio estaria no primeiro texto, não no segundo.",
   "D": "Não há menção a produção orgânica nem a práticas de sustentabilidade.",
   "E": "Transumância é levar o gado de um lugar a outro conforme a estação; o segundo texto trata de lavoura, pesca e extração."},
  "Qual dos dois produz para vender em grande escala, e qual para comer?",
  [c("Geografia", EST, "Produção e transformação dos espaços agrários", "Pecuária e lavoura de subsistência na Amazônia")],
  "comparar dois modelos agrários a partir de textos.",
  "os textos contrastam tamanho do rebanho e lavoura para consumo local.",
  "o Texto I não usa a palavra exportação.",
  "A H14 pede comparar textos sobre situações histórico-geográficas; aqui o passo decisivo é opor a pecuária de mercado à lavoura de várzea.",
  "Localizem São Félix do Xingu no mapa e conversem sobre o uso da terra ao redor.",
  "A expansão das pastagens está no centro do debate sobre desmatamento na Amazônia.",
  extra_prof="**Para discutir:** o Texto I fala em expansão e em grande rebanho, sem citar exportação; a alternativa A é a única cujo par combina uma produção de mercado com a de subsistência.")

q("87",
  "Pede-se **um exemplo do paradoxo** (duas coisas que parecem se contradizer) apontado no texto. As novas tecnologias podem libertar as pessoas do trabalho repetitivo. Pense no lado ruim que essa mesma substituição pode trazer para quem trabalha.",
  "A máquina que pode livrar alguém do trabalho mecânico também pode eliminar o posto dessa pessoa. A promessa de libertação convive com o **desemprego de milhões**. Resposta **D**.",
  {"A": "Recrutar por redes sociais é um uso da tecnologia, mas não mostra a contradição entre libertar do trabalho e prejudicar o trabalhador.",
   "B": "Mudar fábricas por benefícios fiscais é uma questão de impostos, e não de tecnologia no trabalho.",
   "C": "Exigir flexibilidade é uma mudança no mercado, mas não é o reverso da libertação citada no texto.",
   "E": "A exigência de qualificação pode gerar atritos, mas o efeito que contradiz a libertação é ficar sem trabalho."},
  "Se a máquina faz o trabalho repetitivo, o que acontece com quem o fazia?",
  [c("Sociologia", SOCC, "Trabalho e sociedade", "Desemprego tecnológico")],
  "identificar o paradoxo entre tecnologia e emprego.",
  "o texto explica a possibilidade de libertar do trabalho repetitivo.",
  "várias alternativas citam mudanças reais no trabalho.",
  "A H20 pede selecionar argumentos favoráveis ou contrários às mudanças trazidas por novas tecnologias; aqui o passo decisivo é pesar o ganho contra a perda de empregos.",
  "Listem profissões que mudaram ou sumiram e outras que surgiram com a tecnologia.",
  "A inteligência artificial renovou o debate sobre o futuro dos empregos.")

q("88",
  "Pede-se **o que significava a picareta** no começo do século XX. Bilac celebra a demolição da cidade colonial, vista como suja e atrasada, em nome da higiene, do bom gosto e da arte. Pense no que se fez depois de derrubar.",
  "A picareta derruba a cidade antiga para dar lugar a uma nova, considerada moderna e limpa. O texto celebra a **reestruturação do espaço urbano**. Resposta **E**.",
  {"A": "O texto fala em cidade colonial e em atraso, e não em apagar símbolos da monarquia.",
   "B": "Restaurar é conservar os prédios antigos; o texto comemora que eles caiam.",
   "C": "A especulação imobiliária não é citada nem apontada como algo que se quisesse parar.",
   "D": "O trecho não promete moradias para quem vivia nas casas demolidas."},
  "O que se faz com um lugar depois de demolir o que havia nele?",
  [c("História", HISC, "Brasil República", "Reformas urbanas na Primeira República"),
   c("Geografia", EST, "A industrialização brasileira, a urbanização", "Reforma urbana")],
  "interpretar uma crônica sobre a reforma urbana da Primeira República.",
  "o texto opõe o passado atrasado ao novo.",
  "o vocabulário literário (aluir, opróbrio, soturno) pode atrapalhar.",
  "A H8 pede analisar a ação do Estado diante de problemas sociais; aqui o passo decisivo é ver a demolição como intervenção para remodelar a cidade.",
  "Contraponham a visão de Bilac à de quem morava nas casas derrubadas.",
  "Obras de revitalização urbana continuam a deslocar moradores de áreas centrais.")

q("89",
  "Pede-se **onde a erosão é mais provável** por causas naturais. Use a legenda: o padrão que indica o grau mais alto, extremamente forte, é o de pontos. Procure no mapa onde ele aparece e compare com as outras áreas.",
  "O grau **extremamente forte** (pontilhado) aparece numa faixa próxima ao litoral, no Sudeste e em parte do Sul. Das alternativas, a que coincide é a **faixa litorânea do Sudeste**. Resposta **D**.",
  {"A": "O interior do Norte aparece em boa parte em branco e cinza, graus mais baixos, com algumas manchas escuras.",
   "B": "A área do Pantanal não recebe o padrão mais alto.",
   "C": "O extremo oeste da Amazônia aparece em branco e cinza.",
   "E": "A Mata dos Cocais, entre o Maranhão e o Piauí, não tem o padrão pontilhado."},
  "Qual padrão da legenda representa o maior risco, e onde ele está?",
  [c("Geografia", REP, "Projeções cartográficas", "Leitura de mapa temático"),
   c("Geografia", AMB, "Relação homem-natureza", "Suscetibilidade à erosão")],
  "ler um mapa temático e localizar o grau máximo.",
  "a legenda é clara e o padrão mais alto ocupa uma faixa visível.",
  "há várias manchas escuras no interior, de grau muito forte, logo abaixo do máximo.",
  "A H6 pede interpretar representações cartográficas; aqui o passo decisivo é ligar o padrão da legenda à região no mapa.",
  "Peçam que a turma explique por que relevo inclinado e muita chuva favorecem a erosão.",
  "Deslizamentos em encostas no período de chuvas mostram a importância de mapas de risco.")

q("90",
  "Pede-se **como se caracterizou a revolta** de 1904 no Rio. O depoimento fala em mostrar que o povo não é carneiro e que o governo não pode pisar nele. Pense em quem fala e no que ele quer demonstrar ao poder.",
  "Para o entrevistado, mais que a vacina, importava não aceitar a imposição do governo. Isso mostra **resistência dos setores populares** contra a forma autoritária de agir do Estado, no episódio conhecido como **Revolta da Vacina**. Resposta **B**.",
  {"A": "Os homens da higiene, ligados à saúde, são o alvo da revolta, e não quem a incentivou.",
   "C": "O texto não mostra um plano organizado por operários; fala do povo em geral.",
   "D": "Não há menção a imigrantes nem a sobrevivência.",
   "E": "Não há referência a comerciantes."},
  "O que significa dizer que o povo não é carneiro?",
  [c("História", HISC, "Brasil República", "Revolta contra a vacinação no Rio de Janeiro"),
   c("Sociologia", SOCC, "Movimentos sociais", "Resistência popular")],
  "compreender a revolta contra a vacinação como resistência popular.",
  "a fala do entrevistado explica o motivo.",
  "a linguagem da época, com termos hoje ofensivos, precisa ser contextualizada.",
  "A H24 pede relacionar cidadania e democracia; aqui o passo decisivo é ver a revolta como exigência de respeito do Estado ao povo.",
  "Discutam a diferença entre recusar uma vacina e protestar contra a forma como o governo age.",
  "A comunicação do Estado com a população continua decisiva em campanhas de vacinação.")

# Ajuste de 01/01/2027: a página do Descomplica da Q90 mostra só a letra (título "Gabarito"); o nome "Revolta da
# Vacina" vem do blog do Descomplica (aberto e lido).
REVOLTA = "https://descomplica.com.br/blog/revolta-da-vacina/"
for _r in F["90"]["recursos"] + F["90"]["professor"]["recursos"]:
    _r["titulo"] = _r["titulo"].replace("Resolução", "Gabarito", 1)
F["90"]["professor"]["recursos"].append(
    {"titulo": "Revolta da Vacina: envolvidos, consequências e desfecho (Blog Descomplica)", "url": REVOLTA, "tipo": "artigo"})
F["90"]["fontes_consultadas"].append(REVOLTA)
_a = "a resolução publicada desta questão (ver recursos) concorda com o gabarito oficial"
assert _a in F["90"]["professor"]["analise"]
F["90"]["professor"]["analise"] = F["90"]["professor"]["analise"].replace(
    _a, "o gabarito publicado no Descomplica (ver recursos) concorda com o gabarito oficial")

gravar()

#!/usr/bin/env python3
"""ENEM 2016, 3ª aplicação (PPL), 1º dia (caderno 9, branco): fichas das questões 66 a 75 (Ciências da Natureza).

Contas conferidas em Python antes de gravar:
- Q66: 10 s / 41 passadas = 0,244 s por passada; o pé direito repete a cada 2 passadas = 0,488 s (≈ 1/2 s);
  frequência das passadas 4,1 Hz; frequência do pé direito ≈ 2,05 Hz.
- Q73: 10 mJ/s x 5 x 3 600 s = 180 J; 180 J / 90 kg = 2,0 J/kg; sem converter horas: 0,00056 J/kg;
  usando 10 J/s (mJ lido como J): 2 000 J/kg.
"""
from base import cl, salvar
from r2016rea_D1_comum import BIO, FIS, PROVA, QUI, ficha

F = {
    "66": ficha(
        66, "período da passada de um velocista",
        "Um corredor de elite percorreu **100 m em 10 s** com **41 passadas**, começando com o **pé direito**.\n\n"
        "A pergunta: qual o período de oscilação do pé direito?",
        "Cada passada dura 10/41 ≈ 0,24 s. As passadas alternam pé direito e pé esquerdo, então o **pé direito "
        "repete seu movimento a cada 2 passadas**: período ≈ 2 x 0,24 ≈ 0,49 s, ou seja, cerca de **1/2 s**. "
        "Resposta **C**.",
        {"A": "1/10 s não sai de nenhum erro simples que conferimos; seria menos da metade de uma passada.",
         "B": "1/4 s é a duração de **uma** passada (10/41 ≈ 0,24 s), que alterna os pés; o mesmo pé só repete a "
              "cada duas.",
         "D": "2 s é aproximadamente a **frequência** do pé direito (≈ 2 Hz), não o período.",
         "E": "4 s lembra a frequência das passadas (4,1 por segundo), confundida com período."},
        "Período é o tempo para o mesmo pé voltar a tocar o chão. Quantas passadas isso leva?",
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Período de um movimento periódico"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Grandezas fundamentais da mecânica: "
            "tempo, espaço, velocidade e aceleração", "Corrida de 100 m")],
        "calcular o período de um movimento periódico a partir de contagem de ciclos.",
        "os números são redondos (10 s, cerca de 40 passadas).",
        "B é a armadilha: o aluno calcula o tempo de uma passada e esquece que o pé direito só volta a cada duas.",
        "Peça aos alunos que contem as passadas numa corrida curta no pátio e calculem o período de cada pé.",
        "Análises de vídeo de velocistas (como Usain Bolt, com cerca de 41 passadas nos 100 m) usam exatamente essa conta."),
    "67": ficha(
        67, "tomate transgênico com gene antissentido",
        "Tomates produzem, depois de colhidos, uma proteína que os faz **amolecer**. Cientistas inseriram no tomateiro "
        "um **gene antissentido** (imagem espelho do gene natural) ao da enzima \"amolecedora\"; ele **bloqueou a "
        "síntese** dessa proteína.\n\n"
        "A pergunta: qual o benefício do tomate transgênico obtido?",
        "Sem a enzima que amolece, o tomate **demora mais a amolecer e a estragar**: aguenta mais tempo no transporte "
        "e na prateleira. É o **prolongamento do tempo de vida**, pela falta da proteína amolecedora. Resposta **E**.",
        {"A": "O gene antissentido bloqueia uma proteína; não acrescenta proteínas protetoras.",
         "B": "O texto não fala de pragas nem de resistência.",
         "C": "A proteína age depois da colheita; a germinação não é afetada.",
         "D": "Não há proteína \"invertida\" que endurece: a síntese da amolecedora é bloqueada, sem substituta."},
        "O gene novo bloqueou a fabricação de qual proteína? O que acontece com o tomate sem ela?",
        [cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e "
            "componentes biológicos", "Tomate Flavr Savr e RNA antissentido"),
         cl(BIO, "Moléculas, células e tecidos", "Síntese proteica", "Bloqueio da tradução")],
        "relacionar o silenciamento de um gene ao efeito no produto agrícola.",
        "o texto diz que a proteína amolecedora foi bloqueada.",
        "D imagina uma proteína nova; é preciso entender que o gene antissentido apenas impede a síntese.",
        "Explique o RNA antissentido com a analogia do zíper: duas fitas complementares se fecham e o RNA não é lido.",
        "O primeiro alimento transgênico vendido (tomate Flavr Savr, 1994) usava essa técnica.",
        extra_prof=("rnai",)),
    "68": ficha(
        68, "laser de maior frequência em mídias ópticas",
        "Em CDs, DVDs e blu-rays, o laser \"queima\" uma pequena área do disco, de tamanho **comparável ao seu "
        "comprimento de onda**, para gravar um bit. Com o tempo, a área usada por bit vem diminuindo.\n\n"
        "A pergunta: que alteração na onda do laser permitiu esse avanço?",
        "Área menor exige **comprimento de onda menor**. Como a velocidade da luz é fixa (c = λ f), comprimento de "
        "onda menor significa **frequência maior**: o CD usa infravermelho, o DVD vermelho e o blu-ray laser azul-"
        "violeta. Resposta **B**.",
        {"A": "Frequência maior significa fótons de **mais** energia (E = h f), não menos.",
         "C": "A amplitude está ligada à intensidade, não ao tamanho do ponto gravado.",
         "D": "Mais intensidade queimaria mais forte, mas não um ponto menor.",
         "E": "A velocidade da luz num meio não muda com a tecnologia do aparelho."},
        "Se o ponto gravado tem o tamanho do comprimento de onda, como deve ser o comprimento de onda para pontos menores?",
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Propagação: relação entre velocidade, frequência e "
            "comprimento de onda", "Laser do CD ao blu-ray")],
        "relacionar comprimento de onda, frequência e capacidade de armazenamento.",
        "o texto liga o tamanho da área ao comprimento de onda.",
        "A: quem não lembra E = h f pode achar que mais frequência diminui a energia.",
        "Mostre o espectro eletromagnético e localize os lasers do CD (780 nm), DVD (650 nm) e blu-ray (405 nm).",
        "O nome blu-ray vem justamente da cor azul-violeta do laser, de comprimento de onda curto."),
    "69": ficha(
        69, "fontes renováveis de energia",
        "Texto da Superinteressante: a demanda de energia cresce; é preciso buscar **fontes alternativas** que não "
        "degradem os recursos do planeta. As **fontes renováveis** estão mais perto da adoção em larga escala do que "
        "parece.\n\n"
        "A pergunta: os recursos energéticos citados vêm de onde?",
        "Fontes renováveis se recompõem na natureza em escala humana: **sol** (células solares) e **vento** "
        "(geradores eólicos). Resposta **C**.",
        {"A": "Pilhas e baterias armazenam energia; não são fonte primária.",
         "B": "Nuclear usa urânio, recurso não renovável (a hidrelétrica é renovável, mas a dupla não).",
         "D": "Termoelétricas em geral queimam combustíveis fósseis (a geotérmica é renovável, mas a dupla não).",
         "E": "Combustíveis fósseis não são renováveis (a maremotriz é, mas a dupla não)."},
        "Procure a alternativa em que **as duas** fontes sejam renováveis.",
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Fontes renováveis"),
         cl(QUI, "Energias Químicas no Cotidiano", "Impactos ambientais de combustíveis fosseis",
            "Alternativas aos combustíveis fósseis")],
        "identificar fontes renováveis de energia.",
        "solar e eólica são os exemplos mais conhecidos.",
        "B, D e E misturam uma fonte renovável com uma não renovável; é preciso checar as duas.",
        "Mapeie as usinas eólicas e solares do Brasil (Nordeste em destaque) e discuta por que estão lá.",
        "Eólica e solar já respondem por parcela crescente da eletricidade brasileira, puxadas pelo Nordeste."),
    "70": ficha(
        70, "radiação do celular e distância",
        "Celulares emitem cerca de **0,6 W**. Para atender aos limites de exposição, recomenda-se afastar o aparelho "
        "do ouvido, usar fones, viva voz ou bluetooth, porque a **intensidade da radiação decai rapidamente com a "
        "distância**.\n\n"
        "A pergunta: qual a forma mais eficiente de reduzir a exposição?",
        "Se a intensidade cai rapidamente com a distância, o melhor é deixar o aparelho **o mais longe possível do "
        "corpo**: **viva voz com o aparelho apoiado na mesa**. Resposta **E**.",
        {"A": "Com o aparelho na mão, ele fica a poucos centímetros do corpo.",
         "B": "No bolso da calça, o aparelho fica encostado no corpo.",
         "C": "No bolso da camisa, também fica encostado no corpo (perto do peito).",
         "D": "1,5 cm do ouvido é quase encostado; é a opção com maior exposição."},
        "Em qual alternativa o celular fica mais longe de qualquer parte do corpo?",
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Ondas em diferentes meios de propagação",
            "Intensidade de radiação e distância")],
        "aplicar a ideia de que a intensidade da radiação diminui com a distância.",
        "o texto já explica o princípio.",
        "A, B e C usam fones e parecem seguras, mas deixam o aparelho colado ao corpo.",
        "Use uma lanterna e uma folha para mostrar como a área iluminada cresce e o brilho cai com a distância.",
        "Os limites de exposição a radiofrequência no Brasil são definidos pela Anatel com base em recomendações internacionais."),
    "71": ficha(
        71, "feromônio sexual da traça do tomateiro",
        "Feromônio sexual usado contra o inseto do tomate: cadeia carbônica **normal** (sem ramificações), com três "
        "duplas ligações (duas **cis** e uma **trans**, a mais próxima do grupo funcional) e terminada em "
        "**-OCOCH₃** (função **éster**, um acetato). O substituto deve manter **função orgânica, cadeia normal e "
        "isomeria geométrica**.\n\n"
        "A pergunta: qual fórmula é o substituto adequado?",
        "Compare cada alternativa com os três critérios: **A** termina em -COCH₃ (cetona); **B** tem um grupo metil "
        "(cadeia ramificada); **C** tem a terceira dupla em **cis** (muda a isomeria); **D** tem -O- no meio da cadeia "
        "e -COCH₃ (éter e cetona). **E** é éster (-OCOCH₃), cadeia normal, duplas cis, cis e trans como no original "
        "(a cadeia só tem um carbono a mais). Resposta **E**.",
        {"A": "Termina em -COCH₃, grupo de cetona: perdeu a função éster.",
         "B": "Tem uma ramificação (metil) perto do éster: a cadeia deixou de ser normal.",
         "C": "A dupla mais próxima do éster é cis, mas no original é trans: mudou a isomeria geométrica.",
         "D": "Tem um oxigênio entre carbonos (éter) e termina em -COCH₃: mudou a função."},
        "Verifique um critério de cada vez: o grupo do fim (éster?), ramificações (cadeia normal?) e a forma de cada dupla (cis ou trans?).",
        [cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Ésteres e isomeria geométrica em feromônios"),
         cl(QUI, "Compostos de Carbono", "Características gerais dos compostos orgânicos", "Cadeia normal x ramificada")],
        "reconhecer função orgânica, tipo de cadeia e isomeria cis-trans em fórmulas de linha.",
        "eliminar por partes: cada alternativa errada falha num critério só.",
        "C é a mais traiçoeira: só a dupla da direita mudou de trans para cis.",
        "Monte as moléculas com modelos (ou massinha e palitos) e mostre a diferença entre cis e trans.",
        "Armadilhas com feromônio são usadas no manejo integrado de pragas, reduzindo o uso de inseticidas.",
        extra_prof=("ag16p_quim",)),
    "72": ficha(
        72, "tirinha do polvo que solta tinta",
        "Tirinha: uma mulher estende um lençol e reclama: \"Meu filho anda fazendo xixi na cama!\". A vizinha, um "
        "**polvo** (molusco) estendendo um lençol manchado de preto, responde: \"Sorte sua! O meu está **soltando "
        "tinta preta**!\"\n\n"
        "A pergunta: o processo mencionado pelo molusco está relacionado a que mecanismo?",
        "Polvos e lulas (cefalópodes) liberam uma **nuvem de tinta** escura quando ameaçados: ela confunde o predador "
        "e dá tempo para a fuga. É um mecanismo de **defesa**. Resposta **A**.",
        {"B": "A tinta não é resíduo do metabolismo; é produzida por uma glândula específica (bolsa de tinta).",
         "C": "A tinta não tem relação com o transporte de sangue.",
         "D": "O polvo se locomove por jato d'água, mas a tinta não serve para isso.",
         "E": "A tinta não participa da reprodução."},
        "Quando um polvo solta tinta na natureza? Do que ele está fugindo?",
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses "
            "organismos a diferentes ambientes", "Defesa dos cefalópodes")],
        "reconhecer a liberação de tinta dos cefalópodes como mecanismo de defesa.",
        "o humor da tirinha compara a tinta com xixi, mas o conhecimento sobre polvos resolve.",
        "B pode atrair pela comparação com o xixi (excreção) feita na própria tirinha.",
        "Mostre vídeos de polvos soltando tinta e camuflando-se e liste outras defesas animais.",
        "A tinta de lula é usada na culinária e estudada por suas substâncias, como a melanina."),
    "73": ficha(
        73, "dose de radiação absorvida por um técnico",
        "Quadro de efeitos de radioexposição aguda: **infraclínica** (menos de 1 J/kg), **reações gerais leves** "
        "(1 a 2 J/kg), **DL₅₀** (4 a 4,5 J/kg), **pulmonar** (8 a 9 J/kg), **cerebral** (mais de 10 J/kg). Um "
        "técnico de **90 kg** ficou **5 horas** exposto a uma fonte de raios X de **10 mJ/s**, absorvendo toda a "
        "radiação.\n\n"
        "A pergunta: que forma de sintoma ele apresenta?",
        "Energia: 10 x 10⁻³ J/s x (5 x 3 600 s) = 180 J. Dose = 180 J / 90 kg = **2 J/kg**: faixa das **reações "
        "gerais leves**. Resposta **E**.",
        {"A": "DL₅₀ exige 4 a 4,5 J/kg, o dobro do recebido; não achamos erro simples que leve a esse valor.",
         "B": "Cerebral (mais de 10 J/kg) aparece se 10 mJ/s for lido como 10 J/s: 2 000 J/kg.",
         "C": "Pulmonar exige 8 a 9 J/kg, quatro vezes o recebido; nenhum erro simples conferido leva a esse valor.",
         "D": "Infraclínica (menos de 1 J/kg) aparece se as 5 horas não forem convertidas em segundos (0,00056 J/kg)."},
        "Energia = potência x tempo (em segundos). Depois divida pela massa e procure a faixa no quadro.",
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Dose absorvida (J/kg)"),
         cl(QUI, "Transformações Químicas e Energia", "Conceitos fundamentais da radioatividade",
            "Efeitos biológicos da radiação ionizante")],
        "calcular dose absorvida e interpretar seus efeitos numa tabela.",
        "a conta é potência x tempo / massa.",
        "as conversões (mJ para J, horas para segundos) levam aos distratores B e D.",
        "Discuta a unidade gray (1 Gy = 1 J/kg) e por que o técnico de raios X usa avental de chumbo e dosímetro.",
        "O acidente com césio-137 em Goiânia (1987) é o maior acidente radiológico do Brasil e ilustra os efeitos da tabela.",
        extra_prof=("rad_em",)),
    "74": ficha(
        74, "tampão carbonato-bicarbonato nos oceanos",
        "Os oceanos têm alta concentração de íons e pH entre 8,0 e 8,3, com o equilíbrio **HCO₃⁻ ⇌ CO₃²⁻ + H⁺**. "
        "Os rios têm poucos íons e pH perto de 6. Mudanças de pH alteram a composição química das águas.\n\n"
        "A pergunta: por que a composição dos oceanos é menos afetada por efluentes ácidos?",
        "O par **bicarbonato/carbonato** funciona como **tampão**: o H⁺ adicionado é consumido pelo carbonato "
        "(CO₃²⁻ + H⁺ → HCO₃⁻), e o pH quase não muda. Resposta **E**.",
        {"A": "O cloreto de sódio é um sal neutro; não neutraliza ácidos.",
         "B": "Os oceanos têm muito mais água que os rios; e a quantidade de água não explica a resistência ao pH.",
         "C": "O pH dos oceanos (8,0 a 8,3) é básico, não ácido.",
         "D": "Adicionar ácido desloca o equilíbrio para a esquerda: forma-se bicarbonato, não carbonato."},
        "O que acontece com o equilíbrio HCO₃⁻ ⇌ CO₃²⁻ + H⁺ quando se adiciona H⁺?",
        [cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. "
            "Solubilidade dos sais e hidrólise", "Sistema-tampão carbonato-bicarbonato"),
         cl(QUI, "Transformação Química e Equilíbrio", "Fatores que alteram o sistema em equilíbrio",
            "Princípio de Le Chatelier")],
        "explicar a resistência do oceano à acidificação pelo sistema-tampão.",
        "o texto já mostra o equilíbrio entre carbonato e bicarbonato.",
        "D aplica Le Chatelier ao contrário.",
        "Compare a variação de pH ao pingar vinagre em água destilada e em água com bicarbonato de sódio.",
        "A absorção de CO₂ pelos oceanos está consumindo esse tampão (acidificação oceânica), ameaçando corais.",
        extra_prof=("ag16p_quim",)),
    "75": ficha(
        75, "sistemas agroflorestais",
        "Texto: modelos agrícolas convencionais têm degradado os recursos naturais nos trópicos. Pela legislação, os "
        "**sistemas agroflorestais (SAFs)** associam plantas lenhosas perenes a plantas herbáceas, arbustivas, "
        "arbóreas, culturas agrícolas e forrageiras numa mesma área, com **alta diversidade de espécies** e "
        "interações.\n\n"
        "A pergunta: por que os SAFs são adotados como estratégia de manejo ambiental?",
        "O SAF imita a floresta: várias espécies juntas protegem o solo, reciclam nutrientes e diversificam a renda. "
        "Ele **permite usar o solo com culturas diversas**. Resposta **D**.",
        {"A": "O texto não fala em plantas exóticas; SAFs costumam valorizar espécies nativas.",
         "B": "É o contrário: o SAF é a alternativa à monocultura.",
         "C": "O texto não menciona transgênicos.",
         "E": "Plantas lenhosas fazem parte do sistema, mas o objetivo não é adaptá-las; é a diversidade."},
        "Qual a palavra que mais se repete na definição de SAF? (Dica: diversidade.)",
        [cl(BIO, "Ecologia e ciências ambientais", "Conservação e recuperação de ecossistemas", "Sistemas agroflorestais"),
         cl(BIO, "Qualidade de vida das populações humanas", "Aspectos biológicos do desenvolvimento sustentável",
            "Agricultura sustentável")],
        "reconhecer a diversidade de culturas como base dos sistemas agroflorestais.",
        "a definição já fala em alta diversidade.",
        "B é o oposto do texto; C e E trazem elementos que não estão nele.",
        "Visite (ou veja vídeos de) uma agrofloresta e compare com uma monocultura de soja ou cana.",
        "Agroflorestas de cacau na Bahia e no Pará (cabruca) unem produção e conservação da floresta.",
        extra_prof=("restauracao",)),
}

salvar(PROVA, F)

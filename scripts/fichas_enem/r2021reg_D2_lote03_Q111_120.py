#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 111 a 120."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/segundo-dia/{s}/"
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/{s}.php"

# Endereços das resoluções que apareceram nas buscas desta sessão
SLUG = {
    111: "para-completar-acao-proposta-no-ambiente-escolar-o-que-falta-ser-inserido-no-planejamento",
    112: "qual-procedimento-biotecnologico-previo-e-recomendado-nessa-situacao",
    113: "reacao-de-reducao-cobre-ocorre-na-etapa",
    114: "qual-regiao-especifica-sistema-nervoso-coordena-essa-resposta",
    115: "ordem-crescente-da-mais-economica-para-menos-economica-e",
    116: "o-teste-positivo-sera-observado-com-o-pesticida",
    117: "o-biocombustivel-que-se-refere-o-texto-e-o",
    118: "forma-de-combate-relatada-tem-como-atividade-oa",
    119: "qual-especie-corresponde-ao-objetivo-proposto",
    120: "em-qual-faixa-espectro-visivel-os-carotenos-absorvem-majoritariamente",
}
AGS = {
    111: "ecologia-1/02-enem-2021-uma-escola-iniciou-o-processo-educativo-para-implantacao-da-coleta-seletiva-e-destino",
    112: "biotecnologia-1/01-enem-2021-os-bufalos-sao-animais-considerados-rusticos-pelos-criadores-e-por-isso-sao-deixados-no-campo-sem",
    114: "fisiologia/01-enem-2021-um-dos-exames-clinicos-mais-tradicionais-para-medir-a-capacidade-reflexa-dos-individuos-e-o-exame-do",
    117: "biotecnologia-1/02-enem-2021-com-o-aumento-da-populacao-de-suinos-no-brasil-torna-se-necessaria-a-adocao-de-metodos-para-reduzir",
    118: "ecologia-1/03-enem-2021-a-curcumina-uma-das-substancias-que-confere-a-cor-alaranjada-ao-acafrao-pode",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} da prova azul do 2º dia do ENEM 2021 (Descomplica)", DESC.format(s=s), "comentario")
for n, s in AGS.items():
    novo(f"ag{n}", f"Questão {n} do ENEM 2021 resolvida (Projeto Agatha)", AG.format(s=s), "comentario")
novo("ass120", "Questão 120, caderno azul do ENEM 2021, dia 2 (Plataforma Assaad)",
     "https://plataformaassaad.com.br/questao-120-caderno-azul-do-enem-2021-dia-2/", "comentario")
novo("agatha_qui21", "Química no ENEM 2021: questões (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2021.php", "comentario")
novo("agatha_termo", "Termologia I: questões resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/simulado/termologia-1.php", "comentario")
novo("agatha_oxirred", "Oxidação e redução: questões do ENEM (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/quimica-3/oxirreducao/oxidacao-e-reducao.php", "comentario")
novo("agatha_metano", "Gás metano: questões do ENEM (Projeto Agatha)",
     "https://www.projetoagathaedu.com.br/questoes-enem/quimica-3/ambiental/gas-metano.php", "comentario")
novo("agatha_funcoes", "Funções orgânicas I: questões do ENEM (Projeto Agatha)",
     "https://www.projetoagathaedu.com.br/questoes-enem/quimica-2/organica/funcoes-organicas-1.php", "comentario")
novo("qc115", "Questão do ENEM 2021 sobre panelas e condução de calor (QConcursos)",
     "https://www.qconcursos.com/questoes-do-enem/questoes/31ab3c3e-57", "comentario")
novo("profez111", "Coleta seletiva na escola: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/biologia/uma-escola-iniciou-o-processo-educativo-para-implantacao-da-coleta-seletiva-e-destino-de-materiais-2", "comentario")
novo("profez119", "Madeira para construção: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/biologia/com-o-objetivo-de-identificar-a-melhor-especie-produtora-de-madeira-para-construcao-com-resistencia", "comentario")
novo("profez120", "Cor das folhas no outono: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/biologia/no-outono-as-folhas-de-arvores-mudam-de-cor-de-verde-para-tons-de-amarelo-2", "comentario")
novo("ufpr_histol", "Histologia vegetal (apostila de morfologia vegetal, UFPR)", "https://docs.ufpr.br/~marcia/apmorf/histol.pdf", "apostila")
novo("kenhub_reflexo", "Reflexo medular (Kenhub)", "https://www.kenhub.com/pt/library/anatomia/reflexo-medular", "artigo")
novo("msd_reflexos", "Como avaliar reflexos (Manual MSD)", "https://www.msdmanuals.com/pt/profissional/neurologia/exame-neurológico/como-avaliar-reflexos", "artigo")
novo("ecycle_curcumina", "Pesquisa aponta que composto do açafrão-da-índia pode ser aliado no combate à dengue (eCycle)",
     "https://www.ecycle.com.br/dengue-pesquisa-combate-aedes-aegypti-larva-mosquito-da-dengue-chikungunia-solucao-raiz-acafrao-da-india-corante-curcumina-vida-saudavel-combate-fungos-contaminacao-bucal-ulcera/amp/", "artigo")
novo("ufrgs_catadores", "Catadores: essenciais para a economia e o meio ambiente (UFRGS)",
     "https://www.professor.ufrgs.br/dagnino/files/descarte_2021_catadores_essenciais_para_a_economia_e_o_meio_ambiente.pdf", "artigo")
novo("embrapa_suinos", "Documento da Embrapa sobre dejetos de suínos e biogás",
     "https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1149613/1/DOC-49-final-1.pdf", "artigo")


def fontes(n, *extra):
    f = [DESC.format(s=SLUG[n])]
    if n in AGS:
        f.append(AG.format(s=AGS[n]))
    return tuple(f) + extra


F = {
    "111": mc(
        "Uma escola quer implantar a **coleta seletiva**. O plano já prevê: (1) sensibilizar a comunidade escolar; (2) capacitar o pessoal da limpeza; (3) distribuir coletores de recicláveis pelos ambientes.\n\nA pergunta: o que falta no planejamento para completar a ação dentro da escola?",
        "O plano cobre a **separação** do material, mas não diz **para onde ele vai** depois. Sem alguém que recolha e encaminhe os recicláveis, o material separado acaba indo para o lixo comum, e todo o esforço se perde.\n\nPor isso falta **firmar parceria com a prefeitura ou com uma cooperativa de catadores** para o recolhimento e a destinação adequada. Resposta **B**.",
        {"A": "Sensibilizar bairros vizinhos amplia a ação para fora da escola; o enunciado pede o que falta para completar a ação **no ambiente escolar**.",
         "C": "Visitar o lixão é uma atividade educativa, que entra no item 1 (sensibilização); não resolve o destino do material separado.",
         "D": "Divulgar a coleta não completa o processo; anunciar algo que ainda não tem destino pode até gerar descrédito.",
         "E": "Receber recicláveis da população aumentaria o volume de material, sem resolver para onde ele vai."},
        "Coleta seletiva tem três partes: **separar**, **recolher** e **destinar**. Veja qual delas o plano esqueceu.",
        [rec("desc111", "correta", "Descomplica"), rec("ag111", "analise", "Projeto Agatha"), rec("profez111", "D", "Profez")],
        [cl(BIO, "Ecologia e ciências ambientais", "Tecnologias ambientais", "Coleta seletiva e destinação de recicláveis"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Gestão de resíduos sólidos e cooperativas de catadores")],
        "**Objetivo:** completar um plano de intervenção ambiental identificando a etapa que falta.\n\n**O que facilita:** a palavra \"destino\" aparece logo na primeira linha do texto.\n\n**O que dificulta:** todas as alternativas descrevem ações positivas; é preciso perceber qual delas fecha o ciclo.\n\n**Dados do INEP:** H4 (avaliar propostas de intervenção no ambiente); fácil.",
        "Faça um levantamento real: a cidade tem coleta seletiva? Há cooperativas de catadores? Os alunos podem mapear o caminho do lixo da escola até o destino final e propor o plano completo.",
        "A Política Nacional de Resíduos Sólidos prevê a inclusão das cooperativas de catadores na coleta seletiva; elas são responsáveis por boa parte do material reciclado no país.",
        recp("desc111", "ag111", "ufrgs_catadores"),
        fontes(111)),
    "112": mc(
        "Búfalos costumam ser criados soltos, **sem controle reprodutivo**. Isso favorece cruzamentos entre parentes (**consanguinidade**) e o aparecimento de doenças como **albinismo** e defeitos cardíacos. Separar os animais adequadamente reduziria esses problemas.\n\nA pergunta: que procedimento biotecnológico **prévio** é recomendado?",
        "Doenças como o albinismo são, em geral, **recessivas**: aparecem quando o filhote recebe duas cópias do alelo defeituoso. Isso fica muito mais provável quando os pais são **parentes**.\n\nPara separar os animais de forma adequada, é preciso **saber** quem é parente de quem e quem carrega alelos indesejáveis. O **mapeamento genético** (análise do DNA dos animais) dá essa informação e permite planejar os cruzamentos. Resposta **E**.",
        {"A": "Transgenia insere genes de outra espécie; não ajuda a escolher quais animais cruzar.",
         "B": "Terapia gênica tenta corrigir genes em indivíduos já doentes; não é um procedimento **prévio** para evitar o problema no rebanho.",
         "C": "Vacina de DNA protege contra doenças infecciosas; as doenças citadas são hereditárias.",
         "D": "Clonagem copiaria o genoma de um animal, inclusive seus alelos defeituosos, e reduziria ainda mais a variabilidade."},
        "Consanguinidade aumenta doenças **recessivas**. A solução prévia é **conhecer** o genoma dos reprodutores para evitar cruzamentos de risco.",
        [rec("desc112", "correta", "Descomplica"), rec("ag112", "analise", "Projeto Agatha")],
        [cl(BIO, "Moléculas, células e tecidos", "Aplicações de tecnologias relacionadas ao DNA a investigações científicas, determinação da paternidade, investigação criminal e identificação de indivíduos", "Mapeamento genético para controle reprodutivo de rebanhos"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Consanguinidade e doenças recessivas (albinismo)")],
        "**Objetivo:** escolher a biotecnologia adequada para evitar doenças hereditárias por consanguinidade.\n\n**O que facilita:** a palavra \"prévio\" exclui tratamentos (terapia gênica) e a vacina não tem relação com o problema.\n\n**O que dificulta:** quase nada; foi uma das questões mais fáceis da prova.\n\n**Dados do INEP:** H11 (compreender o uso de biotecnologias e suas implicações); \"para não zerar\" (nota 419).",
        "Use um heredograma com casamento entre primos para mostrar como aumenta a chance de um filho aa. Depois compare com a prática de testes genéticos em bovinos e cães de raça.",
        "Associações de criadores de bovinos e búfalos usam testes de DNA para confirmar paternidade e identificar portadores de doenças genéticas antes de escolher os reprodutores.",
        recp("desc112", "ag112"),
        fontes(112)),
    "113": mc(
        "No **ciclo do cobre**, o cobre metálico passa por cinco etapas e volta ao estado inicial:\n- I: Cu + HNO₃ → Cu(NO₃)₂\n- II: Cu(NO₃)₂ + NaOH → Cu(OH)₂\n- III: Cu(OH)₂ aquecido → CuO\n- IV: CuO + H₂SO₄ → CuSO₄\n- V: CuSO₄ + Zn, HCl → Cu\n\nA pergunta: em qual etapa ocorre a **redução** do cobre?",
        "Acompanhe o número de oxidação (Nox) do cobre:\n- Cu (0) → Cu(NO₃)₂ (+2): **oxidação** (etapa I).\n- II, III e IV: o cobre fica em **+2** o tempo todo (precipitação, desidratação, reação ácido-base).\n- V: CuSO₄ (+2) → Cu (0): o cobre **ganha 2 elétrons**, que vêm do zinco. É a **redução**.\n\nResposta **E**.",
        {"A": "Na etapa I o cobre vai de 0 a +2: perde elétrons, ou seja, **oxida**. É o contrário do pedido.",
         "B": "Na etapa II ocorre precipitação do hidróxido (dupla troca); o Nox do cobre continua +2.",
         "C": "Na etapa III o hidróxido perde água e vira óxido; o cobre continua +2.",
         "D": "Na etapa IV o óxido reage com ácido (reação ácido-base); o cobre continua +2."},
        "Redução = **Nox diminui** (ganho de elétrons). Calcule o Nox do elemento em cada etapa.",
        [rec("desc113", "correta", "Descomplica"), rec("agatha_oxirred", "analise", "Projeto Agatha")],
        [cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Número de oxidação do cobre no ciclo do cobre"),
         cl(QUI, "Materiais, suas propriedades e usos", "Ferro, cobre e alumínio", "Reações do cobre e de seus compostos")],
        "**Objetivo:** reconhecer redução pela variação do Nox.\n\n**O que facilita:** só duas etapas mudam o Nox do cobre (I e V).\n\n**O que dificulta:** confundir oxidação com redução leva à alternativa A.\n\n**Dados do INEP:** H24 (utilizar códigos e nomenclatura da química); mediana.",
        "Mostre a etapa V em sala: um prego (ferro) ou uma placa de zinco mergulhado em solução de sulfato de cobre fica coberto de cobre avermelhado. Peça que os alunos escrevam as semirreações.",
        "A recuperação de cobre de sucata eletrônica e de resíduos industriais usa reações de oxirredução semelhantes; o cobre é um dos metais mais reciclados do mundo.",
        recp("desc113", "agatha_oxirred"),
        fontes(113)),
    "114": mc(
        "No exame do **reflexo patelar**, o médico bate com um martelinho logo abaixo da patela (no joelho), e a perna se levanta sozinha.\n\nA pergunta: que região do sistema nervoso coordena essa resposta?",
        "O reflexo patelar é um **arco reflexo simples**: o estímulo chega por um neurônio sensitivo à **medula espinhal**, que manda a resposta direto ao músculo da coxa por um neurônio motor. A informação **não precisa passar pelo encéfalo**; por isso a resposta é rápida e involuntária.\n\nResposta **B** (medula).",
        {"A": "A ponte fica no tronco encefálico e participa do controle da respiração e da comunicação entre partes do encéfalo; não coordena o reflexo patelar.",
         "C": "O cerebelo coordena o equilíbrio e a precisão de movimentos voluntários; o reflexo patelar acontece sem ele.",
         "D": "O hipotálamo regula temperatura, fome, sede e hormônios; não coordena reflexos medulares.",
         "E": "A neuro-hipófise armazena e libera hormônios (ocitocina e ADH); não participa de reflexos motores."},
        "Reflexo rápido, involuntário, sem passar pelo cérebro: **arco reflexo medular**.",
        [rec("desc114", "correta", "Descomplica"), rec("ag114", "analise", "Projeto Agatha"), rec("kenhub_reflexo", "dica", "Kenhub")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Arco reflexo medular: reflexo patelar")],
        "**Objetivo:** identificar o centro do arco reflexo.\n\n**O que facilita:** é um exemplo clássico de livro didático.\n\n**O que dificulta:** o cerebelo (C) atrai quem associa qualquer movimento a ele.\n\n**Dados do INEP:** H14 (identificar padrões em fenômenos e processos vitais); difícil.",
        "Faça o teste em sala, em duplas (com a mão de lado, sem força). Depois peça que tentem **impedir** o reflexo: a dificuldade mostra que ele não depende da vontade. Desenhe o arco reflexo no quadro.",
        "O exame de reflexos faz parte da avaliação neurológica de rotina; reflexos ausentes ou exagerados ajudam a localizar lesões na medula ou nos nervos.",
        recp("desc114", "kenhub_reflexo", "msd_reflexos"),
        fontes(114)),
    "115": mc(
        "A taxa de condução de calor numa panela é ΔQ/Δt = k·A·ΔT/d. Para panelas de dois materiais, ΔQ/Δt = A·ΔT/(d₁/k₁ + d₂/k₂). Condutividades: alumínio k = 20, ferro k = 8, aço k = 5 e cobre k = 40 (W/m·K). Comparam-se panelas de **ferro**, de **alumínio** e uma de **metade cobre e metade aço**, todas com a mesma espessura total d e a mesma área.\n\nA pergunta: qual é a ordem da mais econômica (conduz mais calor) para a menos econômica?",
        "Com A, ΔT e d iguais, basta comparar a condutividade **efetiva** de cada panela.\n\n- Alumínio: 20.\n- Ferro: 8.\n- Cobre-aço (d₁ = d₂ = d/2): 1/k_ef = 0,5/40 + 0,5/5 = 0,0125 + 0,1 = 0,1125 → **k_ef ≈ 8,9**.\n\nOrdem: alumínio (20) > cobre-aço (8,9) > ferro (8). Resposta **B**.\n\nA camada de aço (ruim condutora) \"segura\" o calor: o cobre quase não ajuda, porque em série a camada pior manda.",
        {"A": "Põe o cobre-aço em primeiro porque faz a **média simples** das condutividades: (40 + 5)/2 = 22,5, maior que 20. Em camadas sobrepostas, as resistências térmicas se **somam**; não se tira média de k.",
         "C": "Corresponde a usar a espessura inteira em cada camada (1/k_ef = 1/40 + 1/5 → k_ef ≈ 4,4) e ainda ordenar do **menor** para o maior valor: cobre-aço (4,4), ferro (8), alumínio (20).",
         "D": "Sai de esquecer o fator 1/2 das espessuras: 1/k_ef = 1/40 + 1/5 → k_ef ≈ 4,4, que põe o cobre-aço em último. Cada camada tem só **metade** da espessura.",
         "E": "É a ordem crescente com a média simples (ferro 8, alumínio 20, cobre-aço 22,5): inverte a ordem pedida e ainda usa a média errada."},
        "Camadas em sequência funcionam como **resistores em série**: some d/k de cada camada. A camada de pior condutividade domina.",
        [rec("desc115", "correta", "Descomplica"), rec("qc115", "analise", "QConcursos"), rec("agatha_termo", "dica", "Projeto Agatha")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Condução do calor", "Lei de Fourier com duas camadas em série"),
         cl(FIS, "O calor e os fenômenos térmicos", "Aplicações e fenômenos térmicos de uso cotidiano", "Escolha do material de panelas e economia de gás")],
        "**Objetivo:** aplicar a lei de condução com duas camadas e comparar materiais.\n\n**O que facilita:** a fórmula vem pronta no enunciado.\n\n**O que dificulta:** a tentação de fazer a média das condutividades (A, conta conferida: 22,5 > 20) e o trabalho com frações. Errar o fator 1/2 leva a D (k ≈ 4,4).\n\n**Dados do INEP:** H23 (avaliar possibilidades de geração, uso ou transformação de energia); difícil.",
        "Faça a analogia elétrica: d/k é a \"resistência térmica\". Compare com dois resistores em série, um de 1 Ω e outro de 100 Ω: o total é dominado pelo maior. Discuta por que panelas de aço inox costumam ter fundo de cobre ou alumínio **espesso**.",
        "Panelas de inox com fundo triplo (aço-alumínio-aço) existem justamente porque o aço sozinho conduz mal; o núcleo de alumínio espalha o calor.",
        recp("desc115", "qc115", "agatha_termo"),
        fontes(115, "https://www.qconcursos.com/questoes-do-enem/questoes/31ab3c3e-57")),
    "116": mc(
        "Pesticidas contaminam águas subterrâneas. A figura mostra cinco deles (I a V). O **hidróxido de sódio** identifica um deles por uma reação **ácido-base de Brönsted-Lowry**.\n- I: ureia substituída (diuron), com anel aromático clorado.\n- II: anel piridínico e grupo nitroimino (imidacloprida).\n- III: dois anéis aromáticos clorados, cada um com **–OH ligado ao anel** (hexaclorofeno).\n- IV: sulfona com dois iodos.\n- V: éteres e silício.\n\nA pergunta: com qual pesticida o teste dá positivo?",
        "Pela teoria de Brönsted-Lowry, ácido é quem **doa H⁺** e base é quem **recebe**. O NaOH é uma base forte, então só reage com um composto que seja **ácido** de verdade.\n\nO pesticida **III** tem grupos **–OH ligados ao anel aromático**: são **fenóis**. Fenóis são ácidos fracos (bem mais ácidos que álcoois), e os cloros no anel aumentam ainda mais essa acidez. Eles reagem com NaOH formando fenóxido e água. Resposta **C**.",
        {"A": "O diuron é uma ureia (amida): o H do N–H é muito pouco ácido e não reage com NaOH num teste simples.",
         "B": "O N–H da imidacloprida também é muito pouco ácido; o composto não tem grupo ácido como –COOH ou fenol.",
         "D": "A sulfona não tem hidrogênio ácido relevante para reagir com NaOH num teste qualitativo.",
         "E": "Tem éteres (C–O–C), anéis aromáticos e silício, mas nenhum hidrogênio ácido."},
        "NaOH revela **ácidos**: procure –COOH ou **–OH ligado a anel aromático (fenol)**.",
        [rec("desc116", "correta", "Descomplica"), rec("agatha_funcoes", "analise", "Projeto Agatha"), rec("agatha_qui21", "dica", "Projeto Agatha")],
        [cl(QUI, "Água", "Conceitos de ácidos e base", "Ácidos e bases de Brönsted-Lowry: acidez dos fenóis"),
         cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Reconhecimento de fenol, amida, éter e sulfona"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição e tratamento de água", "Pesticidas em águas subterrâneas")],
        "**Objetivo:** reconhecer a função ácida (fenol) entre várias estruturas.\n\n**O que facilita:** só uma estrutura tem –OH.\n\n**O que dificulta:** as moléculas são grandes e cheias de halogênios; o aluno precisa saber que fenol é ácido e que N–H de amida não reage com NaOH.\n\n**Dados do INEP:** H19 (avaliar métodos, processos ou procedimentos das ciências naturais); dificílima (nota 776).",
        "Monte uma tabela de acidez: álcool < água < fenol < ácido carboxílico. Peça que os alunos circulem os grupos funcionais de cada pesticida da questão e decidam quais reagiriam com NaOH e com NaHCO₃.",
        "Pesticidas persistentes ainda aparecem em análises de água subterrânea em áreas agrícolas.",
        recp("desc116", "agatha_funcoes"),
        fontes(116)),
    "117": mc(
        "Os dejetos de suínos são **200 vezes mais poluentes** que o esgoto doméstico. Usá-los como matéria-prima de combustível diversifica a matriz energética e preserva recursos hídricos.\n\nA pergunta: de que biocombustível o texto fala?",
        "Dejetos animais são matéria orgânica úmida. Num **biodigestor** (tanque fechado, sem oxigênio), bactérias anaeróbias decompõem esse material e liberam uma mistura de gases rica em **metano (CH₄)**: o **biogás**. Ele pode ser queimado para gerar calor ou eletricidade, e o resíduo vira biofertilizante. Resposta **B**.",
        {"A": "O etanol vem da fermentação de açúcares (cana, milho), não da digestão de dejetos.",
         "C": "Butano é componente do gás de cozinha (GLP), obtido do petróleo; não é biocombustível.",
         "D": "O metanol é produzido principalmente a partir de gás natural; não é o produto da decomposição dos dejetos.",
         "E": "O biodiesel é feito de óleos vegetais ou gorduras por transesterificação, não de dejetos."},
        "Dejeto/lixo orgânico + ausência de oxigênio + bactérias = **biogás** (metano).",
        [rec("desc117", "correta", "Descomplica"), rec("ag117", "analise", "Projeto Agatha"), rec("agatha_metano", "dica", "Projeto Agatha")],
        [cl(QUI, "Energias Químicas no Cotidiano", "Biomassa", "Biogás de dejetos de suínos"),
         cl(BIO, "Ecologia e ciências ambientais", "Tecnologias ambientais", "Biodigestores e redução da poluição hídrica")],
        "**Objetivo:** identificar o biocombustível obtido de dejetos animais.\n\n**O que facilita:** a palavra \"biogás\" é a única ligada a resíduos orgânicos.\n\n**O que dificulta:** etanol e biodiesel também são biocombustíveis e atraem quem não pensa na matéria-prima.\n\n**Dados do INEP:** H8 (identificar etapas de obtenção, transformação, utilização ou reciclagem de recursos naturais); difícil.",
        "Mostre um biodigestor caseiro (garrafa PET com esterco e água, ligada a um balão). Discuta o ciclo completo: dejeto → biogás → energia, e resíduo → biofertilizante.",
        "No Sul do Brasil, granjas de suínos usam biodigestores para gerar energia elétrica e reduzir a contaminação de rios; o biometano purificado já é usado como combustível veicular.",
        recp("desc117", "ag117", "embrapa_suinos"),
        fontes(117)),
    "118": mc(
        "A **curcumina**, pigmento alaranjado do açafrão, pode ajudar no combate à dengue quando **adicionada à água dos criadouros** do mosquito. Ela é **ingerida com a água**, acumula-se no intestino do inseto e, ativada pela luz, produz espécies reativas de oxigênio que destroem o tubo digestório.\n\nA pergunta: qual é a atividade dessa forma de combate?",
        "Quem vive na água do criadouro e **se alimenta** dela? A **larva** do *Aedes aegypti*. O ovo não come, a pupa não se alimenta e o adulto vive fora da água.\n\nAssim, a curcumina mata a larva e **impede seu desenvolvimento**: é uma ação **larvicida**. Resposta **D**.\n\n**Observação:** segundo os dados do INEP, este item foi retirado do cálculo da nota (não teve parâmetros de dificuldade estimados na TRI). Ele não foi anulado: o gabarito oficial é D.",
        {"A": "O adulto não vive na água do criadouro nem bebe dela; a substância age na fase aquática.",
         "B": "Os ovos não ingerem nada; a curcumina age **no intestino**, depois da eclosão.",
         "C": "A pupa não se alimenta, então não acumularia a curcumina; o dano ocorre antes, na fase de larva.",
         "E": "Repelente afasta o mosquito adulto; a curcumina na água não tem esse papel."},
        "Ação na **água do criadouro** + **ingestão** = alvo é a **larva** (larvicida).",
        [rec("desc118", "correta", "Descomplica"), rec("ag118", "analise", "Projeto Agatha"), rec("larvicida", "dica")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Controle larval do Aedes aegypti com curcumina"),
         cl(BIO, "Identidade dos seres vivos", "Tipos de ciclo de vida", "Fases do ciclo do mosquito: ovo, larva, pupa e adulto")],
        "**Objetivo:** relacionar o modo de ação com a fase do ciclo de vida do mosquito.\n\n**O que facilita:** \"ingerida com a água do criadouro\" aponta para a larva.\n\n**O que dificulta:** é preciso lembrar que a pupa não se alimenta (C) e que o ovo não ingere nada (B).\n\n**Dados do INEP:** H30 (avaliar propostas para preservar a saúde individual ou coletiva). O item foi descartado do cálculo da nota (sem parâmetros na TRI), mas não foi anulado.",
        "Monte um quadro do ciclo do Aedes com o que cada fase faz (come? onde vive?) e associe a cada fase um método de controle: eliminação de criadouros (ovo), larvicida (larva), inseticida e repelente (adulto).",
        "A notícia citada na questão foi publicada pela Agência FAPESP; outras estratégias, como mosquitos com Wolbachia e a vacina do Butantan, ampliam o combate à dengue.",
        recp("desc118", "ag118", "ecycle_curcumina", "larvicida", "aedes"),
        fontes(118)),
    "119": mc(
        "Para escolher a melhor espécie produtora de madeira para construção (**resistente mecanicamente e à degradação**), analisaram-se tecidos de cinco espécies (– ausente, + pouco, ++ médio, +++ muito):\n- Espécie 1: periderme/esclerênquima +/+; floema/esclerênquima +/–; alburno +; **cerne +++**\n- Espécie 2: +/–; +/–; alburno +++; cerne –\n- Espécie 3: ++/–; +++/+; alburno +; cerne –\n- Espécie 4: +++/+; +++/–; alburno +; cerne –\n- Espécie 5: +++/+; +++/+; alburno ++; cerne +\n\nA pergunta: qual espécie atende ao objetivo?",
        "A madeira usada em construção vem do **xilema** do tronco. Ele tem duas partes:\n- **Alburno**: parte externa, mais clara, com células vivas que conduzem seiva. É mais úmida e sujeita a fungos e cupins.\n- **Cerne**: parte central, de células mortas com paredes impregnadas de **lignina** e outras substâncias (taninos, resinas). É mais dura, densa e resistente à degradação.\n\nA espécie com **mais cerne** é a **1** (+++). Periderme e floema ficam na casca e não são aproveitados como madeira. Resposta **A**.",
        {"B": "A espécie 2 tem muito **alburno** e nenhum cerne: madeira mais mole e mais sujeita a fungos e insetos.",
         "C": "A espécie 3 tem muito floema e esclerênquima na casca, mas **não tem cerne**; a casca não é a madeira usada na construção.",
         "D": "A espécie 4 tem muita periderme e floema (casca) e **nenhum cerne**.",
         "E": "A espécie 5 tem casca rica em esclerênquima, mas pouco cerne (+); atrai quem acha que \"mais esclerênquima\" na casca é sempre melhor."},
        "Madeira boa para construção = muito **cerne** (xilema central, lignificado, resistente a fungos e cupins).",
        [rec("desc119", "correta", "Descomplica"), rec("profez119", "E", "Profez"), rec("ufpr_histol", "analise", "UFPR")],
        [cl(BIO, "Moléculas, células e tecidos", "Principais tecidos animais e vegetais", "Xilema: alburno e cerne; esclerênquima e periderme"),
         cl(BIO, "Ecologia e ciências ambientais", "Exploração e uso de recursos naturais", "Escolha de madeira para construção")],
        "**Objetivo:** ler uma tabela de tecidos vegetais e associar cerne à resistência da madeira.\n\n**O que facilita:** a espécie 1 é a única com cerne abundante.\n\n**O que dificulta:** o aluno precisa saber o que é cerne e alburno, termos pouco trabalhados; o esclerênquima (\"tecido duro\") das espécies 4 e 5 é uma armadilha forte. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H19 (avaliar métodos, processos ou procedimentos das ciências naturais); dificílima (nota 774).",
        "Leve um corte transversal de tronco (ou fotos) e mostre a diferença de cor entre cerne e alburno, os anéis de crescimento e a casca. Pergunte: por que mourões de cerca de cerne duram mais?",
        "Madeiras de lei, como ipê e maçaranduba, são valorizadas pela proporção e durabilidade do cerne; a exploração ilegal dessas espécies é um dos motores do desmatamento na Amazônia.",
        recp("desc119", "profez119", "ufpr_histol"),
        fontes(119)),
    "120": mc(
        "No outono, a clorofila (verde) diminui nas folhas e aparecem outros pigmentos: o **caroteno** (amarelo-alaranjado) e a antocianina (avermelhada). O texto explica que a cor que vemos é a **complementar** da que o pigmento absorve. A figura mostra o espectro de absorção da clorofila e da antocianina e um **círculo de cores complementares** (violeta 400–430 nm, azul 430–480, verde 480–560, amarelo 560–590, laranja 590–630, vermelho 630–750).\n\nA pergunta: em que faixa os carotenos absorvem mais?",
        "Se o caroteno parece **amarelo-alaranjado**, é porque reflete essas cores e **absorve as complementares**. No círculo de cores, o lado oposto ao amarelo e ao laranja é o do **violeta e azul** (cerca de 400–480 nm).\n\nResposta **A**: entre o violeta e o azul.",
        {"B": "Azul a verde é a faixa absorvida pelas **antocianinas**, segundo o próprio texto; por isso elas parecem avermelhadas.",
         "C": "Se o caroteno absorvesse verde e amarelo, refletiria tons de vermelho e violeta, não amarelo-alaranjado.",
         "D": "Amarelo e laranja são as cores **refletidas** (as que vemos), não as absorvidas.",
         "E": "Laranja e vermelho também estão do lado das cores que vemos; um pigmento que absorvesse essa faixa pareceria azul-esverdeado."},
        "A cor que vemos é a **complementar** da absorvida: procure no círculo o lado **oposto** à cor do pigmento.",
        [rec("desc120", "correta", "Descomplica"), rec("ass120", "analise", "Plataforma Assaad"), rec("profez120", "B", "Profez")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Absorção seletiva da luz e cores complementares"),
         cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Pigmentos fotossintetizantes: clorofila e carotenoides")],
        "**Objetivo:** usar o conceito de cor complementar para deduzir a absorção de um pigmento.\n\n**O que facilita:** o texto dá dois exemplos resolvidos (clorofila e antocianina).\n\n**O que dificulta:** o caroteno não aparece no gráfico; o aluno tem de raciocinar pelo círculo de cores. D atrai quem confunde cor vista com cor absorvida.\n\n**Dados do INEP:** H22 (compreender fenômenos decorrentes da interação entre a radiação e a matéria); mediana.",
        "Faça a cromatografia de pigmentos de folhas (álcool e papel-filtro): aparecem faixas verdes e amarelas. Depois ilumine os pigmentos com lanternas cobertas por papel celofane colorido e discuta absorção e reflexão.",
        "Satélites medem a cor da vegetação em várias faixas do espectro para estimar saúde das plantas e desmatamento; índices de vegetação usam justamente a forte absorção da clorofila no vermelho.",
        recp("desc120", "ass120", "profez120"),
        fontes(120, "https://plataformaassaad.com.br/questao-120-caderno-azul-do-enem-2021-dia-2/")),
}

salvar(PROVA, F)

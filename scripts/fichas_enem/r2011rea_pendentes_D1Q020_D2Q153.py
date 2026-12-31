#!/usr/bin/env python3
"""ENEM 2011, 2ª aplicação: as duas fichas que ficaram para depois dos pedidos 12 e 13 (docs/status/correcao.md).

- 1º dia (caderno 3), Q20 (luditas, Nottingham 1811): gabarito C mantido por decisão da Roberta (31/12/2026).
  Ressalva da correção: explicar por que a D parece a resposta e que a C só se sustenta lendo "principal
  consequência" como o ganho duradouro da luta operária; dizer ao professor que os sindicatos foram proibidos na
  Inglaterra até 1824 (Combination Acts).
- 2º dia (caderno 6), Q153 (altura do salto): gabarito trocado de A (oficial) para D em edicoes.json (31/12/2026).

Script separado para não rodar de novo os lotes antigos inteiros (r2011rea_D1_lote02 e r2011rea_D2_lote07).
Endereços do Descomplica: listas docs/status/listas/descomplica_2011rea_D1.txt e descomplica_2011rea_D2.txt.
Letras vistas nas páginas abertas em 31/12: Q20 = C (aberta pela sessão de correção, pedido 12);
Q153 = D (aberta pela sessão de fichas, pedido 13).
"""
import r2011rea_D1_comum as D1
import r2011rea_D2_comum as D2
from base import cl, mc, salvar

D1.registrar("20", "os-principais-disturbios-comecaram-em-nottingham-em-1811/")
D2.registrar("153", "o-equilibrio-na-conta-dos-saltos-expressao-desenvolvida-por-cientistas-ingleses-relaciona/")

# Classificação (nomes como nos outros lotes de 2011, conferidos em data/enem/taxonomia.json pelo verificador)
PROD = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
ALG = "Conhecimentos algébricos"
EXP = "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas"
GRAF = "gráficos e funções"

F1 = {
    "20": mc(
        "Texto do historiador E. P. Thompson (*A formação da classe operária inglesa*): os principais distúrbios começaram em Nottingham, em 1811. Uma grande manifestação de malharistas (tecelões de malha), que pediam trabalho e um preço melhor pelo seu produto, foi dissolvida pelo exército. Naquela noite, sessenta armações de malha (as máquinas de tecer) foram destruídas na vila de Arnold por amotinados que nem se disfarçaram e foram aplaudidos pela multidão.\n\nA pergunta: nessa nova realidade criada pela Revolução Industrial, qual foi a principal consequência para os trabalhadores nas primeiras décadas do século XIX?",
        "O gabarito oficial é a **C**: a conquista de direitos trabalhistas pela atuação combativa dos sindicatos.\n\nPara chegar a ela, é preciso ler \"principal consequência\" de modo amplo: a Revolução Industrial juntou muitos trabalhadores nas mesmas fábricas e cidades, com jornadas longas e salários baixos. Dessa experiência comum nasceu a **organização operária**. As primeiras formas de luta foram as revoltas, como a quebra de máquinas descrita no texto (o movimento ludita); depois vieram as associações e os sindicatos, que, ao longo do século XIX, arrancaram as primeiras leis de proteção ao trabalho (por exemplo, a limitação do trabalho infantil nas fábricas). Nessa leitura, o ganho duradouro da luta dos trabalhadores foram os direitos conquistados. Resposta **C**.\n\nAtenção: o texto descreve a **destruição de máquinas**, que é exatamente o que diz a alternativa D. Por isso a D parece a resposta, e muita gente a marca. A diferença está no que a pergunta pede: a C fala do resultado mais duradouro da luta operária, e a D, de uma forma de protesto daquele momento, que não melhorou as condições de trabalho e foi duramente reprimida. Ainda assim, a C tem um ponto fraco: nas primeiras décadas do século XIX, as associações de trabalhadores eram proibidas na Inglaterra.",
        {"A": "Petições ao Parlamento existiram, mas o texto mostra outra forma de ação, direta e violenta; e elas não foram a principal consequência da nova realidade para os trabalhadores.",
         "B": "O texto fala em trabalho e no preço pago pelo produto dos malharistas, e não no preço dos alimentos ou da moradia.",
         "D": "É o que o texto descreve (os luditas quebravam máquinas que tiravam o trabalho dos artesãos). Mas a quebra de máquinas foi uma forma de protesto daquele momento, reprimida pelo governo, e não o ganho duradouro dos trabalhadores, que é o que o gabarito considera a principal consequência.",
         "E": "A jornada de oito horas só foi conquistada muito depois (no fim do século XIX e no século XX), e não houve \"vitória sobre a burguesia\"."},
        "O texto mostra uma forma de protesto. A pergunta pede a consequência mais importante para os trabalhadores: o que eles conquistaram com a organização ao longo do século XIX?",
        D1.recs("20"),
        [cl(D1.HIS, PROD, "Revolução Industrial", "Ludismo e condições de trabalho nas fábricas"),
         cl(D1.HIS, ORG, "A luta pela conquista de direitos pelos cidadãos", "Movimento operário e sindicatos")],
        D1.prof("20",
                "relacionar a Revolução Industrial ao surgimento da organização dos trabalhadores e às conquistas de direitos.",
                "B e E se descartam logo: falam de preços de alimentos, que o texto não cita, e da jornada de oito horas, conquistada muito depois.",
                "o texto descreve a quebra de máquinas, que é a alternativa D; para chegar à C, o aluno precisa ler \"principal consequência\" como o ganho duradouro da luta operária e não como a forma de protesto mostrada no texto.",
                "A H13 pede analisar a atuação dos movimentos sociais que contribuíram para mudanças ou rupturas em processos de disputa pelo poder; aqui o passo decisivo é ver o ludismo como uma das primeiras etapas da organização operária, que depois levou às conquistas de direitos.",
                extra="**Atenção ao gabarito:** o gabarito oficial (C) foi mantido neste banco, mas é discutível. O texto descreve a destruição de máquinas (D), e, nas primeiras décadas do século XIX, as associações de trabalhadores eram proibidas na Inglaterra pelas Combination Acts, revogadas só em 1824; os direitos trabalhistas vieram de forma lenta ao longo do século. Vale apresentar à turma os dois argumentos (o da C e o da D) e discutir o que a pergunta entende por \"principal consequência\"."),
        "Leia com a turma o trecho de Thompson e peça que, em duplas, defendam por escrito a alternativa C ou a D com base no texto e no que sabem da época. Depois compare os argumentos e mostre a datação: Combination Acts (1799-1824), ludismo (1811-1816) e primeiras leis fabris (a partir de 1833).",
        "A troca de trabalhadores por máquinas continua em debate hoje, com a automação e a inteligência artificial; o termo \"neoludita\" é usado para quem resiste a essas tecnologias.",
        D1.recsp("20"),
        D1.fontes("20")),
}

F2 = {
    "153": mc(
        "Uma reportagem (revista *Nova Escola*, 2010) apresenta uma expressão de cientistas ingleses para a altura do salto de sapatos femininos: **A = Q × (12 + 3T/8)**, em que A é a altura do salto, Q é um coeficiente (de zero a 1, ligado, por exemplo, ao impacto que o salto deve causar) e T é o tamanho do sapato. Júlia construiu corretamente o gráfico dessa função com Q = 1.\n\nA pergunta: entre os cinco gráficos (fora de escala), qual foi o de Júlia?",
        "Com Q = 1, a expressão fica:\n\nA = 12 + (3/8) · T\n\nÉ uma **função do 1º grau** (afim): o gráfico é uma **reta**.\n- Para T = 0: A = 12 → a reta corta o eixo vertical em **12**;\n- para T = 8: A = 12 + 3 = **15**.\n\nO gráfico certo é a reta que passa por (0, 12) e (8, 15). Resposta **D**.\n\nObservação: o gabarito oficial divulgado pelo INEP para esta questão é a alternativa A, mas o gráfico da A é uma curva que chega a 24 em T = 8, o que não combina com a fórmula. O INEP também deixou esta questão fora do cálculo da nota. Neste banco, a resposta considerada é a D.",
        {"A": "É uma curva (o gráfico de uma função do 1º grau é uma reta) e marca A = 24 em T = 8, quando a conta dá 15. (Esta é a letra do gabarito oficial.)",
         "B": "É uma reta que começa em 12, mas chega a 24 em T = 8; seria a conta 12 + 3T/2, com 3/2 no lugar de 3/8.",
         "C": "É uma reta, mas começa em 6 e chega a 12; os valores são metade dos certos, como se Q fosse 1/2.",
         "E": "Os pontos (0, 12) e (8, 15) estão certos, mas o gráfico é uma curva; uma função do 1º grau tem gráfico reto."},
        "Com Q = 1, que tipo de função é A = 12 + 3T/8? Calcule A para T = 0 e para T = 8 e procure o gráfico com essa forma e esses dois pontos.",
        D2.recs("153"),
        [cl(D2.MAT, ALG, EXP, "Função afim e seu gráfico"),
         cl(D2.MAT, ALG, GRAF, "Leitura de pontos no gráfico")],
        D2.prof("153",
                "reconhecer uma função do 1º grau pela fórmula e escolher o gráfico pela forma (reta) e por dois pontos.",
                "basta calcular A em T = 0 e em T = 8 e ver que a fórmula não tem T ao quadrado.",
                "dois gráficos (D e E) passam pelos pontos certos; o aluno precisa notar que só a D é reta. A letra do gabarito oficial (A) não confere com a conta, o que pode confundir quem confere a resposta.",
                "A H15 pede identificar a relação de dependência entre grandezas; aqui o passo decisivo é ver que a altura do salto cresce de forma constante (3/8 por unidade de tamanho), o que dá uma reta.",
                extra="**Atenção ao gabarito:** o gabarito oficial do INEP é A. Este banco usa D, que é o gráfico correto (reta por (0, 12) e (8, 15)), por decisão registrada em 31/12/2026; os gráficos foram conferidos na ordem da prova, e o INEP deixou o item fora da nota. Vale discutir com a turma por que a A não pode estar certa."),
        "Peça que os alunos montem uma tabela de A para T = 0, 4, 8 e 12, marquem os pontos num papel quadriculado e verifiquem que ficam alinhados.",
        "Fórmulas que relacionam medidas do corpo e de objetos (como a numeração de calçados, que varia de país para país) costumam ser funções do 1º grau.",
        D2.recsp("153"),
        D2.fontes("153")),
}

# A frase de fonte do arquivo comum diz "concorda com o gabarito oficial"; na Q153 o oficial é A e a página
# do Descomplica dá D (a resposta do banco). Troca só nesta ficha, para não afirmar algo falso.
_a = F2["153"]["professor"]["analise"]
assert "concorda com o gabarito oficial" in _a
F2["153"]["professor"]["analise"] = _a.replace("concorda com o gabarito oficial",
                                               "dá a alternativa D, a resposta usada neste banco")

if __name__ == "__main__":
    salvar(D1.PROVA, F1)
    salvar(D2.PROVA, F2)

#!/usr/bin/env python3
"""ENEM 2009, aplicação regular, 2º dia (CD7 no banco): fichas das questões 131 a 135 (Linguagens, último lote).
Letras lidas nas páginas do Descomplica por curl, iguais ao banco. Figura vista: Q132-133 (trecho de Um copo de
cólera e nota sobre a novela). Textos de Raduan Nassar e poema de Drummond: só os trechos da questão."""
from base import cl, mc, salvar
from r2009reg_D2_comum import (ASPLP, EF, LITC, LP, PRAT, PROVA, SLUG, TL, fontes, prof, recs, recsp, registrar)

for _k in range(131, 136):
    registrar(str(_k), SLUG[str(_k)])

# Fontes das atualidades com data, número ou nome (vistas em resultado de busca, 01/01/2027)
F_DIA_LP = "https://observador.pt/2019/11/25/unesco-declara-5-de-maio-o-dia-mundial-da-lingua-portuguesa/"
F_DIA_LP2 = "https://unric.org/pt/especial-unesco-celebra-primeiro-dia-mundial-da-lingua-portuguesa/"
F_NASSAR = "https://portugal.gov.pt/gc21/comunicacao/noticias/20160530-sec-premio-camoes"
F_NASSAR2 = "https://agenciabrasil.ebc.com.br/en/cultura/noticia/2016-05/raduan-nassar-12th-brazilian-author-win-camoes-prize"
F_VALE = "https://www.ufmg.br/vieiraservas/municipio/itabira/"
F_VALE2 = "https://www.em.com.br/emfoco/2026/06/12/a-cidade-mineira-onde-uma-montanha-de-1-385-metros-desapareceu-e-nasceu-o-maior-poeta-do-brasil/"

NASSAR = ("Trecho de Um copo de cólera (1978), de Raduan Nassar: o narrador fala sem parar, em tom agressivo, com a "
          "parceira (\"já foi o tempo em que...\"), diz que se recusa a pensar naquilo em que não acredita mais, "
          "\"seja o amor, a amizade, a família, a igreja, a humanidade\", e zomba dela, que vive \"paparicando as ciências "
          "humanas\". Um segundo texto, uma nota de revista, lembra que a novela ecoa o discurso autoritário da época da "
          "ditadura militar.")

F = {
    "131": mc(
        "Dois textos sobre o português em contato com outras línguas. O Texto I (Pagotto) diz que, a partir do século XV, o português acompanhou os navegadores, virou língua de um império e, no contato com muitas línguas, passou por variação e mudança; no Brasil, a estrutura da língua marca diferenças regionais e sociais. O Texto II (João de Barros, gramático português do século XVI) chama de \"barbarismo\" o vício de escrita e pronúncia e diz que as nações de África, Guiné, Ásia e Brasil \"barbarizam quando querem imitar a nossa\" língua.\n\nA pergunta: o que revela a posição de João de Barros sobre os usos sociais da linguagem?",
        "Para João de Barros, só o português falado em Portugal é correto; quem fala diferente, como os povos dominados, comete \"barbarismo\". Ele vê a língua como **uma só, homogênea e invariável**, e nega que ela pertença também aos outros povos que a usam. Resposta **D**.",
        {"A": "João de Barros não elogia o conhecimento que os povos têm de suas línguas; ele só critica o modo como imitam o português.",
         "B": "O texto não fala em falência do idioma de Portugal; ao contrário, toma esse idioma como modelo correto.",
         "C": "Os gregos e romanos aparecem só como comparação; o autor não quer conservar a língua grega.",
         "E": "O autor não critica a própria língua portuguesa; critica quem, segundo ele, a usa mal."},
        "Na visão de João de Barros, quem fala \"certo\" e quem fala \"errado\"? O que isso diz sobre como ele vê a língua?",
        recs("131"),
        [cl(LP, ASPLP, TL("uso dos recursos linguísticos em relação"), "Variação linguística e visão de língua homogênea")],
        prof("131",
             "comparar duas visões sobre o português em contato com outras línguas e reconhecer a concepção de língua de um gramático do século XVI.",
             "a palavra \"barbarizam\" deixa clara a posição do autor do Texto II.",
             "as alternativas são longas e misturam partes certas e erradas; o aluno precisa ler cada uma até o fim.",
             "A H4 pede reconhecer posições críticas aos usos sociais que são feitos das linguagens e dos sistemas de comunicação; aqui o passo decisivo é ver que João de Barros trata como erro todo uso diferente do de Portugal, o que supõe uma língua única e sem variação."),
        "Leve para a aula exemplos atuais de comentários que chamam de \"errado\" o modo de falar de uma região ou grupo e compare-os com a posição de João de Barros.",
        "A UNESCO proclamou em novembro de 2019 o dia 5 de maio como Dia Mundial da Língua Portuguesa; a data, que já era celebrada pela CPLP, reconhece a língua como patrimônio de todos os países que a falam.",
        recsp("131"),
        fontes("131") + (F_DIA_LP, F_DIA_LP2)),
    "132": mc(
        NASSAR + "\n\nA questão diz que a novela usa recursos típicos da literatura brasileira dos anos 1970, que, nas palavras do crítico Antonio Candido, aliam \"vanguarda estética e amargura política\".\n\nA pergunta: o que o texto I revela sobre a temática e a forma de narrar da novela?",
        "O narrador fala em primeira pessoa, num **fluxo verbal contínuo**, quase sem pausas, e em **tom agressivo**. Nesse desabafo ele ataca valores e instituições (amor, família, igreja, humanidade), o que expressa uma **crítica à sociedade** em que os personagens vivem. Resposta **D**.",
        {"A": "O texto é narrado em primeira pessoa e tem linguagem agressiva, não sóbria nem em terceira pessoa.",
         "B": "A linguagem não é simples e objetiva; é um fluxo longo e exaltado.",
         "C": "O ponto de vista não é distanciado, e o tema não é a urbanização das metrópoles.",
         "E": "Quem fala é o homem, e o texto não trata da mulher dividida entre trabalho e vida familiar."},
        "Quem narra o trecho? Como são as frases: curtas e calmas ou longas e exaltadas?",
        recs("132"),
        [cl(LP, LITC, TL("articulações entre os recursos expressivos"), "Fluxo verbal e crítica social em Um copo de cólera")],
        prof("132",
             "relacionar os recursos de construção da narrativa (foco narrativo, fluxo verbal, tom) à crítica social da novela.",
             "o tom agressivo do trecho é evidente na leitura.",
             "o aluno precisa reconhecer o foco narrativo em primeira pessoa e descartar alternativas que falam de objetividade e distanciamento.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário; aqui o passo decisivo é ligar o fluxo verbal contínuo e agressivo do narrador à crítica da sociedade, como pede a expressão \"vanguarda estética e amargura política\"."),
        "Peça que os alunos leiam o trecho em voz alta, sem pausas, e discutam que efeito essa leitura produz.",
        "Raduan Nassar, autor de Um copo de cólera, recebeu o Prêmio Camões de 2016, o principal prêmio literário da língua portuguesa; foi o 12º brasileiro premiado.",
        recsp("132"),
        fontes("132") + (F_NASSAR, F_NASSAR2)),
    "133": mc(
        NASSAR + "\n\nA pergunta: considerando os textos e o contexto político e social em que a novela foi produzida, que tipo de discurso o narrador faz ao se dirigir à parceira?",
        "O narrador fala de modo **ágil e contundente** e zomba dos valores que atribui à parceira: o amor, a humanidade, as \"ciências humanas\". Seu discurso é **desmistificador**: tenta derrubar os grandes princípios humanitários que ela supostamente defende. Resposta **C**.",
        {"A": "O narrador não defende a Igreja, a família e o Estado; diz que se recusa a acreditar nelas.",
         "B": "O tom do narrador é agressivo, não pacifista.",
         "D": "O narrador não apela para o engajamento em causas sociais; zomba de quem defende a humanidade.",
         "E": "O narrador não acusa a parceira de apoiar a ditadura por defender a família e a Igreja; ele ataca os princípios humanitários dela."},
        "Que valores o narrador ataca? Ele os defende ou tenta mostrar que são vazios?",
        recs("133"),
        [cl(LP, LITC, TL("produção literária e processo social"), "Discurso desmistificador do narrador em Um copo de cólera")],
        prof("133",
             "reconhecer o tipo de discurso do narrador, relacionando-o ao texto e ao contexto da novela.",
             "a enumeração \"o amor, a amizade, a família, a igreja, a humanidade\" mostra o que o narrador rejeita.",
             "A e E mencionam a ditadura, citada no segundo texto, e o aluno precisa ver que o narrador não defende nem acusa ninguém de apoiar o regime.",
             "A H15 pede estabelecer relações entre o texto literário e o momento de sua produção, situando aspectos do contexto histórico, social e político; aqui o passo decisivo é ler o desabafo do narrador, produzido nos anos da ditadura, como um discurso que desmonta os princípios humanitários da interlocutora."),
        "Proponha uma discussão: que diferença há entre criticar um valor e apenas zombar de quem o defende? Use o trecho como exemplo.",
        "O debate sobre discursos agressivos e polarizados, inclusive nas redes sociais, é frequente hoje; a leitura de textos como o de Nassar ajuda a reconhecer como a linguagem pode atacar e desqualificar o outro.",
        recsp("133"),
        fontes("133")),
    "134": mc(
        "Um texto de Codo e Senne (1985) diz que nunca se falou tanto do corpo: academias, dietas, técnicas de autoconhecimento e práticas de saúde alternativa. Vivemos a redescoberta do prazer, num \"verdadeiro culto ao corpo\", em analogia a uma religião: a **corpolatria**.\n\nA pergunta: o que é a corpolatria, fenômeno presente sobretudo na classe média brasileira?",
        "O texto compara o culto ao corpo a uma religião. Antes, a busca da felicidade eterna pedia que se renunciasse ao prazer; na corpolatria, ao contrário, o prazer do corpo é cultuado. Os sinais se inverteram: é uma **religião pelo avesso**. Resposta **A**.",
        {"B": "O texto não fala em grupos igualitários de integração social; fala de um prazer individualizante.",
         "C": "O texto não diz que a corpolatria é só de países pobres nem que falta nos países ricos.",
         "D": "O narcisismo é amar a si mesmo, não \"amar o próximo como a si mesmo\".",
         "E": "O texto trata o fenômeno como atual (\"nos dias atuais\"), e não como algo que vem da Idade Média."},
        "O texto compara o culto ao corpo a uma religião. O que as religiões tradicionais pediam em relação ao prazer? E a corpolatria?",
        recs("134"),
        [cl(EF, PRAT, TL("o corpo no mundo dos símbolos"), "Culto ao corpo (corpolatria) na sociedade contemporânea")],
        prof("134",
             "interpretar a analogia entre o culto ao corpo e a religião.",
             "a palavra \"corpolatria\" e a comparação com a religião estão no próprio texto.",
             "a alternativa A usa a ideia de \"inversão de sinais\", que não está escrita no texto e precisa ser deduzida da comparação.",
             "A H11 pede reconhecer a linguagem corporal como meio de interação social; aqui o passo decisivo é ver o corpo como objeto de culto, no lugar que antes era das práticas religiosas, e entender que a relação com o prazer se inverteu."),
        "Peça que os alunos reúnam anúncios de academias, dietas e produtos de beleza e discutam que promessas eles fazem sobre o corpo.",
        "As redes sociais ampliaram a exposição de corpos \"ideais\", e a discussão sobre o efeito dessas imagens na autoestima e na saúde de jovens é frequente entre profissionais de saúde e educação.",
        recsp("134"),
        fontes("134")),
    "135": mc(
        "O poema \"Confidência do Itabirano\", de Carlos Drummond de Andrade, começa assim: \"Alguns anos vivi em Itabira. / Principalmente nasci em Itabira. / Por isso sou triste, orgulhoso: de ferro.\" O poeta fala do ferro nas calçadas e nas almas, das prendas que trouxe de lá (\"esta pedra de ferro, futuro aço do Brasil\") e termina: \"Tive ouro, tive gado, tive fazendas. / Hoje sou funcionário público. / Itabira é apenas uma fotografia na parede. / Mas como dói!\"\n\nA questão diz que Drummond é um dos expoentes do modernismo brasileiro e que sua poesia nasce de uma relação tensa entre o universal e o particular.\n\nA pergunta: o que o poema evidencia, considerando a construção do texto e as concepções modernistas?",
        "O eu lírico diz que seu jeito de ser (\"triste, orgulhoso: de ferro\") vem de Itabira. As imagens do ferro, das prendas e da fotografia na parede mostram como a cidade e sua história **formaram o indivíduo**. Há uma **tensão entre o \"eu\" e a sua comunidade**: ele se afastou de Itabira, mas ela continua nele (\"Mas como dói!\"). Resposta **C**.",
        {"A": "O poema não tem tom contestatório, e não é da fase heroica do modernismo: é uma confissão sobre a própria origem.",
         "B": "O poema não apresenta fatos de modo objetivo; é uma confidência pessoal.",
         "D": "O poema não critica a inutilidade do poeta; as prendas de Itabira são lembranças afetivas.",
         "E": "A linguagem do poema é simples e direta, sem recursos pomposos."},
        "O eu lírico diz que é \"de ferro\" porque nasceu em Itabira. O que isso mostra sobre a relação entre ele e a cidade?",
        recs("135"),
        [cl(LP, LITC, TL("associações entre concepções artísticas"), "Drummond: o eu lírico e a comunidade de origem")],
        prof("135",
             "relacionar os procedimentos de construção do poema às concepções modernistas e reconhecer a relação entre o eu lírico e sua cidade.",
             "o poema é curto e a relação com Itabira é explícita em vários versos.",
             "E usa traços reais do poema (saudade, terra natal) e o aluno precisa notar que a linguagem não é pomposa nem romântica.",
             "A H16 pede relacionar informações sobre concepções artísticas e procedimentos de construção do texto literário; aqui o passo decisivo é ver como as imagens do ferro, das prendas e da fotografia constroem um indivíduo formado por sua comunidade de origem."),
        "Peça que os alunos escrevam uma \"confidência\" curta sobre a sua cidade, usando objetos ou imagens que mostrem como ela marcou quem eles são.",
        "Itabira é ligada à mineração de ferro: a Companhia Vale do Rio Doce, hoje Vale, foi criada em 1942 para explorar o minério da região, e o Pico do Cauê, que Drummond via na infância, foi desmontado pela mineração.",
        recsp("135"),
        fontes("135") + (F_VALE, F_VALE2)),
}

if __name__ == "__main__":
    salvar(PROVA, F)

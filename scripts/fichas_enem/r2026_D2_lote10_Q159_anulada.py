#!/usr/bin/env python3
"""ENEM 2026, aplicação regular, 2º dia (caderno 7, azul): ficha da questão 159 (anulada)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2026_regular_D2_CD7"
MAT = "Matemática"
WP = "https://pt.wikipedia.org/wiki/"

novo("folhape159", "Enem 2026: o que fez a questão de matemática ser anulada? (Folha de Pernambuco)", "https://www.folhape.com.br/noticias/enem-2026-o-que-fez-a-questao-de-matematica-ser-anulada-veja/525011/", "artigo")
novo("cnn159", "Gabarito Enem 2026: questão de matemática é anulada (CNN Brasil)", "https://www.cnnbrasil.com.br/educacao/gabarito-enem-2026-questao-de-matematica-e-anulada-veja/", "artigo")
novo("opovo159", "Questão de matemática do Enem 2026 é anulada (O Povo)", "https://www.opovo.com.br/noticias/enem/2026/11/18/questao-de-matematica-do-enem-2026-e-anulada-acesse-o-gabarito.html", "artigo")
novo("ass159", "Questão 159 resolvida e comentada (caderno azul)", "https://plataformaassaad.com.br/?p=86391", "comentario")
novo("mtx159", "Resolução comentada da questão 159 (MaTRIx)", "https://matrix.chapeudomago.com.br/enem/2026/regular/matematica/questao-159", "comentario")
novo("pol159", "Resolução da questão 159 (caderno azul, Poliedro)", "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2026/enem-dia-2-15-11-2026-dia-2-azul/questao-159-geral-dia-2-azul-enem-2026", "comentario")
novo("media", "Média aritmética", WP + "M%C3%A9dia_aritm%C3%A9tica", "wikipedia")
novo("mediana", "Mediana (estatística)", WP + "Mediana_(estat%C3%ADstica)", "wikipedia")

F = {
    "159": mc(
        "Um quadro mostra a classificação final de **6 times** de um campeonato de futebol, com gols marcados e sofridos. Faltam dois números: **x** (gols marcados pelo time VI) e **y** (gols sofridos pelo time III).\n- gols marcados: 31, 27, 34, 22, 26 e **x**;\n- gols sofridos: 23, 21, **y**, 26, 22 e 28.\n\nO texto diz que a **média** de gols marcados por time foi **25** e a **mediana** de gols sofridos foi **24**. A pergunta: quanto vale x + y?",
        "**Questão anulada.** O INEP anulou este item em todos os cadernos (é a 159 do azul e a 153 do amarelo). Questão anulada não conta na nota de ninguém. O INEP não detalhou o motivo ao publicar o gabarito; segundo professores ouvidos pela imprensa (Folha de Pernambuco, CNN Brasil, O Povo), **os dados do enunciado são incompatíveis entre si**. Dá para ver o problema fazendo as contas:\n\n**1. Pela média (x):** 6 times × 25 = 150 gols marcados. Os outros cinco somam 31 + 27 + 34 + 22 + 26 = 140, então **x = 10**.\n\n**2. Pela mediana (y):** em ordem, os gols sofridos conhecidos são 21, 22, 23, 26, 28. Com 6 valores, a mediana é a média dos dois do meio. Para dar 24, os dois do meio precisam somar 48: isso acontece com **y = 25** (lista 21, 22, 23, 25, 26, 28 → (23 + 25) ÷ 2 = 24). Assim, x + y = 35.\n\n**3. Onde está a contradição:** num campeonato disputado só entre esses 6 times, **todo gol marcado por um time é um gol sofrido por outro**. Então o total de gols marcados tem de ser igual ao total de gols sofridos. Mas, com y = 25, os gols sofridos somam 23 + 21 + 25 + 26 + 22 + 28 = **145**, e os marcados somam **150**. Sobram 5 gols sem explicação. Se, ao contrário, usarmos a igualdade dos totais, y teria de ser 30, e a mediana ficaria 24,5, não 24. **Não existe valor de y que satisfaça todas as condições ao mesmo tempo.**\n\nSites de resolução indicaram 35 (alternativa C) como a resposta pretendida, usando só a média e a mediana; mas, como os dados se contradizem, o item foi anulado.",
        {"A": "32 não sai das contas com média e mediana: com x = 10, exigiria y = 22, e a mediana dos gols sofridos ficaria 22,5.",
         "B": "34 exigiria y = 24; a mediana seria (23 + 24) ÷ 2 = 23,5, e não 24.",
         "C": "35 é o valor obtido com a média (x = 10) e a mediana (y = 25), e foi apontado por sites de resolução como a resposta pretendida. Porém, com y = 25 os gols sofridos (145) não batem com os marcados (150), o que torna o enunciado contraditório. Por isso a questão foi anulada.",
         "D": "42 exigiria y = 32; a lista ordenada seria 21, 22, 23, 26, 28, 32 e a mediana, 24,5.",
         "E": "47 exigiria y = 37; a mediana também seria 24,5, e não 24."},
        "Questão anulada também ensina: em campeonatos fechados, **gols marcados = gols sofridos** no total. E lembre: com **número par** de dados, a mediana é a **média dos dois do meio**.",
        [rec("folhape159", "correta", "Folha de Pernambuco"), rec("cnn159", "enunciado", "CNN Brasil"), rec("media", "dica"), rec("mediana", "B"), rec("ass159", "analise", "Plataforma Assaad"), rec("mtx159", "C", "MaTRIx")],
        [cl(MAT, "Conhecimentos de estatística e probabilidade", "medidas de tendência central (médias, moda e mediana)", "Média e mediana com valores desconhecidos (questão anulada por dados incompatíveis)"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Consistência de dados em tabela de campeonato")],
        "**Questão anulada.** O INEP anulou o item ao divulgar o gabarito oficial (159 do caderno azul, 153 do amarelo). O INEP não detalhou o motivo; segundo professores ouvidos pela imprensa, os dados são incompatíveis com o enunciado: a soma dos gols sofridos (145, com y = 25 obtido pela mediana) não é igual à dos gols marcados (150, pela média), o que deveria ocorrer num campeonato fechado entre os seis times. A resposta pretendida pelos elaboradores, segundo sites de resolução, seria 35 (C).\n\n**Objetivo pretendido:** calcular valores desconhecidos a partir da média e da mediana.\n\n**Valor didático:** a questão é um ótimo exemplo de **verificação de consistência**: os números podem satisfazer as condições pedidas e, ainda assim, contradizer uma restrição \"escondida\" do contexto.",
        "Use a questão como atividade de investigação: peça que os alunos calculem x e y e depois somem as colunas. Quem perceber que 150 ≠ 145 explica para a turma por que isso é impossível num campeonato. Em seguida, desafie-os a corrigir o enunciado (por exemplo, trocando a mediana ou um valor da tabela) para que tudo fique coerente.",
        "A anulação de itens faz parte do controle de qualidade de provas de larga escala; no ENEM 2026, esta foi a única questão anulada, segundo a imprensa. Conferir se os dados \"fecham\" é uma habilidade útil para ler tabelas e notícias com números.",
        recp("media", "mediana", "folhape159", "cnn159", "opovo159"),
        ("https://www.folhape.com.br/noticias/enem-2026-o-que-fez-a-questao-de-matematica-ser-anulada-veja/525011/", "https://www.cnnbrasil.com.br/educacao/gabarito-enem-2026-questao-de-matematica-e-anulada-veja/", "https://www.opovo.com.br/noticias/enem/2026/11/18/questao-de-matematica-do-enem-2026-e-anulada-acesse-o-gabarito.html", "https://plataformaassaad.com.br/?p=86391")),
}

salvar(PROVA, F)

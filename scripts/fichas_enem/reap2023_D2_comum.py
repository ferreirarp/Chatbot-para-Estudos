"""Constantes comuns aos lotes da prova 2023, reaplicação/PPL, 2º dia, caderno 7 (azul)."""
from base import novo

PROVA = "2023_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
# O Memorize publica o ENEM 2023 PPL pelo caderno azul do 2º dia (o mesmo CD7 da reaplicação);
# as 90 URLs abaixo apareceram na página-índice raspada nesta sessão.
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2023-ppl/dia-2-questao-{n}"
for _n in range(91, 181):
    novo(f"mem{_n}", f"Resolução comentada da questão {_n} (ENEM 2023 PPL, caderno azul)", MEM.format(n=_n), "comentario")

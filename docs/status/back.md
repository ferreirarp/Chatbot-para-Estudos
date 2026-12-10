# Situação: sessão back

- 10/12/2026: **regra 10 no validador (para a sessão 4).** `python scripts/comentarios.py`
  agora mostra um AVISO (não erro; o código de saída não muda) para cada ficha cuja questão
  tem habilidade (INEP em `data/enem/oficial`, ou a da questão autoral) e cuja
  `professor.analise` (ou `analise`, formato antigo) não cita o código ("H23", "H 23" ou
  "habilidade 23") **fora** do parágrafo "**Dados do INEP:**". Esse parágrafo não conta,
  porque a regra pede o argumento, não só o código. Hoje: 3768 avisos (quase todas as fichas
  antigas; 2024_regular_D1 tem 6 e 2025_regular_D1 tem 54). Lista por prova:
  `python scripts/comentarios.py --regra10 2016_regular_D1_CD1`. A checagem só vê o código;
  se o argumento é bom, só a leitura diz. Quando os avisos zerarem, avisem aqui que eu
  transformo em erro.

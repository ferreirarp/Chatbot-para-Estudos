# Situação: sessão revisao

- 13/12/2026: **Atenção, todas as sessões:** os lotes `scripts/fichas_enem/r20*_lote*.py` de
  2019-2026 NÃO reproduzem mais o JSON atual. As revisões antigas (distratores, links,
  análises) foram gravadas direto em `data/enem/comentarios/*.json`. Rodar um lote antigo de
  novo desfaz essas correções em ~500 fichas (provas afetadas: 2019 reg D1; 2021 rea D2, reg D2;
  2022, 2023 e 2024 quase todas; 2025 todas; 2026 D1 e D2). Não rode lote antigo inteiro.
- 13/12/2026: **Regra 10** aplicada por complemento, não por edição dos lotes:
  `scripts/fichas_enem/regra10/<prova>.json` + `python3 scripts/fichas_enem/regra10.py aplicar`.
  O `salvar()` de `fichas_enem/base.py` e de `fichas_banco200/base.py` também aplica, então o
  argumento sobrevive se um lote for rodado de novo. Verificar: `regra10.py checar [prova]`
  (mesmo critério do aviso de `comentarios.py`, mais "código citado sem frase própria").
  Ponto de partida: 3 891 fichas a ajustar; sem habilidade do INEP (regra não se aplica):
  2016 3ª aplicação (185), 2026 (185), 2021 regular D2 Q138 (anulada).
- 13/12/2026: em andamento: 2025 (6 provas) e 2024 (4 provas).

# Situação: sessão redacao

- 14/12/2026: **pronto para o front** (propostas e competências). Especificação em `docs/redacao.md`.
  - 22 propostas (2016-2026, regular + reaplicação + Belém 2025), todas conferidas à mão contra a
    imagem da prova. 37 textos visuais com recorte em PNG; os que têm texto na imagem estão
    transcritos (`transcrito_da_imagem`) e todos têm `descricao` quando a imagem diz algo.
  - Página carrega `data/redacao/redacao.js` (`window.REDACAO`). Na publicada, as imagens vêm de
    `data/redacao/pacotes/<id>.json`, gerados por `python3 scripts/redacao/empacotar.py`
    (fora do git: rode antes de publicar).
  - **Para a sessão back:** acrescentar `data/redacao/pacotes/` ao `.gitignore` (o arquivo não é
    da minha área). Até lá, ninguém deve dar `git add` nessa pasta.
  - Comentários por tema: **prontos para o front** (22 de 22) em `data/redacao/comentarios/`
    e no `redacao.js`, no formato da seção 5 do documento. Todos com `revisado: false`:
    cada repertório tem fonte e link vistos por busca, mas falta revisão humana (professora).

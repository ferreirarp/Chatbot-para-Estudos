# Problemas de front-end e back-end achados pelas sessões

Lugar único para registrar problemas da página (front) ou dos scripts (back) achados em qualquer
etapa, inclusive nas revisões. Não conserte aqui: registre. A Roberta decide depois quais
melhorias fazer, e a sessão front ou back executa.

Formato de cada item (uma linha ou poucas):
`- AAAA-MM-DD · sessão que achou · questão(ões) ou arquivo · o problema · como reproduzir/ver`

Quando um item for resolvido, marque `(resolvido em AAAA-MM-DD, commit xxxxxxx)` no fim da linha.

## Front (página `questoes.html`)

## Back (scripts e dados gerados)
- 2026-12-18 · redação · `.gitignore` · falta a linha `data/redacao/pacotes/` (pacotes de imagens gerados por `scripts/redacao/empacotar.py`, ~20 MB, não devem ir para o git) · `grep pacotes .gitignore` não acha nada; hoje só `.git/info/exclude` local protege.

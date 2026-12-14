# Comparar a extração antes/depois de mudar o extrator ou o estruturador

Ferramentas usadas em 14/12/2026 (sessão back). Rode de uma pasta de trabalho fora do git
(ex.: a pasta temporária da sessão). Precisa dos PDFs em `.cache/enem/`
(`python scripts/ferramentas/baixar_provas.py`).

1. Copie `scripts/` do commit antigo para uma pasta (ex.: `git worktree` ou `git show`).
2. `bash todas.sh <scripts_antigos> antes/enem` e `bash todas.sh <repo>/scripts d3/enem`.
3. `python comparar.py antes/enem d3/enem [--detalhe]`: quantas questões mudaram.
4. `python classif.py antes/enem d3/enem` grava `texto.ids` e `fig.ids`;
   `python tdiff.py antes/enem d3/enem texto.ids` mostra o texto que mudou;
   `python folha.py antes/enem d3/enem folha.png @fig.ids` monta a folha visual antes|depois.
5. Ponha os ids aprovados em `aplicar.ids` e rode `python aplicar.py --seco` (só mostra);
   sem `--seco` grava em `data/enem`. Pula questões com edição manual e as que alguém já
   alterou no repositório. Nomes fixos das pastas: `antes/enem` e `d3/enem`.
